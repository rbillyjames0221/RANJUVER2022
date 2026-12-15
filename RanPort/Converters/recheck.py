"""Retry failed inputs from a prior corpus report, verifying source identity.

Preserve historical results as such. This merges audit records, not the binary
output trees. Paths, families, pointer IDs and ordinary file hashes must match.
"""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import subprocess
from .corpus import DECODERS, atomic_json, converter_id, process
from .pipeline import classify, digest, list_files, pointer


def select(root, previous, extensions=()):
    by_path = {row["source"]: row for row in previous["files"]}
    if len(by_path) != len(previous["files"]) or len(by_path) != previous["total"]:
        raise ValueError("Invalid baseline file count")
    selected = []
    for path, rel in list_files(root):
        row = by_path.pop(rel.as_posix())
        if row["family"] != classify(rel):
            raise ValueError("Family changed, run a full conversion")
        if row["state"] == "EXCLUDED":
            continue
        mark = pointer(path)
        if row.get("sha256") != (mark["oid"] if mark else digest(path)):
            raise ValueError("Source changed, run a full conversion")
        if mark and (not row.get("verified_lfs") or mark["declared_size"] != row.get("size")):
            raise ValueError("Prior LFS verification missing")
        ext = rel.suffix.casefold()
        if extensions:
            # An extension can span several families. Patch and game data BINs
            # must never be sent through the animation reader.
            if (row["state"] in ("FAILED", "NO_DECODER") and ext in extensions
                    and (row["family"], ext) in DECODERS):
                selected.append(rel)
        elif row["state"] == "FAILED" or (row["family"] == "ANIMATION" and ext == ".cfg"):
            selected.append(rel)
    if by_path:
        raise ValueError("Removed inputs, run a full conversion")
    return selected


def run(baseline, out, fetch, extensions=()):
    root = Path("RanClient").resolve()
    out = out.resolve()
    objects = Path(".git/lfs/objects").resolve()
    if out.is_relative_to(root) or out.is_relative_to(objects) or out.exists():
        raise ValueError("Use an empty, separate output")
    previous = json.loads(baseline.read_bytes())
    selected = select(root, previous, extensions)
    if extensions and not selected:
        raise ValueError("No supported gaps matched the requested extensions")
    if fetch:
        names = [(Path("RanClient") / p).as_posix() for p in selected if pointer(root / p)]
        if any(any(c in name for c in ",*?[]!\n") for name in names):
            raise ValueError("Cannot represent path in LFS include filter")
        for i in range(0, len(names), 300):
            subprocess.run(["git", "-c", "lfs.concurrenttransfers=8", "lfs", "fetch",
                            "--include=" + ",".join(names[i:i+300]), "--exclude=", "origin", "HEAD"], check=True)
    out.mkdir(parents=True)
    revision = converter_id()
    jobs = ((root, out, rel, None, objects, revision) for rel in selected)
    with ProcessPoolExecutor(max_workers=3) as pool:
        changes = {r["source"]: r for r in pool.map(process, jobs, chunksize=4)}
    rows = []
    recovered = newly_supported = 0
    for old in previous["files"]:
        new = changes.get(old["source"])
        if new is None:
            rows.append(dict(old, prior_observation=True))
            continue
        if new.get("sha256") != old["sha256"] or new.get("verified_lfs") != old["verified_lfs"]:
            raise ValueError("Retry missing original bytes")
        if old.get("outputs") and not new.get("outputs"):
            raise ValueError("Previously processed input regressed")
        recovered += int(old["state"] == "FAILED" and bool(new.get("outputs")))
        newly_supported += int(old["state"] == "NO_DECODER" and bool(new.get("outputs")))
        rows.append(new)
    stats = {key: previous[key] for key in ("total", "lfs_paths_verified", "lfs_bytes_verified", "unique_lfs_verified")}
    stats.update(states=dict(sorted(Counter(x["state"] for x in rows).items())),
                 converter_id=revision, previous_converter_id=previous["converter_id"],
                 prior_report_sha256=digest(baseline), paths_with_outputs=sum(bool(x.get("outputs")) for x in rows),
                 retried=len(changes), recovered=recovered, newly_supported=newly_supported,
                 original_parity_verified=False)
    atomic_json(out / "summary.json", stats)
    atomic_json(out / "corpus.json", dict(stats, files=rows))
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--retry-extension", action="append", default=[], type=str.casefold,
                        help="Retry only failed or previously unsupported registered formats, e.g. .abl. Repeatable.")
    a = parser.parse_args()
    result = run(a.baseline, a.out, a.fetch, a.retry_extension)
    print(json.dumps(result, indent=2))
    if result["states"].get("FAILED") or result["states"].get("NO_DECODER"):
        print("Conversion remains incomplete. See the per-file report.")
