"""Compile original CHF bodies, wearable CPS sets and a navigable WLD0 for offline testing."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

from RanPort.Converters import character_build, world_build
from RanPort.Converters.character_config import decode_chf
from RanPort.Converters.corpus import source_for, safe_file
from RanPort.Converters.pipeline import digest
from RanPort.Converters.formats import inspect_header
from RanPort.Converters.skin_piece import decode
from RanPort.Converters.texture_material import stage_texture


HERE = Path(__file__).resolve().parent
SOURCE = Path("RanClient/RAN EP7")
GENERATED = Path("RanGodot/generated")


def stage(work, fetch):
    paths = [Path(line) for line in (HERE / "preview_sources.txt").read_text().splitlines()]
    if any(not safe_file(SOURCE, SOURCE / p) or any(c in str(p) for c in ",*?[]") for p in paths):
        raise ValueError("Missing or unsafe preview source")
    if fetch:
        include = ",".join((SOURCE / p).as_posix() for p in paths)
        subprocess.run(["git", "lfs", "fetch", "--include=" + include,
                        "--exclude=", "origin", "HEAD"], check=True, timeout=900)
    objects = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"],
                                         text=True).strip()) / "lfs/objects"
    hashes = {}
    for rel in paths:
        source, expected, _ = source_for(SOURCE, rel, None, objects)
        if not source:
            raise ValueError(f"Missing LFS object for {rel}, run with --fetch")
        dest = work / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dest)
        if digest(dest) != expected:
            raise ValueError(f"Changed source {rel}")
        hashes[str(rel)] = expected
    return hashes


def wardrobe(runtime, folder, gender, slots, hydrator):
    cache = {}
    extras = []
    for style in ("vestschoollook", "badschoollook"):
        paths = sorted(path for path in (runtime / "data/skinobject").glob("*.cps")
                       if path.stem.lower().startswith(gender + "_" + style + "_"))
        by_slot = {}
        for path in paths:
            piece = decode(path.read_bytes())
            slot = piece["piece_type_native"]
            if slot in by_slot or slot not in slots or piece["skeleton"]["text"].lower() != f"b_{gender}.x":
                raise ValueError(f"Incompatible garment {path}")
            out = folder / path.stem
            out.mkdir()
            mesh, report = character_build.prepare_piece(runtime, path, out, hydrator, cache)
            if report["status"] != "TEXTURED_CPS_PREVIEW":
                raise ValueError(str(report["material_blockers"]))
            by_slot[slot] = (mesh, dict(slot=slot, source=path.name, style=style,
                                        influence_limit=report.get("limited_influences")))
        if set(by_slot) != {1, 2, 6}:
            raise ValueError("Incomplete clothing set")
        extras.extend(by_slot.values())
    return extras


def players(runtime, work, output, godot):
    builds = {}
    roster = []
    blocked = []
    for path in sorted((runtime / "data/skinobject").glob("o_[mw][1-9].chf")):
        chf = decode_chf(path.read_bytes(), str(path))
        gender = path.stem[2]
        slots = {s["slot"]: s["reference"] for s in chf["slots"] if s["reference"]}
        missing = [name for name in slots.values() if not (path.parent / name).is_file()]
        if missing:
            blocked.append(dict(source=path.name, unavailable=missing))
            continue
        refs = [r["reference"] for r in chf["animations"]
                if r["reference"].lower().startswith(f"a_{gender}_00_")]
        # Share only byte-identical rig and slot inputs with the same clip list.
        key = (chf["skeleton"], tuple(slots.items()), tuple(refs))
        if key not in builds:
            folder = work / path.stem
            hydrator = character_build.Hydrator(runtime)
            result = character_build.build(runtime, path, folder, hydrator, godot, requested=refs)
            if result["status"] != "CHARACTER_PREVIEW_ASSEMBLED" or len(slots) != 6:
                raise ValueError(result.get("reason", "Incomplete body " + path.name))
            if not all(s["status"] == "TEXTURED_CPS_PREVIEW" for s in result["slots"]):
                raise ValueError(str(result["slots"]))
            exported = [a for a in result["animations"] if a["status"] == "NATIVE_ANIMATION_PREVIEW_EXPORTED"]
            if not refs or len(exported) != len(refs):
                raise ValueError("Missing native preview clips " + path.name)
            wear = wardrobe(runtime, folder, gender, slots, hydrator)
            pieces = [(Path(s["output"]), dict(slot=s["slot"], source=s["reference"], style="base"))
                      for s in result["slots"]] + wear
            meta = [info for mesh, info in pieces]
            (folder / "wardrobe.json").write_text(json.dumps(meta))
            log = character_build.invoke(godot, folder, HERE / "assemble_character_preview.gd",
                ["res://generated/character_rig.tscn", "res://generated/dressed.tscn",
                 *(p for p, info in pieces)], "NATIVE_CHARACTER_ASSEMBLY_PASS")
            print(path.stem, log.strip().splitlines()[-1], flush=True)
            scene = "character.tscn" if not builds else path.stem + ".tscn"
            shutil.copyfile(folder / "generated/dressed.tscn", output / scene)
            builds[key] = dict(scene=scene, pieces=meta, clips=refs)
        roster.append(dict(source=path.name, skeleton=chf["skeleton"], scale=chf["scale"], height=chf["height"],
                           clip_count=len(chf["animations"]), **builds[key]))
    if not roster:
        raise ValueError("Empty roster")
    return dict(roster=roster, blocked=blocked, scene_count=len(builds))


def interface(runtime, output, registry):
    """Resolve original atlas records, including the actual GUI DDS behind a PNG alias."""
    records = json.loads(registry.read_text())["controls"]
    textures = {}
    dest = output / "ui"
    dest.mkdir()
    for source in sorted((runtime / "textures").rglob("*")):
        if not source.is_file() or (source.relative_to(runtime / "textures").parts[0] != "gui"
                                    and source.stem.lower() != "outgui_character_lga"):
            continue
        key = source.stem.lower()
        if key in textures:
            raise ValueError("Ambiguous atlas " + key)
        png = dest / (key + ".png")
        result = stage_texture(source, png)
        textures[key] = result["dimensions"]
    missing = {}
    valid = 0
    outside = []
    for record in records:
        if "texture" not in record:
            continue
        tex = record["texture"]
        name = tex["name"].lower()
        key = Path(name).stem
        if key not in textures:
            missing[name] = missing.get(name, 0) + 1
            continue
        a = record.get("atlas", {})
        if (not a or min(a["x"], a["y"]) < 0 or min(a["w"], a["h"]) <= 0
                or a["x"] + a["w"] > tex["width"] or a["y"] + a["h"] > tex["height"]):
            outside.append(record["id"])
        else:
            valid += 1
    return dict(sheets=len(textures), resolved=valid, missing=missing, invalid=outside)


MAPS = ("Lead01_waitingroom", "MarketPlace", "wedding_zone", "event_trick", "base_zone", "clubwar_inzone")


def worlds(runtime, work, output, godot):
    maps = []
    for name in MAPS:
        source = runtime / "data/map" / (name + ".wld0")
        out = work / ("map_" + name)
        result = world_build.build(runtime, source, out, character_build.Hydrator(runtime), godot)
        if not result["textures"] or result["texture_blockers"] or not result.get("derived_navigation_polygons"):
            raise ValueError(result.get("native_scene_blocker", f"Incomplete map {name}: {result['texture_blockers']}"))
        scene = name + ".tscn" if maps else "world.tscn"
        shutil.copyfile(out / "generated/world.tscn", output / scene)
        maps.append(dict(source=source.name, scene=scene, triangles=result["collision_triangles"],
                         textures=len(result["textures"]), polygons=result["derived_navigation_polygons"]))
    return maps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--godot", default="godot")
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    work = args.work.resolve()
    if work.is_relative_to(SOURCE.parent.resolve()) or work.is_relative_to(GENERATED.parent.resolve()):
        parser.error("Use a new temporary directory outside the client and Godot project")
    work.mkdir(parents=True)
    runtime = work / "sources"
    hashes = stage(runtime, args.fetch)
    (work / "sources.json").write_text(json.dumps(hashes, indent=2))
    output = work / "package"
    output.mkdir()
    report = players(runtime, work, output, args.godot)
    (output / "sfx").mkdir()
    for sound in sorted((runtime / "sounds/sfx").glob("*.wav")):
        inspect_header(sound)
        shutil.copyfile(sound, output / "sfx" / sound.name)
    report["maps"] = worlds(runtime, work, output, args.godot)
    print("WORLD_SCENES", report["maps"])
    report["interface"] = interface(runtime, output, GENERATED / "ui_registry.json")
    print("UI_ATLASES", report["interface"])
    (output / "roster.json").write_text(json.dumps(report, indent=2))
    shutil.copytree(output, GENERATED, dirs_exist_ok=True)
    print("PLAYER_PREVIEW_STAGED", len(report["roster"]), report["scene_count"], report["blocked"])


if __name__ == "__main__":
    main()
