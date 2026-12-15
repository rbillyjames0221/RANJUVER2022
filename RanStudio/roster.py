"""Resolve direct character references against the complete, read-only client index."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path, PurePosixPath
from RanPort.Converters.corpus import atomic_json, source_for
from RanPort.Converters.character_config import decode_chf
from RanPort.Converters.pipeline import classify, list_files


class Index:
    def __init__(self, paths):
        self.paths = defaultdict(list)
        self.stems = defaultdict(list)
        for p in paths:
            family = classify(p)
            if family not in {"SKINOBJECT", "SKELETON", "ANIMATION", "SKIN"}:
                continue
            for alias in {p.name, PurePosixPath(*p.parts[3:]).as_posix()}:
                self.paths[family, alias.casefold()].append(p)
            if family in {"SKELETON", "SKIN"} and p.suffix.casefold() in (".x", ".mxf"):
                self.stems[family, p.stem.casefold()].append(p)

    def resolve(self, role, family, reference):
        record = {"role": role, "reference": reference}
        text = reference.replace(chr(92), "/")
        if not text or ":" in text or any(x in ("", ".", "..") for x in text.split("/")):
            return dict(record, state="INVALID")
        paths = self.paths.get((family, text.casefold()))
        if not paths and family in {"SKELETON", "SKIN"} and "/" not in text and PurePosixPath(text).suffix.casefold() in (".x", ".mxf"):
            paths = self.stems.get((family, PurePosixPath(text).stem.casefold()))
        if not paths:
            return dict(record, state="MISSING")
        if len(paths) != 1:
            return dict(record, state="AMBIGUOUS")
        return dict(record, state="FOUND", path=paths[0].as_posix())


def inspect(root, overlay=None, objects=None):
    files = [p for _, p in list_files(root)]
    index = Index(files)
    rows = []
    refs = Counter()
    for p in files:
        if classify(p) != "SKINOBJECT" or p.suffix.casefold() != ".chf":
            continue
        row = {"source": p.as_posix(), "dependencies": []}
        rows.append(row)
        try:
            src, sha, _ = source_for(root, p, overlay, objects)
            row["sha256"] = sha
            if src is None:
                row["state"] = "LFS_MISSING"
                continue
            if not src.stat().st_size:
                row["state"] = "EMPTY_SOURCE"
                continue
            decoded = decode_chf(src.read_bytes(), p.as_posix())
            deps = [index.resolve("Skeleton", "SKELETON", decoded["skeleton"])]
            for slot in decoded["slots"]:
                if slot["reference"]:
                    deps.append(index.resolve("Slot %d" % slot["slot"], "SKINOBJECT", slot["reference"]))
            for clip in decoded["animations"]:
                for label, key in (("Clip CFG", "cfg_candidate"), ("Clip BIN", "bin_candidate")):
                    deps.append(index.resolve(label, "ANIMATION", clip[key]))
            refs.update(x["state"] for x in deps)
            issues = sum(x["state"] != "FOUND" for x in deps)
            row.update(state="REFERENCE_GAPS" if issues else "DIRECT_PATHS_FOUND",
                       missing_or_invalid=issues, dependencies=deps,
                       decoder_state=decoded["status"], tail_bytes=decoded["tail_bytes"],
                       clips=len(decoded["animations"]), skeleton=decoded["skeleton"])
        except (OSError, ValueError) as exc:
            row.update(state="FAILED", reason=str(exc)[:180])
    return {"schema": "ran-roster-v1", "total": len(rows), "references": dict(refs),
            "states": dict(Counter(x["state"] for x in rows)), "files": rows,
            "assembly_verified": False, "original_parity_verified": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("RanClient"))
    parser.add_argument("--objects", type=Path)
    parser.add_argument("--overlay", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    dest = args.out.absolute()
    if dest.exists() or any(base and dest.resolve().is_relative_to(base.resolve())
                            for base in (args.root, args.overlay, args.objects)):
        parser.error("Choose a new report outside the input folders")
    data = inspect(args.root, args.overlay, args.objects)
    dest.parent.mkdir(parents=True, exist_ok=True)
    atomic_json(dest, data)
    print(json.dumps({k: v for k, v in data.items() if k != "files"}, indent=2))
    if not data["total"] or set(data["states"]) & {"FAILED", "LFS_MISSING"}:
        raise SystemExit(2)
