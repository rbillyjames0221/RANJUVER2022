"""Build source ABL -> ABF -> APS accessories and their original CPS body masks.

Fetches only an explicit dependency closure into the Git LFS cache, verifies each
object, and copies it to isolated work. The original asset tree stays unchanged.
Scenes contain original skinned geometry, embedded textures and native BIN clips;
opaque APS effects remain reported and are not declared visually equivalent.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

from . import attachment, character_build, skin_piece
from .animation_cfg import decode_cfg
from .corpus import safe_file, source_for
from .export_skin_piece import checked_x
from .material_slots import source_slots
from .native_skin_offsets import offsets
from .texture_material import resolve_texture
from .x_skeleton import decode_rig, _converted_matrix


HERE = Path(__file__).resolve().parent
DEFAULT_LINKS = (
    "GS8y_red_m.abl", "GS8y_red_w.abl",
    "m_item_sweet_choco_wing.abl", "w_item_sweet_choco_wing.abl",
    "SGL0001_m.abl", "SGL0001_w.abl",
)
BACK_BONES = (
    "slot_rhand", "whal_slot", "stick_rslot", "r_gun_slot", "l_gun_slot",
    "gun_slot", "r_spear_slot", "l_spear_slot", "side_slot", "kunai_slot",
    "user_slot", "whip_slot", "box_slot", "hammer_slot", "shield_slot",
    "umbrella_slot", "tc_stick_slot",
)


def _multiply(a, b):
    return [sum(a[r * 4 + k] * b[k * 4 + c] for k in range(4)) for r in range(4) for c in range(4)]


def bind_reference(link, rig):
    """Conservative compatibility for authored 0102 model-space cape links.

    The supplied C++ 0102 loader discards this trailer, unlike the layout used
    to author the zero-affine cloaks. Apply only the stored inverse bind matrix,
    after verifying it against the named source host rig. This remains a
    compatibility path, not proof of parity with the supplied C++ runtime.
    """
    if link.get("legacy_matrix_marker") != 1:
        return None
    if link["version"] != 0x102:
        raise ValueError("Unknown legacy bind-reference layout")
    world = []
    host = None
    for frame in rig["frames"]:
        local = frame["rest"]["original_d3dx_row_major"]
        matrix = _multiply(local, world[frame["parent"]]) if frame["parent"] >= 0 else local
        world.append(matrix)
        if frame["name"] == link["bone"]:
            host = matrix
    if host is None:
        raise ValueError("Legacy reference bone absent from host")
    matrix = link["legacy_matrix"]
    converted = _converted_matrix(matrix, 1.0)
    product = _multiply(matrix, host)
    rotation_error = max(abs(product[i] - float(i in (0, 5, 10, 15))) for i in range(16) if i not in (12, 13, 14))
    translation_error = max(abs(product[i]) for i in (12, 13, 14))
    # The shipped female rig differs by 0.2104 native units from the authored
    # cape reference (2.104 cm at the preview's 0.1 unit scale). Keep that source
    # matrix unchanged and expose the discrepancy; never synthesize an offset.
    if rotation_error > 0.0001 or translation_error > 0.25:
        raise ValueError("Legacy matrix does not match inverse host bind")
    return dict(matrix=converted, rotation_error=rotation_error, translation_error=translation_error,
                maximum_rotation_error=0.0001, maximum_translation_error_native=0.25,
                status="LEGACY_BIND_REFERENCE_COMPATIBILITY_UNVERIFIED")


def mask_piece_slot(mask):
    # DxSkinPieceSaveLoad switches from PIECE_0113 to PIECE_0116 at 0114.
    version = 0x201 if mask["version"] >= 0x201 else 0x200 if mask["version"] >= 0x114 else 0x102
    return attachment._slot(mask["piece_type_native"], version)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n")


def validate_link(link, abf):
    """Do not render layouts whose affine, slot or rig meaning is unproved."""
    if link["status"] != "ABL_METADATA_DECODED" or abf["status"] != "ABF_METADATA_DECODED":
        raise ValueError("Attachment link or rig is not completely decoded")
    if not 0 <= link["piece"] < 26 or not link["bone"] or abf["scale"] <= 0:
        raise ValueError("Invalid attachment slot, bone or scale")
    if link["piece"] in (4, 5) and not 0 <= link["back_slot"] < len(BACK_BONES):
        raise ValueError("Unknown weapon peace-zone bone")
    if any(value <= 0 for key in ("bone_transform", "peace_transform")
           for value in link[key]["scale"]):
        raise ValueError("Singular attachment affine")
    # DxAttBoneData can also contain independently resized joints. The common
    # root scale is supported; explicit per-bone scales need a separate port.
    if abf.get("bone_scales"):
        raise ValueError("Per-bone ABF scale is not implemented")


class DependencyStage:
    def __init__(self, repo, source, dest, fetch=False, max_files=256, max_bytes=128 * 1024 * 1024):
        self.repo, self.source, self.dest = (Path(p).resolve() for p in (repo, source, dest))
        self.fetch, self.max_files, self.max_bytes = fetch, max_files, max_bytes
        self.hashes = {}
        self.refs = {}
        common = Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"],
                                               cwd=self.repo, text=True).strip())
        self.objects = (self.repo / common).resolve() / "lfs/objects"

    def ref(self, family, name):
        key = (family, name.casefold())
        if key in self.refs:
            return self.refs[key]
        if family == "texture":
            path = resolve_texture(self.source, name)
        elif family in ("skin", "skeleton"):
            path = skin_piece.resolve(self.source / "data", name, family)
        else:
            path = character_build.exact_ref(self.source / "data" / family, name)
        self.refs[key] = path.relative_to(self.source)
        return self.refs[key]

    def stage(self, paths):
        paths = sorted(set(paths) - self.hashes.keys())
        if len(self.hashes) + len(paths) > self.max_files:
            raise ValueError("Accessory source file budget exceeded")
        for rel in paths:
            if (rel.is_absolute() or any(p in ("", ".", "..") for p in rel.parts)
                    or any(c in rel.as_posix() for c in ",*?[]")
                    or not safe_file(self.source, self.source / rel)):
                raise ValueError("Missing or unsafe accessory dependency " + str(rel))
        missing = [p for p in paths if not source_for(self.source, p, None, self.objects)[0]]
        if missing and self.fetch:
            include = ",".join((self.source / p).relative_to(self.repo).as_posix() for p in missing)
            subprocess.run(["git", "lfs", "fetch", "--include=" + include,
                            "--exclude=", "origin", "HEAD"], cwd=self.repo, check=True, timeout=900)
        used = sum(row["bytes"] for row in self.hashes.values())
        for rel in paths:
            original, sha, lfs = source_for(self.source, rel, None, self.objects)
            if original is None:
                raise ValueError("Missing LFS accessory dependency, use --fetch: " + str(rel))
            used += original.stat().st_size
            if used > self.max_bytes:
                raise ValueError("Accessory source byte budget exceeded")
            dest = self.dest / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, dest)
            if hashlib.sha256(dest.read_bytes()).hexdigest() != sha:
                raise ValueError("Changed source " + str(rel))
            self.hashes[rel] = dict(sha256=sha, bytes=dest.stat().st_size, lfs_verified=lfs)

    def read(self, rel):
        return (self.dest / rel).read_bytes()


def dependencies(stage, names):
    links = [stage.ref("skinobject", name) for name in names]
    stage.stage(links)
    decoded = {p: attachment.decode_abl(stage.read(p), p.as_posix()) for p in links}
    objects = []
    for link in decoded.values():
        if link["status"] != "ABL_METADATA_DECODED":
            raise ValueError(link["status"])
        objects.append(stage.ref("skinobject", link["attachment"]))
        if link["mask"]:
            objects.append(stage.ref("skinobject", link["mask"]))
    stage.stage(objects)
    rigs = {p: attachment.decode_abf(stage.read(p), p.as_posix())
            for p in objects if p.suffix.casefold() == ".abf"}
    pieces = {stage.ref("skinobject", slot["reference"]) for rig in rigs.values()
              for slot in rig["slots"] if slot["reference"]}
    pieces.update(p for p in objects if p.suffix.casefold() == ".cps")
    stage.stage(pieces)
    payloads = {p: skin_piece.decode(stage.read(p), p.as_posix()) for p in pieces}
    sources = []
    for link in decoded.values():
        validate_link(link, rigs[stage.ref("skinobject", link["attachment"])])
        sources.append(stage.ref("skeleton", link["skeleton"]))
    for rig in rigs.values():
        sources.append(stage.ref("skeleton", rig["skeleton"]))
        for animation in rig["animations"]:
            sources.extend(stage.ref("animation", animation[k]) for k in ("cfg_candidate", "bin_candidate"))
    for piece in payloads.values():
        sources.extend(stage.ref(k, piece[k]["text"]) for k in ("skeleton", "skin"))
        sources.extend(stage.ref("texture", material["texture"]["text"])
                       for material in piece["materials"] if material.get("texture", {}).get("text"))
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
    return decoded, rigs


def compile_accessories(stage, work, output, links, rigs, godot):
    work, output = Path(work).resolve(), Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    compiled, masks, entries, reports = {}, {}, [], []
    for path, link in links.items():
        abf_path = stage.ref("skinobject", link["attachment"])
        abf = rigs[abf_path]
        if abf_path not in compiled:
            folder = work / abf_path.stem
            hydrator = character_build.Hydrator(stage.dest)
            result = character_build.build(stage.dest, stage.dest / abf_path, folder, hydrator, godot,
                composition_decoder=attachment.decode_abf, piece_extensions=(".aps", ".cps"))
            if result["status"] != "CHARACTER_PREVIEW_ASSEMBLED":
                raise ValueError("Accessory assembly failed: " + json.dumps(result))
            if not result["slots"] or any(s["status"] != "TEXTURED_CPS_PREVIEW" for s in result["slots"]):
                raise ValueError("Accessory materials incomplete: " + json.dumps(result["slots"]))
            if any(a["status"] != "NATIVE_ANIMATION_PREVIEW_EXPORTED" for a in result["animations"]):
                raise ValueError("Accessory animations incomplete: " + json.dumps(result["animations"]))
            scene = abf_path.stem + ".tscn"
            shutil.copyfile(folder / "generated/character.tscn", output / scene)
            animations = []
            for row in result["animations"]:
                cfg = decode_cfg(stage.read(stage.ref("animation", row["cfg_candidate"])))
                animations.append(dict(name=Path(row["reference"]).stem + "/whole_body",
                    main_type=cfg["core"]["main_type_id"], sub_type=cfg["core"]["sub_type_id"],
                    loop=cfg["core"]["loop_flag"]))
            limitations = []
            aps_records = []
            for slot in abf["slots"]:
                if not slot["reference"]:
                    continue
                aps_path = stage.ref("skinobject", slot["reference"])
                aps = attachment.decode_aps(stage.read(aps_path), aps_path.as_posix())
                aps_records.append(aps)
                if aps["effects"] or aps["traces"] or aps["status"] != "APS_METADATA_DECODED":
                    limitations.append(dict(source=aps_path.as_posix(), status=aps["status"],
                                            effects=len(aps["effects"]), traces=len(aps["traces"])))
            compiled[abf_path] = dict(scene="res://generated/accessories/" + scene,
                                      animations=animations, limitations=limitations)
            reports.append(dict(source=abf_path.as_posix(), build=result, aps=aps_records))
            print("ACCESSORY_SCENE_COMPILED", abf_path.name, flush=True)
        item = dict(compiled[abf_path])
        item.update(id=path.stem, label=path.stem.replace("_", " "), source=path.as_posix(),
                    source_sha256=link["sha256"], host_skeleton=link["skeleton"],
                    slot=link["piece"], bone=link["bone"], scale=abf["scale"],
                    bone_transform=link["bone_transform"], peace_transform=link["peace_transform"],
                    back_bone=BACK_BONES[link["back_slot"]] if link["piece"] in (4, 5) else "",
                    mask_scene="", mask_slot=-1, original_parity_verified=False)
        host_path = stage.ref("skeleton", link["skeleton"])
        host_rig = decode_rig(checked_x(stage.dest / host_path), source=host_path.as_posix())
        reference = bind_reference(link, host_rig)
        if reference:
            item["bind_reference"] = reference
            item["limitations"] = [*item["limitations"], dict(source=path.as_posix(),
                status=reference["status"], reason="Supplied C++ 0102 loader discards the stored inverse-host reference matrix")]
        if link["mask"]:
            mask_path = stage.ref("skinobject", link["mask"])
            mask = skin_piece.decode(stage.read(mask_path))
            if not 0 <= mask_piece_slot(mask) < 26:
                raise ValueError("Mask has no supported native piece slot")
            if mask["skeleton"]["text"].casefold() != link["skeleton"].casefold():
                raise ValueError("Mask and host skeleton differ")
            if mask_path not in masks:
                folder = work / mask_path.stem
                folder.mkdir()
                (folder / "generated").mkdir()
                (folder / "project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
                glb, result = character_build.prepare_piece(stage.dest, stage.dest / mask_path,
                    folder, character_build.Hydrator(stage.dest), {})
                if result["status"] != "TEXTURED_CPS_PREVIEW":
                    raise ValueError("Mask materials incomplete: " + str(result["material_blockers"]))
                native_offsets = offsets(checked_x(stage.dest / stage.ref("skin", mask["skin"]["text"])), mask["mesh"]["text"])
                write_json(folder / "native-offsets.json", native_offsets)
                log = character_build.invoke(godot, folder, HERE / "pack_accessory_mask.gd",
                    [glb, "res://generated/mask.tscn", folder / "native-offsets.json"], "ACCESSORY_MASK_PACKED")
                (folder / "mask.log").write_text(log)
                name = mask_path.stem + ".tscn"
                shutil.copyfile(folder / "generated/mask.tscn", output / name)
                masks[mask_path] = "res://generated/accessories/" + name
                reports.append(dict(source=mask_path.as_posix(), build=result))
            item.update(mask_scene=masks[mask_path], mask_slot=mask_piece_slot(mask))
        entries.append(item)
    return dict(status="ACCESSORY_GEOMETRY_PREVIEW_COMPILED", entries=entries,
                independent_rigs=len(compiled), masks=len(masks), original_parity_verified=False), reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("RanGodot/generated/accessories"))
    parser.add_argument("--source", type=Path, default=Path("RanClient/RAN EP7"))
    parser.add_argument("--godot", default="godot")
    parser.add_argument("--link", action="append")
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.work.exists():
        raise ValueError("Expected a new isolated work directory")
    if args.output.exists():
        raise ValueError("Accessory output already exists")
    repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    stage = DependencyStage(repo, args.source, args.work / "sources", args.fetch)
    links, rigs = dependencies(stage, args.link or DEFAULT_LINKS)
    write_json(args.work / "sources.json", {p.as_posix(): row for p, row in stage.hashes.items()})
    catalog, reports = compile_accessories(stage, args.work, args.output, links, rigs, args.godot)
    catalog["source_count"] = len(stage.hashes)
    catalog["source_bytes"] = sum(row["bytes"] for row in stage.hashes.values())
    write_json(args.output.parent / "accessories.json", catalog)
    write_json(args.work / "accessory-build-report.json", dict(catalog=catalog, reports=reports))
    print("ACCESSORY_PREVIEW_PASS", json.dumps({k: catalog[k] for k in ("independent_rigs", "masks", "source_count", "source_bytes")}))


if __name__ == "__main__":
    main()
