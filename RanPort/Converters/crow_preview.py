"""Compile exact NPC/monster CHF samples through the existing character builder.

Samples are catalog IDs referenced by decoded original level schedules. This
exports their original geometry, materials and native animation clips only;
it does not implement spawning, NPC dialogue, monster AI or combat authority.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

from . import character_build, skin_piece
from .accessory_preview import DependencyStage, write_json
from .animation_cfg import decode_cfg
from .character_config import decode_chf
from .export_skin_piece import checked_x
from .material_slots import source_slots
from .texture_material import TextureResolver
from .corpus import safe_file


HERE = Path(__file__).resolve().parent
DEFAULT_IDS = (196616, 0)  # SG Grocery Merchant; Little Hooligan (0 is a valid ID).


class CrowStage(DependencyStage):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.texture_resolver = TextureResolver(self.source, identical_duplicates=True)

    def ref(self, family, name):
        if family == "texture":
            return self.texture_resolver.resolve(name).relative_to(self.source)
        return super().ref(family, name)


def placements(generated, native_ids, limit=64):
    """Original schedule anchors only; no regeneration or random-position AI."""
    world = json.loads((generated / "world_catalog.json").read_text())
    maps = []
    for row in world.get("maps", []):
        rel = row.get("level", {}).get("path", "")
        if not rel:
            continue
        path = generated / rel
        if not safe_file(generated, path) or path.stat().st_size > 64 * 1024 * 1024:
            raise ValueError("Unsafe generated level reference " + rel)
        level = json.loads(path.read_text())
        schedules = []
        for index, schedule in enumerate(level.get("spawn_schedules", [])):
            if schedule["native_id"] not in native_ids:
                continue
            fields = {key: schedule[key] for key in ("native_id", "position", "rotation", "scale",
                      "random_positions", "days_of_week", "actions")}
            fields.update(schedule_index=index, name=schedule.get("name", ""))
            schedules.append(fields)
        if schedules:
            maps.append(dict(native_id=row["native_id"], source_path=level["source"],
                             source_sha256=level["source_sha256"], available_schedules=len(schedules),
                             exported_schedules=min(limit, len(schedules)), schedules=schedules[:limit],
                             omitted_schedules=max(0, len(schedules) - limit)))
    return dict(schema_version=1, status="ORIGINAL_CROW_PLACEMENT_PREVIEW", maps=maps,
                native_ids=list(native_ids), limit_per_map=limit, native_simulation_implemented=False,
                original_runtime_parity_verified=False,
                coordinate_system="Original D3DX; Godot point [x,y,-z] at preview_unit_scale; yaw is -rotation[0]",
                limitations=["STATIC_SCHEDULE_ANCHORS_ONLY", "RANDOM_SPAWNS_ACTIONS_REGEN_DAYS_NOT_SIMULATED"])


def dependencies(stage, entries):
    paths = {stage.ref("skinobject", row["skin_object"]) for row in entries}
    stage.stage(paths)
    chars = {p: decode_chf(stage.read(p), p.as_posix()) for p in paths}
    pieces = set()
    for chf in chars.values():
        if chf["status"] != "CHF_COMPOSITION_DECODED":
            raise ValueError("Incomplete source CHF")
        for slot in chf["slots"]:
            if slot["reference"]:
                path = stage.ref("skinobject", slot["reference"])
                if path.suffix.casefold() != ".cps":
                    raise ValueError("Crow CHF references unsupported attachment")
                pieces.add(path)
    stage.stage(pieces)
    payloads = {p: skin_piece.decode(stage.read(p), p.as_posix()) for p in pieces}
    sources = []
    for chf in chars.values():
        sources.append(stage.ref("skeleton", chf["skeleton"]))
        for animation in chf["animations"]:
            sources.extend(stage.ref("animation", animation[k]) for k in ("cfg_candidate", "bin_candidate"))
    for piece in payloads.values():
        sources.extend(stage.ref(k, piece[k]["text"]) for k in ("skeleton", "skin"))
        sources.extend(stage.ref("texture", mat["texture"]["text"])
                       for mat in piece["materials"] if mat.get("texture", {}).get("text"))
    stage.stage(sources)
    textures = []
    for piece in payloads.values():
        skin = stage.dest / stage.ref("skin", piece["skin"]["text"])
        native = source_slots(checked_x(skin), piece["mesh"]["text"])
        for i, material in enumerate(native):
            if i < len(piece["materials"]) and piece["materials"][i].get("texture", {}).get("text"):
                continue
            if material["texture"]:
                textures.append(stage.ref("texture", material["texture"]))
    stage.stage(textures)
    return chars


def compile_samples(stage, entries, chars, work, output, godot):
    output.mkdir(parents=True)
    previews, reports = [], []
    for entry in entries:
        path = stage.ref("skinobject", entry["skin_object"])
        chf = chars[path]
        folder = work / path.stem
        result = character_build.build(stage.dest, stage.dest / path, folder,
                                       character_build.Hydrator(stage.dest), godot)
        reports.append(dict(native_id=entry["native_id"], build=result))
        if result["status"] != "CHARACTER_PREVIEW_ASSEMBLED":
            raise ValueError("Crow assembly failed: " + json.dumps(result))
        if not result["slots"] or any(row["status"] != "TEXTURED_CPS_PREVIEW" for row in result["slots"]):
            raise ValueError("Crow source materials incomplete: " + json.dumps(result["slots"]))
        if not result["animations"] or any(row["status"] != "NATIVE_ANIMATION_PREVIEW_EXPORTED"
                                            for row in result["animations"]):
            raise ValueError("Crow native clips incomplete: " + json.dumps(result["animations"]))
        name = f"crow_{entry['main_id']:04d}_{entry['sub_id']:04d}.tscn"
        shutil.copyfile(folder / "generated/character.tscn", output / name)
        animations = []
        for row in result["animations"]:
            cfg = decode_cfg(stage.read(stage.ref("animation", row["cfg_candidate"])))
            animations.append(dict(name=Path(row["reference"]).stem, source=row["reference"],
                                   core=cfg["core"], status=row["status"]))
        stays = [a for a in animations if a["core"]["main_type_id"] == 0 and a["core"]["sub_type_id"] == 0]
        if len(stays) != 1:
            raise ValueError("Expected one original stay animation per crow preview")
        previews.append(dict(native_id=entry["native_id"], name=entry["name"], kind=entry["kind"],
                             source=path.as_posix(), source_sha256=chf["sha256"], skeleton=chf["skeleton"],
                             scale=chf.get("scale", 1.0), chf_scale=chf.get("scale", 1.0), preview_unit_scale=0.1,
                             stay_clip=stays[0]["name"] + "/whole_body", stay_loop_flag=stays[0]["core"]["loop_flag"],
                             scene="res://generated/crows/" + name, animations=animations,
                             level_uses=entry.get("level_uses", []),
                             original_runtime_parity_verified=False, native_simulation_implemented=False))
        print("CROW_CHARACTER_COMPILED", entry["native_id"], entry["name"], len(animations), flush=True)
    return dict(schema_version=1, status="CROW_CHARACTER_PREVIEWS_COMPILED", entries=previews,
                original_runtime_parity_verified=False, native_simulation_implemented=False,
                limitations=["TWO_CATALOG_SAMPLES_ONLY", "NATIVE_AI_SPAWNING_COMBAT_DIALOGUE_NOT_PORTED",
                             "ORIGINAL_VISUAL_AND_ANIMATION_PARITY_UNVERIFIED"]), reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, default=Path("RanGodot/generated/crow_catalog.json"))
    parser.add_argument("--output", type=Path, default=Path("RanGodot/generated/crows"))
    parser.add_argument("--source", type=Path, default=Path("RanClient/RAN EP7"))
    parser.add_argument("--native-id", type=int, action="append")
    parser.add_argument("--godot", default="godot")
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    work = args.work.resolve()
    if work.exists() or args.output.exists() or work.is_relative_to(args.source.resolve()):
        raise ValueError("Expected new isolated work and output directories outside original sources")
    catalog = json.loads(args.catalog.read_text())
    by_id = {r["native_id"]: r for r in catalog["entries"]}
    ids = args.native_id if args.native_id is not None else DEFAULT_IDS
    if len(ids) > 16 or len(ids) != len(set(ids)) or any(i not in by_id for i in ids):
        raise ValueError("Expected at most 16 unique existing native crow IDs")
    entries = [by_id[i] for i in ids]
    if any(not row.get("level_uses") for row in entries):
        raise ValueError("Crow sample has no decoded original level schedule")
    repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    stage = CrowStage(repo, args.source, work / "sources", args.fetch)
    chars = dependencies(stage, entries)
    write_json(work / "sources.json", {p.as_posix(): r for p, r in stage.hashes.items()})
    previews, reports = compile_samples(stage, entries, chars, work, args.output.resolve(), args.godot)
    previews.update(source_count=len(stage.hashes), source_bytes=sum(r["bytes"] for r in stage.hashes.values()))
    previews["identical_texture_sources"] = {
        name: dict(row, paths=[Path(p).relative_to(stage.source).as_posix() for p in row["paths"]])
        for name, row in stage.texture_resolver.equivalent_sources.items()}
    write_json(args.output.parent / "crow_previews.json", previews)
    write_json(args.output.parent / "crow_placements.json", placements(args.catalog.parent, ids))
    write_json(work / "crow-build-report.json", dict(previews=previews, reports=reports))
    print("CROW_PREVIEW_PASS", len(previews["entries"]), previews["source_count"], previews["source_bytes"])


if __name__ == "__main__":
    main()
