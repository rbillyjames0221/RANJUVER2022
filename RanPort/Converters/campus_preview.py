"""Build original school worlds with immutable LFS inputs and native collision.

The default adds all three first-floor interiors to the offline scene roster.
--exteriors additionally attempts the three outdoor school worlds. A world is
installed only after textured geometry, collision and navigation are present.
"""
import argparse
import gc
import json
from pathlib import Path
import shutil
import subprocess

from . import character_build, world_build
from .corpus import source_for
from .game_catalog import fetch
from .texture_material import TextureError, TextureResolver, uniform_image_evidence
from .world_geometry import inspect_wld0_materials
from .world_navigation import decode_navigation

INTERIORS = ("innerzone_01", "innerzone_21", "innerzone_31")
EXTERIORS = ("w_school_01", "w_school_02", "w_school_03")


def build(client, output, work, godot="godot", do_fetch=False, exteriors=False):
    if work.exists() or work.resolve().is_relative_to(client.resolve()) or work.resolve().is_relative_to(output.resolve()):
        raise ValueError("Use a new work directory outside client and runtime output")
    roster_path = output / "roster.json"
    roster = json.loads(roster_path.read_text())
    world_catalog = json.loads((output / "world_catalog.json").read_text())
    work.mkdir(parents=True)
    runtime = work / "sources"
    objects = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()) / "lfs/objects"
    names = INTERIORS + (EXTERIORS if exteriors else ())
    files = {p.name.lower(): p.relative_to(client) for p in (client / "data/map").iterdir() if p.is_file()}
    worlds = [files[name + ".wld0"] for name in names]
    native_worlds = [files[name + ".wld"] for name in names]
    if do_fetch:
        fetch(client, worlds + native_worlds)
    evidence, dependencies = {}, set(worlds + native_worlds)

    def stage(relative):
        original, sha, _ = source_for(client, relative, None, objects)
        if original is None:
            raise ValueError("Unhydrated campus source " + relative.as_posix())
        target = runtime / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(original, target)
        evidence[relative.as_posix()] = dict(sha256=sha, bytes=original.stat().st_size)
        return target

    resolver = TextureResolver(client, identical_duplicates=True)
    equivalent_images = {}

    def texture_path(reference):
        try:
            return resolver.resolve(reference).relative_to(client)
        except TextureError:
            candidates = resolver.candidates(reference)
            if len(candidates) < 2:
                raise
            relative_paths = [p.relative_to(client) for p in sorted(candidates)]
            if do_fetch:
                fetch(client, relative_paths)
            proofs = []
            for relative in relative_paths:
                original, sha, _ = source_for(client, relative, None, objects)
                if original is None:
                    raise ValueError("Unhydrated duplicate texture " + relative.as_posix())
                proof = uniform_image_evidence(original, original_name=relative.name)
                if proof["source_sha256"] != sha:
                    raise ValueError("Duplicate texture changed during verification")
                proofs.append(dict(path=relative.as_posix(), **proof))
            if any(p["rgba"] != proofs[0]["rgba"] for p in proofs[1:]):
                raise TextureError("Ambiguous duplicate texture colors: " + reference)
            equivalent_images[reference] = dict(selected=relative_paths[0].as_posix(),
                status="UNIFORM_BASE_IMAGE_EQUIVALENCE_ONLY", candidates=proofs)
            return relative_paths[0]
    for relative in worlds:
        original = stage(relative)
        data = inspect_wld0_materials(original.read_bytes())
        gc.collect()
        for material in data["materials"]:
            reference = material["texture"]
            if reference:
                dependencies.add(texture_path(reference))
    if do_fetch:
        fetch(client, sorted(dependencies - set(worlds)))
    for relative in sorted(dependencies - set(worlds)):
        stage(relative)
    (work / "source-manifest.json").write_text(json.dumps(evidence, indent=2) + "\n")
    report = dict(scenes=[], blocked=[], source_count=len(evidence),
                  equivalent_texture_sources=resolver.equivalent_sources,
                  fallback_texture_sources=resolver.fallback_sources,
                  equivalent_texture_images=equivalent_images,
                  source_bytes=sum(v["bytes"] for v in evidence.values()), original_parity_verified=False)
    staged_resolver = TextureResolver(runtime)
    for name in names:
        source = runtime / files[name + ".wld0"]
        try:
            result = world_build.build(runtime, source, work / name,
                character_build.Hydrator(runtime, max_bytes=512*1024*1024, max_files=1024), godot,
                resolver=staged_resolver,
                native_navigation=decode_navigation((runtime / files[name + ".wld"]).read_bytes(),
                                                    files[name + ".wld"].as_posix()))
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            report["blocked"].append(dict(source=source.name, reason=str(exc)))
            continue
        if (result["texture_blockers"] or result.get("blocked") or result.get("unconverted_node_tail_bytes", 0)
                or not result.get("native_scene") or not result.get("collision_triangles")
                or not result.get("derived_navigation_polygons")
                or result.get("navigation", {}).get("state") not in {"BAKED", "IMPORTED_NATIVE"}):
            report["blocked"].append(dict(source=source.name, blockers=result.get("texture_blockers", []),
                geometry_blockers=result.get("blocked", []), unconverted_node_tail_bytes=result.get("unconverted_node_tail_bytes", 0),
                scene_error=result.get("native_scene_blocker"), navigation=result.get("navigation", {}),
                navigation_polygons=result.get("derived_navigation_polygons", 0)))
            continue
        scene = "world_" + name + ".tscn"
        matching = [r for r in world_catalog["maps"] if r.get("world_file", "").lower() == name + ".wld"]
        entry = dict(source=source.name, scene=scene, triangles=result["collision_triangles"],
                     textures=len(result["textures"]), polygons=result["derived_navigation_polygons"],
                     native_map_ids=[r["native_id"] for r in matching],
                     label=matching[0]["name"] if matching else name,
                     uv_repair_count=result.get("uv_repair_count", 0), navigation=result["navigation"])
        shutil.copyfile(work / name / "generated/world.tscn", output / scene)
        roster["maps"] = [r for r in roster["maps"] if r["source"].lower() != source.name.lower()]
        roster["maps"].append(entry)
        report["scenes"].append(entry)
        print("CAMPUS_WORLD", json.dumps(entry), flush=True)
        gc.collect()
    # Associate native map IDs with every packaged scene, including existing
    # previews. Shared geometry may back several different native map IDs.
    by_world = {Path(row["source"]).stem.lower(): row for row in roster["maps"]}
    for row in world_catalog["maps"]:
        available = by_world.get(Path(row.get("world_file", "")).stem.lower())
        row["preview_scene"] = available["scene"] if available else ""
    roster_path.write_text(json.dumps(roster, indent=2) + "\n")
    (output / "world_catalog.json").write_text(json.dumps(world_catalog, separators=(",", ":")) + "\n")
    (output / "campus_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print("CAMPUS_PREVIEW", json.dumps(report), flush=True)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", type=Path, default=Path("RanClient/RAN EP7"))
    p.add_argument("--out", type=Path, default=Path("RanGodot/generated"))
    p.add_argument("--work", type=Path, required=True)
    p.add_argument("--godot", default="godot")
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--exteriors", action="store_true")
    a = p.parse_args()
    result = build(a.client, a.out, a.work, a.godot, a.fetch, a.exteriors)
    if result["blocked"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
