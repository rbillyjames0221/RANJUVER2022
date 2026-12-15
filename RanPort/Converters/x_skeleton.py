"""Conservative DirectX .x FRAME HIERARCHY -> Godot Skeleton3D rest-pose IR.

Implements the documented uncompressed xof 0302/0303 txt/bin token encodings,
not proprietary RAN skin/animation or the full DirectX .x mesh specification.
Only Frame and FrameTransformMatrix are interpreted. Unknown blocks are
recorded, not claimed converted. All legacy source bytes remain immutable.

Reference: docs/godotport/04_CONVERSION_MATH_AND_VALIDATION.md and Microsoft
DirectX 9 Binary Encoding / Token Records. Coordinate convention is PROPOSED
and requires comparison against the original DX9 renderer.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import pathlib
import re
import struct
import sys
from typing import Any

MAX_INPUT_BYTES = 48 * 1024 * 1024
MAX_TOKENS = 1_500_000
MAX_FRAMES = 4096
IDENTITY = (1.0, 0.0, 0.0, 0.0,
            0.0, 1.0, 0.0, 0.0,
            0.0, 0.0, 1.0, 0.0,
            0.0, 0.0, 0.0, 1.0)
NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?\Z")
TEXT_TOKEN = re.compile(
    r"\s+|//[^\r\n]*|/\*[\s\S]*?\*/|"
    r'"(?:\\.|[^"\\])*"|'
    r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?|"
    r"[A-Za-z_][A-Za-z_0-9.$-]*|.",
    re.ASCII,
)
BIN_PUNCT = {10: "{", 11: "}", 12: "(", 13: ")", 14: "[",
             15: "]", 16: "<", 17: ">", 18: ".", 19: ",", 20: ";"}
BIN_TYPES = {31: "template", 40: "WORD", 41: "DWORD", 42: "FLOAT",
             43: "DOUBLE", 44: "CHAR", 45: "UCHAR", 46: "SWORD",
             47: "SDWORD", 48: "VOID", 49: "LPSTR", 50: "UNICODE",
             51: "CSTRING", 52: "array"}
LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"


class RigDecodeError(ValueError):
    pass


def _tok(kind: str, value: Any) -> tuple[str, Any]:
    return kind, value


def _tokens_text(payload: bytes) -> list[tuple[str, Any]]:
    content = payload.decode("latin-1")
    tokens: list[tuple[str, Any]] = []
    for match in TEXT_TOKEN.finditer(content):
        value = match.group()
        if value.isspace() or value.startswith("//") or value.startswith("/*"):
            continue
        if NUMBER.fullmatch(value):
            tokens.append(_tok("number", float(value)))
        elif value.startswith('"'):
            tokens.append(_tok("string", value[1:-1]))
        elif re.fullmatch(r"[A-Za-z_][A-Za-z_0-9.$-]*", value, re.ASCII):
            tokens.append(_tok("name", value))
        else:
            tokens.append(_tok("symbol", value))
        if len(tokens) > MAX_TOKENS:
            raise RigDecodeError("X_TOKEN_LIMIT")
    return tokens


def _tokens_binary(payload: bytes, width: int, *, spans=None) -> list[tuple[str, Any]]:
    """Little-endian, WORD token types. Numeric-list tokens expand boundedly."""
    tokens: list[tuple[str, Any]] = []
    pos, end = 0, len(payload)
    while pos < end:
        if pos + 2 > end:
            raise RigDecodeError("X_TRUNCATED_BINARY_TOKEN")
        kind = struct.unpack_from("<H", payload, pos)[0]
        pos += 2
        if spans is not None and kind in (1, 11):
            spans[len(tokens)] = pos - 2
        if kind in BIN_PUNCT:
            tokens.append(_tok("symbol", BIN_PUNCT[kind]))
        elif kind in BIN_TYPES:
            tokens.append(_tok("name", BIN_TYPES[kind]))
        elif kind in (1, 2):
            if pos + 4 > end:
                raise RigDecodeError("X_TRUNCATED_STRING_LENGTH")
            length = struct.unpack_from("<I", payload, pos)[0]
            pos += 4
            if length > 1_048_576 or length > end - pos:
                raise RigDecodeError("X_UNSAFE_STRING_LENGTH")
            raw = payload[pos:pos + length]
            pos += length
            tokens.append(_tok("name" if kind == 1 else "string",
                               raw.rstrip(b"\0").decode("latin-1")))
        elif kind == 3:
            if pos + 4 > end:
                raise RigDecodeError("X_TRUNCATED_INTEGER")
            tokens.append(_tok("number", struct.unpack_from("<I", payload, pos)[0]))
            pos += 4
        elif kind == 5:
            if pos + 16 > end:
                raise RigDecodeError("X_TRUNCATED_GUID")
            pos += 16
            tokens.append(_tok("guid", "GUID"))
        elif kind in (6, 7):
            if pos + 4 > end:
                raise RigDecodeError("X_TRUNCATED_ARRAY_LENGTH")
            count = struct.unpack_from("<I", payload, pos)[0]
            pos += 4
            item_size = 4 if kind == 6 else width
            if count > MAX_TOKENS or count > (end - pos) // item_size:
                raise RigDecodeError("X_UNSAFE_NUMERIC_ARRAY")
            if len(tokens) + count > MAX_TOKENS:
                raise RigDecodeError("X_TOKEN_LIMIT")
            layout = "<I" if kind == 6 else "<f" if width == 4 else "<d"
            for n in range(count):
                tokens.append(_tok("number", struct.unpack_from(
                    layout, payload, pos + item_size * n)[0]))
            pos += count * item_size
        else:
            raise RigDecodeError("X_UNSUPPORTED_BINARY_TOKEN_%d" % kind)
        if len(tokens) > MAX_TOKENS:
            raise RigDecodeError("X_TOKEN_LIMIT")
    return tokens


def _converted_matrix(matrix: list[float], scale: float) -> dict[str, Any]:
    if len(matrix) != 16 or not all(math.isfinite(v) for v in matrix):
        raise RigDecodeError("FRAME_MATRIX_MUST_HAVE_16_FINITE_VALUES")
    # D3DX row-vector legacy matrix with affine translation in row four.
    if max(abs(matrix[n]) for n in (3, 7, 11)) > 1e-4 or abs(matrix[15] - 1.0) > 1e-4:
        raise RigDecodeError("FRAME_NON_AFFINE_MATRIX")
    signs = (1.0, 1.0, -1.0)
    # B_column = transpose(B_D3DX_row), B_Godot = C * B_column * C.
    columns = [[signs[row] * matrix[column * 4 + row] * signs[column]
                for row in range(3)] for column in range(3)]
    a, b, c = columns
    cross = [a[1] * b[2] - a[2] * b[1],
             a[2] * b[0] - a[0] * b[2],
             a[0] * b[1] - a[1] * b[0]]
    determinant = sum(c[i] * cross[i] for i in range(3))
    if abs(determinant) < 1e-9 or not math.isfinite(determinant):
        raise RigDecodeError("FRAME_SINGULAR_REST_TRANSFORM")
    return {
        "original_d3dx_row_major": matrix,
        "basis_columns": columns,
        "origin": [matrix[12] * scale, matrix[13] * scale, -matrix[14] * scale],
        "determinant": determinant,
    }


class _FrameParser:
    def __init__(self, tokens: list[tuple[str, Any]], scale: float):
        self.tokens, self.i, self.scale = tokens, 0, scale
        self.frames: list[dict[str, Any]] = []
        self.skipped: collections.Counter[str] = collections.Counter()
        self.seen_names: set[str] = set()

    def peek(self) -> tuple[str, Any]:
        return self.tokens[self.i] if self.i < len(self.tokens) else ("eof", "")

    def take(self) -> tuple[str, Any]:
        value = self.peek()
        if value[0] == "eof":
            raise RigDecodeError("X_UNEXPECTED_END")
        self.i += 1
        return value

    def _skip(self) -> None:
        """Skip a data object or template without interpreting its semantics."""
        first = self.take()
        if first[0] == "name":
            self.skipped[str(first[1])] += 1
        # A declaration may have one optional name and a GUID before brace.
        # Search only the next small bounded prefix; never skip a sibling.
        for _ in range(5):
            kind, value = self.peek()
            if kind == "eof" or value == "}":
                return
            if value == "{":
                self.take()
                depth = 1
                while depth:
                    _, marker = self.take()
                    if marker == "{":
                        depth += 1
                    elif marker == "}":
                        depth -= 1
                return
            if value == ";":
                self.take()
                return
            self.take()

    def _matrix(self) -> list[float]:
        if self.peek()[0] == "name":
            self.take()  # optional object name
        if self.take()[1] != "{":
            raise RigDecodeError("FRAME_MATRIX_OPEN_BRACE_MISSING")
        values: list[float] = []
        while True:
            kind, value = self.take()
            if value == "}":
                break
            if kind == "number":
                values.append(float(value))
                if len(values) > 16:
                    raise RigDecodeError("FRAME_MATRIX_HAS_MORE_THAN_16_VALUES")
            elif value == "{":
                raise RigDecodeError("FRAME_MATRIX_NESTED_BLOCK")
        if len(values) != 16:
            raise RigDecodeError("FRAME_MATRIX_HAS_%d_VALUES" % len(values))
        return values

    def _frame(self, parent: int) -> None:
        self.take()  # Frame
        name = "frame_%d" % len(self.frames)
        if self.peek()[0] == "name":
            name = str(self.take()[1])
        if self.take()[1] != "{":
            raise RigDecodeError("FRAME_OPEN_BRACE_MISSING")
        if name.casefold() in self.seen_names:
            raise RigDecodeError("DUPLICATE_FRAME_NAME_" + name)
        self.seen_names.add(name.casefold())
        index = len(self.frames)
        if index >= MAX_FRAMES:
            raise RigDecodeError("FRAME_COUNT_LIMIT")
        row: dict[str, Any] = {
            "index": index, "name": name, "parent": parent,
            "rest": _converted_matrix(list(IDENTITY), self.scale),
            "matrix_declared": False,
        }
        self.frames.append(row)
        while True:
            kind, value = self.peek()
            if kind == "eof":
                raise RigDecodeError("FRAME_UNTERMINATED_" + name)
            if value == "}":
                self.take()
                break
            if kind == "name" and value == "Frame":
                self._frame(index)
            elif kind == "name" and value == "FrameTransformMatrix":
                self.take()
                if row["matrix_declared"]:
                    raise RigDecodeError("FRAME_DUPLICATE_TRANSFORM_" + name)
                row["rest"] = _converted_matrix(self._matrix(), self.scale)
                row["matrix_declared"] = True
            else:
                self._skip()

    def parse(self) -> tuple[list[dict[str, Any]], dict[str, int]]:
        while self.peek()[0] != "eof":
            if self.peek() == ("name", "Frame"):
                self._frame(-1)
            else:
                self._skip()
        if not self.frames:
            raise RigDecodeError("X_NO_FRAME_HIERARCHY")
        return self.frames, dict(sorted(self.skipped.items()))


def decode_rig(raw: bytes, *, source: str, unit_scale: float = 1.0) -> dict[str, Any]:
    if raw.startswith(LFS_PREFIX):
        raise RigDecodeError("LFS_POINTER_ONLY")
    if len(raw) < 16 or len(raw) > MAX_INPUT_BYTES or raw[:4] != b"xof ":
        raise RigDecodeError("X_HEADER_MISSING_OR_INPUT_LIMIT")
    version, encoding, precision = raw[4:8], raw[8:12], raw[12:16]
    if version not in (b"0302", b"0303"):
        raise RigDecodeError("X_UNSUPPORTED_VERSION_" + version.decode("ascii", "replace"))
    if precision not in (b"0032", b"0064"):
        raise RigDecodeError("X_UNSUPPORTED_FLOAT_PRECISION")
    if not math.isfinite(unit_scale) or unit_scale <= 0.0:
        raise RigDecodeError("UNIT_SCALE_MUST_BE_FINITE_POSITIVE")
    decoded=raw
    if encoding in (b"bzip",b"tzip"):
        from RanPort.Converters.x_compression import decompress_x
        try:
            decoded=decompress_x(raw,MAX_INPUT_BYTES)
        except ValueError as exc:
            raise RigDecodeError('X_COMPRESSED_OR_UNKNOWN_ENCODING_INVALID: '+str(exc)) from exc
    if decoded[8:12] == b"txt ":
        tokens = _tokens_text(decoded[16:])
    elif decoded[8:12] == b"bin ":
        tokens = _tokens_binary(decoded[16:], 4 if precision == b"0032" else 8)
    else:
        raise RigDecodeError("X_COMPRESSED_OR_UNKNOWN_ENCODING_" +
                             encoding.decode("ascii", "replace"))
    frames, skipped = _FrameParser(tokens, unit_scale).parse()
    return {
        "schema_version": 1,
        "status": "FRAME_HIERARCHY_EXTRACTED_UNVERIFIED",
        "source_path": source.replace("\\", "/"),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "source_bytes": len(raw),
        "x_version": version.decode("ascii"),
        "encoding": encoding.strip().decode("ascii"),
        "decompressed_x_sha256": hashlib.sha256(decoded).hexdigest(),
        "precision": precision.decode("ascii"),
        "unit_scale": unit_scale,
        "frame_count": len(frames),
        "root_count": sum(1 for f in frames if f["parent"] == -1),
        "frames": frames,
        "skipped_objects": skipped,
        "coordinate_profile": "PROPOSED_D3DX_LH_ROW_TO_GODOT_RH_Z_REFLECT",
        "limitations": [
            "Frame nodes are not proof of bone classification or skin binding",
            "No SkinWeights, mesh, inverse bind, animation, sockets or events decoded",
            "Native source handedness and unit scale require original renderer parity fixtures",
            "Do not release a character based on rest hierarchy alone",
        ],
    }


def convert_file(source: pathlib.Path, target: pathlib.Path,
                 unit_scale: float = 1.0) -> dict[str, Any]:
    """One immutable source -> verified-JSON output with explicit audit state."""
    result: dict[str, Any] = {"source_path": source.as_posix(), "state": "BLOCKED"}
    try:
        raw = source.read_bytes()
        rig = decode_rig(raw, source=source.as_posix(), unit_scale=unit_scale)
        target.parent.mkdir(parents=True, exist_ok=True)
        encoded = (json.dumps(rig, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")
        target.write_bytes(encoded)
        result.update(state=rig["status"], frame_count=rig["frame_count"],
                      encoding=rig["encoding"], sha256=hashlib.sha256(encoded).hexdigest(),
                      source_sha256=rig["source_sha256"], path=target.as_posix(),
                      skipped_objects=rig["skipped_objects"])
    except (OSError, RigDecodeError, ValueError) as exc:
        result["reason"] = str(exc)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source", type=pathlib.Path, help="One original .x input")
    group.add_argument("--source-dir", type=pathlib.Path, help="Full skeleton directory; no silent omission")
    parser.add_argument("--out", type=pathlib.Path, required=True, help="Generated IR directory")
    parser.add_argument("--unit-scale", type=float, default=1.0)
    parser.add_argument("--expected-frames-min", type=int, default=0)
    args = parser.parse_args(argv)
    if not math.isfinite(args.unit_scale) or args.unit_scale <= 0 or args.expected_frames_min < 0:
        parser.error("Invalid unit-scale or expected-frames-min")
    if args.source_dir and not args.source_dir.is_dir():
        parser.error("Source directory does not exist")
    sources = [args.source] if args.source else sorted(
        p for p in args.source_dir.rglob("*") if p.is_file() and not p.is_symlink())
    if not sources:
        parser.error("No original files")
    records: list[dict[str, Any]] = []
    for file in sources:
        rel = file.relative_to(args.source_dir) if args.source_dir else pathlib.Path(file.name)
        entry = {"source_path": file.as_posix(), "state": "BLOCKED_NON_X_FORMAT"}
        if file.suffix.casefold() == ".x":
            dest = args.out / rel.with_suffix(".rig.json")
            entry = convert_file(file, dest, args.unit_scale)
            if entry["state"].startswith("FRAME_HIERARCHY") and entry["frame_count"] < args.expected_frames_min:
                dest.unlink(missing_ok=True)
                entry.update(state="BLOCKED_FRAME_COUNT_BELOW_EXPECTATION",
                             reason="Expected at least %d frames" % args.expected_frames_min)
        else:
            entry["reason"] = "Not a DirectX .x source; needs separate format decoder"
        records.append(entry)
    catalog = {
        "schema_version": 1, "total_files": len(records),
        "state_counts": dict(collections.Counter(r["state"] for r in records)),
        "records": records,
        "parity_verified": False,
        "warning": "Parsed frame rest poses only; not a character, animation or skin converter",
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "rig_catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in catalog.items() if k != "records"}, indent=2))
    print("First blocked:", [r for r in records if r["state"].startswith("BLOCKED")][:5])
    return 0 if all(r["state"].startswith("FRAME_HIERARCHY") for r in records) else (
        2 if args.source else 0)  # whole-directory inventory may include other formats/pointers


if __name__ == "__main__":
    sys.exit(main())
