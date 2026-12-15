"""Resume a read-only conversion of a pointer checkout against a verified LFS cache.

Keep the original pointers for reproducibility. --objects takes git's local LFS
object directory. --overlay takes an equivalent, separately hydrated RanClient.
Each completed record is published last, after all outputs exist and are hashed.
"""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from . import animation_bin, animation_cfg, attachment, character_config, egp, skin_piece
from . import texture_material, world_geometry, world_metadata, world_navigation, x_skeleton
from .game_data import decode_items
from .skill_data import decode_skills
from .crow_data import decode_crows
from .quest_data import decode_quest
from .dialogue_data import decode_dialogue
from .world_catalog import decode_mst, decode_level
from .assimp_glb import export_command
from .formats import inspect_header
from .gltf_audit import inspect_glb
from .localization import write_text_registry
from .mxf import decode_x
from .pipeline import AUDIO, EXCLUDED, IMAGES, TOOL, classify, digest, list_files, pointer
from .ui import write_registry

DECODERS = {
    ("GAME_DATA", ".isf"): decode_items,
    ("GAME_DATA", ".ssf"): decode_skills,
    ("GAME_DATA", ".mnsf"): decode_crows,
    ("GAME_DATA", ".mst"): decode_mst,
    ("LEVEL", ".lev"): decode_level,
    ("QUEST", ".qst"): decode_quest,
    ("NPC_TALK", ".ntk"): decode_dialogue,
    ("ANIMATION", ".cfg"): animation_cfg.decode_cfg,
    ("ANIMATION", ".bin"): animation_bin.decode_bin,
    ("SKINOBJECT", ".chf"): character_config.decode_chf,
    ("SKINOBJECT", ".cps"): skin_piece.decode_metadata,
    ("SKINOBJECT", ".abl"): attachment.decode_abl,
    ("SKINOBJECT", ".abf"): attachment.decode_abf,
    ("SKINOBJECT", ".aps"): attachment.decode_aps,
    ("VFX", ".egp"): egp.decode_egp,
    ("WORLD", ".wld"): world_navigation.decode_world,
    ("WORLD", ".mmp"): world_metadata.decode_mmp,
}


def converter_id():
    h = hashlib.sha256()
    for src in sorted(Path(__file__).parent.glob("*.py")):
        h.update(src.name.encode())
        h.update(src.read_bytes())
    return h.hexdigest()


def dump(path, record):
    raw = (json.dumps(record, allow_nan=False, separators=(",", ":")) + "\n").encode()
    if path.suffix == ".gz":
        raw = gzip.compress(raw, compresslevel=1, mtime=0)
    path.write_bytes(raw)


