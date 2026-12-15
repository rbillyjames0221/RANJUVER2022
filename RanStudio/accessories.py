"""Check ABL → ABF → APS/CPS links against a read-only RanClient checkout."""
import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

from RanPort.Converters.corpus import DECODERS, atomic_json, source_for
from RanPort.Converters.mxf import decode_x
from RanPort.Converters.pipeline import classify, list_files
from RanPort.Converters.x_skeleton import decode_rig
from .roster import Index


def inspect(root, overlay=None, objects=None):
    files = [rel for _, rel in list_files(root)]
    index = Index(files)

    @lru_cache(maxsize=2048)
    def load(path):
        rel = Path(path)
        source, sha, _ = source_for(root, rel, overlay, objects)
        if source is None:
            raise ValueError("Missing LFS content for " + path)
        ext = rel.suffix.casefold()
        if classify(rel) == "SKELETON":
            frames = decode_rig(decode_x(source.read_bytes(), ext), source=path)["frames"]
            return Counter(frame["name"] for frame in frames), sha
        decoder = DECODERS.get(("SKINOBJECT", ext))
        if not decoder or classify(rel) != "SKINOBJECT":
            raise ValueError("Unsupported accessory dependency " + path)
        return decoder(source.read_bytes(), path), sha

    rows = []
    for rel in files:
        if rel.suffix.casefold() != ".abl" or classify(rel) != "SKINOBJECT":
            continue
        row = {"source": rel.as_posix(), "dependencies": [], "partial": [], "pieces": []}
        rows.append(row)
        try:
            _check(row, load, index)
            missing = sum(d["state"] != "FOUND" for d in row["dependencies"])
            row["missing_or_invalid"] = missing
            row["state"] = "REFERENCE_GAPS" if missing else "ATTACHMENT_PATHS_FOUND"
        except (ValueError, OSError) as exc:
            row.update(state="FAILED", reason=str(exc)[:200])

    return {"schema": "ran-accessories-v1", "total": len(rows), "files": rows,
            "states": dict(Counter(r["state"] for r in rows)),
            "partial_chains": sum(bool(r["partial"]) for r in rows),
            "bones": dict(Counter(d["state"] for r in rows for d in r["dependencies"]
                                  if d["role"] == "Mount bone")),
            "assembly_verified": False, "original_parity_verified": False}


def _check(row, load, index):
    deps = row["dependencies"]

    def resolve(role, family, name):
        ref = index.resolve(role, family, name)
        deps.append(ref)
        return ref.get("path")

    def read(path):
        decoded, sha = load(path)
        if not decoded["status"].endswith("_METADATA_DECODED"):
            row["partial"].append({"source": path, "state": decoded["status"]})
        return decoded, sha

    link, row["sha256"] = read(row["source"])
    row["bone"] = link["bone"]
    rig = resolve("Host skeleton", "SKELETON", link["skeleton"])
    if rig:
        names, _ = load(rig)
        count = names[link["bone"]]
        state = "FOUND" if count == 1 else "AMBIGUOUS" if count else "MISSING"
        deps.append({"role": "Mount bone", "reference": link["bone"], "state": state})
    if link["mask"]:
        resolve("Mask", "SKINOBJECT", link["mask"])
    abf = resolve("Accessory", "SKINOBJECT", link["attachment"])
    if not abf:
        return
    if Path(abf).suffix.casefold() != ".abf":
        raise ValueError("Expected an ABF accessory")
    body, _ = read(abf)
    accessory_rig = resolve("Accessory skeleton", "SKELETON", body["skeleton"])
    for clip in body["animations"]:
        resolve("Clip CFG", "ANIMATION", clip["cfg_candidate"])
        resolve("Clip BIN", "ANIMATION", clip["bin_candidate"])
    for slot in body["slots"]:
        if not slot["reference"]:
            continue
        part = resolve("Slot %d" % slot["slot"], "SKINOBJECT", slot["reference"])
        if not part:
            continue
        if Path(part).suffix.casefold() not in (".aps", ".cps"):
            raise ValueError("Expected an APS or CPS piece")
        piece, _ = read(part)
        piece_rig = resolve("Piece skeleton", "SKELETON", piece["skeleton"]["text"])
        if accessory_rig and piece_rig and piece_rig != accessory_rig:
            deps[-1]["state"] = "SKELETON_MISMATCH"
        mesh = resolve("Mesh file", "SKIN", piece["skin"]["text"])
        row["pieces"].append({"slot": slot["slot"], "path": part, "mesh": mesh,
                              "container": piece["mesh"]["text"]})
    if not any(slot["reference"] for slot in body["slots"]):
        deps.append({"role": "Piece", "reference": abf, "state": "NO_PIECES"})


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=Path("RanClient"))
    cli.add_argument("--objects", type=Path)
    cli.add_argument("--overlay", type=Path)
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    out = args.out.resolve()
    if args.out.is_symlink() or out.exists() or any(p and out.is_relative_to(p.resolve())
                                                   for p in (args.root, args.objects, args.overlay)):
        cli.error("Choose a new report outside all inputs")
    report = inspect(args.root, args.overlay, args.objects)
    out.parent.mkdir(exist_ok=True, parents=True)
    atomic_json(out, report)
    print(json.dumps({k: v for k, v in report.items() if k != "files"}, indent=2))
    if not report["total"] or report["states"].get("FAILED"):
        raise SystemExit(2)
