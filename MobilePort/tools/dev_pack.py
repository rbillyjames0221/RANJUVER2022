#!/usr/bin/env python3
"""Build and inspect reproducible UNSIGNED developer-only mobile content packs.

Only accepts pre-converted data; NEVER accept legacy executables, original
LFS pointer text or source/server configs. THIS IS NOT R2 PRODUCTION PUBLISHING.
A future release pipeline must use Ed25519 signed manifests, authenticated
approval, R2 staged immutable uploads and atomic client activation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile
import zipfile

REPO = Path(__file__).resolve().parents[2]
ALLOWED_EXTENSIONS = frozenset({
    ".json", ".glb", ".ktx2", ".png", ".jpg", ".jpeg", ".webp",
    ".ogg", ".opus", ".wav", ".basis", ".mesh", ".anim", ".atlas",
    ".shader", ".ranres",
})
MAX_FILES = 30_000
MAX_FILE_SIZE = 512 * 1024 * 1024
MAX_TOTAL_BYTES = 4 * 1024 * 1024 * 1024
ZIP_FIXED_DATE = (1980, 1, 1, 0, 0, 0)
LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"


def digest_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def is_nested(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def input_files(directory: Path) -> list[tuple[str, Path]]:
    if not directory.is_dir():
        raise ValueError("Pre-converted content input must be an existing directory.")
    if is_nested(directory, REPO / "RanClient") or is_nested(directory, REPO / "RanSource"):
        raise ValueError("Never package original RAN source/client roots directly.")
    files = []
    total_bytes = 0
    for candidate in sorted(directory.rglob("*")):
        if candidate.is_dir():
            continue
        if candidate.is_symlink() or not candidate.is_file():
            raise ValueError("Symlinks and non-files are forbidden: " + str(candidate))
        rel = candidate.relative_to(directory).as_posix()
        if candidate.suffix.lower() not in ALLOWED_EXTENSIONS:
            raise ValueError("Unapproved content suffix (convert first): " + rel)
        if rel.startswith("/") or ".." in PurePosixPath(rel).parts or "\\" in rel:
            raise ValueError("Unsafe content path: " + rel)
        if candidate.stat().st_size > MAX_FILE_SIZE:
            raise ValueError("File exceeds developer pack limit: " + rel)
        with candidate.open("rb") as stream:
            if stream.read(len(LFS_PREFIX)) == LFS_PREFIX:
                raise ValueError("Input is a Git LFS pointer, not a content asset: " + rel)
        total_bytes += candidate.stat().st_size
        if total_bytes > MAX_TOTAL_BYTES:
            raise ValueError("Converted input exceeds dev pack size limit.")
        files.append((rel, candidate))
        if len(files) > MAX_FILES:
            raise ValueError("Too many content files in developer pack.")
    if not files:
        raise ValueError("No converted files supplied.")
    return files


def build_pack(directory: Path, out_dir: Path, pack_id: str) -> dict:
    if not re.fullmatch("[a-z][a-z0-9_-]{0,63}", pack_id):
        raise ValueError("pack-id must be lowercase ASCII slug (1-64 chars).")
    if is_nested(out_dir, directory):
        raise ValueError("Output directory must not be inside the content input directory.")
    inputs = input_files(directory)
    out_dir.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(prefix="ranpack-", suffix=".tmp", dir=out_dir)
    os.close(fd)
    temporary = Path(temporary_name)
    entries = []
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED,
                             compresslevel=6, allowZip64=True) as archive:
            for rel, src in inputs:
                entry_hash = digest_file(src)
                info = zipfile.ZipInfo(rel, date_time=ZIP_FIXED_DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                with src.open("rb") as original, archive.open(info, "w", force_zip64=True) as target:
                    shutil.copyfileobj(original, target, length=1024 * 1024)
                entries.append({
                    "path": rel,
                    "sha256": entry_hash,
                    "bytes": src.stat().st_size,
                })
        pack_sha = digest_file(temporary)
        name = pack_sha + ".pack"
        final = out_dir / name
        os.replace(temporary, final)
        manifest = {
            "schema": "ran-mobile-dev-pack-v1",
            "pack_id": pack_id,
            "status": "UNSIGNED_DEV_ONLY_RELEASE_BLOCKED",
            "content_is_preconverted": True,
            "signature": None,
            "pack": {"filename": name, "sha256": pack_sha, "bytes": final.stat().st_size},
            "entries": entries,
        }
        manifest_path = out_dir / (pack_sha + ".json")
        manifest_path.write_text(
            json.dumps(manifest, sort_keys=True, indent=2) + "\n",
            encoding="utf-8")
        return manifest
    finally:
        temporary.unlink(missing_ok=True)


def verify_pack(pack: Path, manifest_path: Path) -> int:
    manifest = json.loads(manifest_path.read_text("utf-8"))
    if manifest.get("schema") != "ran-mobile-dev-pack-v1":
        raise ValueError("Unsupported unsigned development pack schema.")
    if manifest.get("status") != "UNSIGNED_DEV_ONLY_RELEASE_BLOCKED":
        raise ValueError("Not a valid developer-only manifest.")
    if manifest.get("pack", {}).get("sha256") != digest_file(pack):
        raise ValueError("Pack file SHA256 does not match manifest.")
    entries = manifest.get("entries")
    if not isinstance(entries, list):
        raise ValueError("Missing entry array.")
    expected = {row["path"]: row for row in entries}
    if len(expected) != len(entries):
        raise ValueError("Duplicate paths inside entry manifest.")
    with zipfile.ZipFile(pack, "r") as archive:
        names = archive.namelist()
        if len(names) != len(expected) or set(names) != set(expected):
            raise ValueError("Pack entries differ from manifest paths.")
        for name in names:
            if ".." in PurePosixPath(name).parts or name.startswith("/") or "\\" in name:
                raise ValueError("Unsafe file path in archive.")
            h = hashlib.sha256()
            count = 0
            with archive.open(name, "r") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    count += len(chunk)
                    if count > MAX_FILE_SIZE:
                        raise ValueError("Uncompressed file limit exceeded.")
                    h.update(chunk)
            if count != expected[name]["bytes"] or h.hexdigest() != expected[name]["sha256"]:
                raise ValueError("Hash/size mismatch: " + name)
    return len(expected)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="package already converted assets")
    build.add_argument("--input", type=Path, required=True)
    build.add_argument("--out", type=Path, required=True)
    build.add_argument("--pack-id", required=True)
    check = commands.add_parser("verify", help="verify a development archive and manifest")
    check.add_argument("--pack", type=Path, required=True)
    check.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "build":
        print(json.dumps(build_pack(args.input, args.out, args.pack_id), indent=2))
    else:
        print("Validated", verify_pack(args.pack, args.manifest), "converted files.",
              "UNSIGNED_DEV_ONLY; NOT authorized for R2 publishing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
