"""Load the original RAN BYTECRYPT substitution tables from RanSource.

This is an offline content-file codec, NOT login/network encryption.
ByteCrypt.cpp maps EMBYTECRYPT_* to fixed 256-byte substitution arrays.
The original C++ applies byte_encode/decode separately for each basestream
read/write, but the substitution is position-independent. Do not infer that
an asset format is understood merely because its payload is decoded.
"""
from __future__ import annotations

from functools import lru_cache
import hashlib
import pathlib
import re

SOURCE_FILES = ("ByteCryptDef.h", "ByteCryptDefVer1.h",
                "ByteCryptDefVer2.h", "ByteCrypt.cpp")
TABLE_RE = re.compile(
    r"\bUCHAR\s+(ARRAY_[A-Za-z0-9_]+)\s*\[\s*256\s*\]\s*=\s*\{(.*?)\}\s*;",
    re.DOTALL,
)
MAP_RE = re.compile(
    r"ARRAY_USE\s*\[\s*EMBYTECRYPT_([A-Z0-9_]+)\s*\]\s*\[\s*i\s*\]"
    r"\s*=\s*(ARRAY_[A-Za-z0-9_]+)\s*\[\s*i\s*\]",
)


class ByteCryptError(ValueError):
    pass


def source_directory() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parents[2] / "RanSource" / "Lib_Engine" / "Common"


@lru_cache(maxsize=8)
def _load(directory: str) -> tuple[dict[str, bytes], str]:
    folder = pathlib.Path(directory)
    fragments: dict[str, str] = {}
    for filename in SOURCE_FILES:
        path = folder / filename
        if not path.is_file():
            raise ByteCryptError("MISSING_ORIGINAL_SOURCE_" + str(path))
        fragments[filename] = path.read_text(encoding="utf-8-sig")
    # Strip C/C++ comments before scanning for numeric arrays.
    full_source = "\n".join(fragments.values())
    source_hash = hashlib.sha256(full_source.encode("utf-8")).hexdigest()
    stripped = re.sub(r"/\*.*?\*/", "", full_source, flags=re.DOTALL)
    stripped = re.sub(r"//[^\n]*", "", stripped)
    tables: dict[str, bytes] = {}
    for match in TABLE_RE.finditer(stripped):
        name, values = match.groups()
        entries = re.findall(r"\b(?:0[xX][0-9a-fA-F]+|\d+)\b", values)
        try:
            parsed = [int(value, 0) for value in entries]
        except ValueError as exc:
            raise ByteCryptError("INVALID_SOURCE_TABLE_" + name) from exc
        if len(parsed) != 256 or set(parsed) != set(range(256)):
            raise ByteCryptError("NOT_256_BYTE_PERMUTATION_" + name)
        if name in tables:
            raise ByteCryptError("DUPLICATE_SOURCE_TABLE_" + name)
        tables[name] = bytes(parsed)
    resolved: dict[str, bytes] = {}
    for mode, table_name in MAP_RE.findall(stripped):
        if mode in resolved or table_name not in tables:
            raise ByteCryptError("BAD_SOURCE_MAPPING_" + mode)
        resolved[mode] = tables[table_name]
    for necessary in ("NONE", "OLD", "CFG", "BIN", "LEVEL", "WLD", "EGP"):
        if necessary not in resolved:
            raise ByteCryptError("MISSING_MODE_" + necessary)
    if len(resolved) != 43:
        raise ByteCryptError("EXPECTED_43_ORIGINAL_MODES_GOT_%d" % len(resolved))
    return resolved, source_hash


class OriginalByteCrypt:
    def __init__(self, directory: pathlib.Path | None = None):
        location = (directory or source_directory()).resolve()
        self._tables, self.source_sha256 = _load(str(location))
        self.modes = frozenset(self._tables)

    def encode(self, mode: str, data: bytes) -> bytes:
        if mode not in self._tables:
            raise ByteCryptError("UNKNOWN_ORIGINAL_MODE_" + mode)
        return data.translate(self._tables[mode])

    def decode(self, mode: str, data: bytes) -> bytes:
        if mode not in self._tables:
            raise ByteCryptError("UNKNOWN_ORIGINAL_MODE_" + mode)
        encoded = self._tables[mode]
        inverse = bytearray(256)
        for i, cipher in enumerate(encoded):
            inverse[cipher] = i
        return data.translate(bytes(inverse))
