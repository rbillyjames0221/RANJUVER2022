"""Resolve exact external glTF image references from hydrated RAN textures.

Assimp's -fglb2 may emit standalone .tga image URI alongside the GLB.
Godot requires the relative image file to exist when importing the GLB.

Collision, traversal, ambiguity, missing hydration and invalid signatures are
reported, NEVER guessed or treated as successfully linked materials.
Original sources are not modified; sidecars are byte-for-byte copies.
"""
from __future__ import annotations

import hashlib
import pathlib
import shutil
from typing import Any, Mapping, Sequence

from RanPort.Converters.formats import inspect_header, HeaderError

IMAGE_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".bmp", ".tga"})
LFS_PREFIX = b"version https://git-lfs.github.com/spec/v1"


def image_index(paths: Sequence[pathlib.Path]) -> dict[str, list[pathlib.Path]]:
    result: dict[str, list[pathlib.Path]] = {}
    for path in paths:
        if path.suffix.casefold() in IMAGE_EXTENSIONS:
            result.setdefault(path.name.casefold(), []).append(path)
    return result


def _digest(path: pathlib.Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as fd:
        for block in iter(lambda: fd.read(1024 * 1024), b""):
            sha.update(block)
    return sha.hexdigest()


def stage_image_dependencies(
    image_uris: Sequence[str],
    scene_output: pathlib.Path,
    dest_root: pathlib.Path,
    available: Mapping[str, Sequence[pathlib.Path]],
    client_root: pathlib.Path,
) -> list[dict[str, Any]]:
    dependencies: list[dict[str, Any]] = []
    seen: set[str] = set()
    root = (dest_root / "assets").resolve()
    for uri in image_uris:
        key = uri.casefold()
        if key in seen:
            continue
        seen.add(key)
        entry: dict[str, Any] = {
            "uri": uri, "status": "BLOCKED",
            "evidence": "E1_ORIGINAL_IMAGE_LOOKUP",
        }
        dependencies.append(entry)
        p = pathlib.PurePosixPath(uri.replace("\\", "/"))
        if (not uri or p.is_absolute() or ".." in p.parts or
            ":" in uri or "?" in uri or "#" in uri or "\0" in uri or
            p.suffix.casefold() not in IMAGE_EXTENSIONS):
            entry["reason"] = "UNSAFE_OR_UNSUPPORTED_IMAGE_URI"
            continue
        destination = scene_output.parent.joinpath(*p.parts)
        if not destination.resolve().is_relative_to(root):
            entry["reason"] = "IMAGE_PATH_ESCAPES_OUTPUT"
            continue
        matches = list(available.get(p.name.casefold(), []))
        if not matches:
            entry["reason"] = "ORIGINAL_TEXTURE_NOT_FOUND"
            continue
        # Never choose arbitrarily when different RAN texture packages reuse a
        # filename. A future per-material source family/owner map is required.
        if len(matches) > 1:
            entry["reason"] = "AMBIGUOUS_TEXTURE_BASENAME"
            entry["candidates"] = [
                "RanClient/" + match.relative_to(client_root).as_posix()
                for match in matches[:50]
            ]
            continue
        original = matches[0]
        entry["source"] = "RanClient/" + original.relative_to(client_root).as_posix()
        if original.stat().st_size <= 512:
            with original.open("rb") as file:
                if file.read(len(LFS_PREFIX)).startswith(LFS_PREFIX):
                    entry["reason"] = "POINTER_BLOCKED"
                    continue
        try:
            entry["source_probe"] = inspect_header(original)
        except HeaderError as exc:
            entry["reason"] = "BAD_SOURCE_IMAGE_HEADER: %s" % exc
            continue
        source_sha = _digest(original)
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            if not destination.is_file() or _digest(destination) != source_sha:
                entry["reason"] = "OUTPUT_COLLISION_DIFFERENT_SOURCE"
                continue
        else:
            shutil.copyfile(original, destination)
        entry.update(
            status="STAGED_UNVERIFIED", reason="Godot import and pixel parity required",
            source_sha256=source_sha,
            sha256=_digest(destination), bytes=destination.stat().st_size,
            path="res://generated/assets/" +
                 destination.resolve().relative_to(root).as_posix(),
            evidence="E2_BYTE_IDENTICAL_IMAGE_SIDECAR",
        )
    return dependencies