def atomic_json(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
    try:
        dump(tmp, data)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def safe_file(base, path):
    if path.is_symlink() or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError("Unsafe file outside input or cache")
    return path.is_file()


def source_for(root, rel, overlay, objects):
    original = root / rel
    mark = pointer(original)
    if mark is None:
        return original, digest(original), False
    oid, size = mark["oid"], mark["declared_size"]
    if not oid or not size:
        raise ValueError("Malformed LFS pointer")
    for base, leaf in ((overlay, rel), (objects, Path(oid[:2], oid[2:4], oid))):
        if base is None:
            continue
        path = base / leaf
        if safe_file(base, path):
            if path.stat().st_size != size or digest(path) != oid:
                raise ValueError("LFS length or SHA-256 mismatch")
            return path, oid, True
    return None, oid, True


def convert(source, rel, family, target):
    ext = rel.suffix.casefold()
    name = rel.as_posix()
    decoder = DECODERS.get((family, ext))
    if decoder:
        data = decoder(source.read_bytes(), name)
        if decoder is animation_cfg.decode_cfg and "core" in data:
            data["timeline"] = animation_cfg.timeline(data)
        dump(target / ("data.json.gz" if ext == ".bin" else "data.json"), data)
        return data["status"]
    if family == "WORLD" and ext == ".wld0":
        meshes, report = world_geometry.decode_wld0(source.read_bytes())
        (target / "world.glb").write_bytes(world_geometry.to_glb(meshes, report))
        (target / "collision.bin").write_bytes(world_geometry.collision_blob(meshes))
        dump(target / "world.json", report)
        return report["status"]
    if family in {"SKELETON", "SKIN", "OBJECT_MESH"} and ext in {".x", ".mxf"}:
        raw = decode_x(source.read_bytes(), ext)
        if family == "SKELETON":
            data = x_skeleton.decode_rig(raw, source=name)
        else:
            with tempfile.TemporaryDirectory() as tmp:
                x = Path(tmp) / "input.x"
                restored = []
                if family == "SKIN":
                    from .skin_frames import complete_frames
                    raw, restored = complete_frames(raw)
                x.write_bytes(raw)
                glb = target / "model.glb"
                subprocess.run(export_command(x, glb),
                               check=True, timeout=120, capture_output=True, cwd=tmp)
                data = inspect_glb(glb)
                if not data["mesh_count"]:
                    raise ValueError("GLB has no meshes")
                data["status"] = family + "_GLB_PREVIEW"
                if family == "SKIN":
                    from .skin_audit import inspect
                    from .skin_frames import is_rigid_binary
                    if not data["skin_count"] and data["index_triangle_count"] and is_rigid_binary(raw):
                        data["status"] = "RIGID_GLB_PREVIEW_ATTACHMENT_PENDING"
                    else:
                        data["weights"] = inspect(glb.read_bytes())
                if restored:
                    data["bind_frames_from_offsets"] = restored
                    data["status"] += "_DERIVED_BINDS"
                if data["has_external_uris"]:
                    data["status"] += "_TEXTURES_PENDING"
        dump(target / "data.json", data)
        return data["status"]
    if family in {"TEXTURE", "DATA_TEXTURE"} and ext in IMAGES | {".dds", ".mtf"}:
        rec = texture_material.stage_texture(source, target / "image.png", original_name=rel.name)
        rec.update(source=name, png="image.png")
        dump(target / "texture.json", rec)
        return rec["status"]
    if family in {"BGM", "SFX"} and ext in AUDIO:
        dest = target / ("sound" + ext)
        shutil.copyfile(source, dest)
        inspect_header(dest)
        if digest(dest) != digest(source):
            raise ValueError("Staged audio mismatch")
        return "AUDIO_STAGED"
    return "NO_DECODER"


def valid_record(folder, expected):
    marker = folder / "record.json"
    if not safe_file(folder, marker):
        return False
    try:
        rec = json.loads(marker.read_bytes())
        if any(rec.get(k) != v for k, v in expected.items()):
            return False
        if not rec["outputs"] or not isinstance(rec["outputs"], dict):
            return False
        return all(Path(key).name == key and safe_file(folder, folder / key)
                   and digest(folder / key) == sha for key, sha in rec["outputs"].items())
    except (KeyError, TypeError, ValueError, OSError):
        return False


def process(job):
    root, out, rel, overlay, objects, version = job
    family = classify(rel)
    row = {"source": rel.as_posix(), "family": family}
    if family in EXCLUDED | TOOL:
        return dict(row, state="EXCLUDED")
    try:
        source, oid, is_lfs = source_for(root, rel, overlay, objects)
        row.update(sha256=oid, lfs=is_lfs)
        if source is None:
            return dict(row, state="LFS_MISSING")
        row.update(verified_lfs=is_lfs, size=source.stat().st_size)
        if family == "GUI":
            return dict(row, state="GUI_SOURCE")
        key = hashlib.sha256((row["source"] + oid + version).encode()).hexdigest()
        folder = out / "assets" / key[:2] / key
        if not folder.resolve().is_relative_to(out) or folder.is_symlink():
            raise ValueError("Unsafe output folder")
        if valid_record(folder, row):
            return json.loads((folder / "record.json").read_bytes())
        folder.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
            stage = Path(tmp)
            state = convert(source, rel, family, stage)
            if state == "NO_DECODER":
                return dict(row, state=state)
            files = {p.name: digest(p) for p in sorted(stage.iterdir()) if p.is_file()}
            if not files:
                raise ValueError("Decoder emitted no files")
            result = dict(row, state=state, folder=folder.relative_to(out).as_posix(), outputs=files)
            folder.mkdir(exist_ok=True)
            for name in files:
                (stage / name).replace(folder / name)
            atomic_json(folder / "record.json", result)
            return result
    except Exception as exc:
        return dict(row, state="FAILED", reason=f"{type(exc).__name__}: {str(exc)[:240]}")


def run(root, out, overlay=None, objects=None, workers=1):
    root, out = root.resolve(), out.resolve()
    if not 1 <= workers <= 8:
        raise ValueError("Use 1-8 workers")
    for source in (root, overlay, objects):
        if source and (out.is_relative_to(source.resolve()) or source.resolve().is_relative_to(out)):
            raise ValueError("Input and output must be separate")
    out.mkdir(parents=True, exist_ok=True)
    version = converter_id()
    rels = [rel for _, rel in list_files(root)]
    if not rels or len({p.as_posix().casefold() for p in rels}) != len(rels):
        raise ValueError("Empty input or case collision")
    jobs = ((root, out, rel, overlay, objects, version) for rel in rels)
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for row in pool.map(process, jobs, chunksize=8):
            rows.append(row)
            if len(rows) % 1000 == 0:
                print("Processed", len(rows), "/", len(rels), flush=True)
    gui = root / "RAN EP7/data/gui"
    if (gui / "XMLList.ini").is_file():
        for file, fn in (("ui_registry.json", write_registry), ("text_registry.json", write_text_registry)):
            if (out / file).is_symlink():
                raise ValueError("Unsafe registry destination")
            registry = fn(gui, out / file)
            by_name = {x["file"].casefold(): x["state"] for x in registry["sources"]}
            if file == "ui_registry.json":
                by_name["xmllist.ini"] = "LIST_PARSED"
            sha = digest(out / file)
            for row in rows:
                name = Path(row["source"]).name.casefold()
                if row["state"] == "GUI_SOURCE" and name in by_name:
                    row.update(state=by_name[name], outputs={file: sha}, folder=".")
    stats = {"total": len(rows), "states": dict(sorted(Counter(r["state"] for r in rows).items())),
             "lfs_paths_verified": sum(bool(r.get("verified_lfs")) for r in rows),
             "lfs_bytes_verified": sum(r["size"] for r in rows if r.get("verified_lfs")),
             "unique_lfs_verified": len({r["sha256"] for r in rows if r.get("verified_lfs")}),
             "paths_with_outputs": sum(bool(r.get("outputs")) for r in rows),
             "converter_id": version, "original_parity_verified": False}
    atomic_json(out / "corpus.json", dict(stats, files=rows))
    atomic_json(out / "summary.json", stats)
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("RanClient"))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--overlay", type=Path)
    parser.add_argument("--objects", type=Path)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--expect-files", type=int)
    parser.add_argument("--expect-lfs", type=int)
    args = parser.parse_args()
    result = run(args.root, args.out, args.overlay, args.objects, args.workers)
    print(json.dumps(result, indent=2))
    if ((args.expect_files is not None and result["total"] != args.expect_files) or
            (args.expect_lfs is not None and result["lfs_paths_verified"] != args.expect_lfs)):
        raise SystemExit("Source coverage incomplete. Inspect corpus.json")
    if result["states"].get("FAILED") or result["states"].get("LFS_MISSING"):
        raise SystemExit(2)
