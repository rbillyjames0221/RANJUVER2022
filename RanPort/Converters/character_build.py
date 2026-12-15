"""CHF-driven character build: exact equipment selection, texture embedding,
native animation scene compilation, and per-reference failure accounting.

Hydration is opt-in and checks immutable Git LFS SHA256/length before parsing.
A character preview is never a release claim; unsupported attachments, effects,
material slots, native interpolation and original visual parity stay explicit.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

from RanPort.Converters.character_config import decode_chf
from RanPort.Converters.skin_piece import decode,resolve,PieceError
from RanPort.Converters.export_skin_piece import convert_piece,checked_x
from RanPort.Converters.texture_material import read_glb,glb_bytes,stage_texture,resolve_texture,TextureError,embed_override
from RanPort.Converters.asset_batch import write_json
from RanPort.Converters.animation_bin import decode_bin
from RanPort.Converters.animation_cfg import decode_cfg, timeline
from RanPort.Converters.x_skeleton import decode_rig

LFS=b"version https://git-lfs.github.com/spec/v1"


class Hydrator:
    def __init__(self,root,enabled=False,max_bytes=128*1024*1024,max_files=256):
        self.root=Path(root).resolve();self.enabled=enabled;self.max_bytes=max_bytes;self.max_files=max_files
        self.bytes=0;self.files={}
        self.repo=Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()).resolve() if enabled else None
    def __call__(self,p):
        p=Path(p).resolve()
        if not p.is_relative_to(self.root):raise PieceError("Unsafe dependency")
        if p in self.files:return p
        if len(self.files)>=self.max_files:raise PieceError("Hydration file budget")
        expected=None
        if self.enabled:
            rel=p.relative_to(self.repo).as_posix()
            pointer=subprocess.check_output(["git","show","HEAD:"+rel])
            if pointer.startswith(LFS):
                oid=re.search(rb"^oid sha256:([0-9a-f]{64})$",pointer,re.M)
                size=re.search(rb"^size ([0-9]+)$",pointer,re.M)
                if not oid or not size:raise PieceError("Malformed LFS pointer")
                expected=(oid[1].decode(),int(size[1]))
                if self.bytes+expected[1]>self.max_bytes or any(x in rel for x in ",*?[]"):
                    raise PieceError("Hydration byte budget or invalid path")
                with p.open("rb") as f:is_pointer=f.read(42).startswith(LFS)
                if is_pointer:
                    subprocess.run(["git","lfs","pull","--include="+rel,"--exclude="],cwd=self.repo,check=True,timeout=180)
            else:expected=(hashlib.sha256(pointer).hexdigest(),len(pointer))
        size=p.stat().st_size
        if self.bytes+size>self.max_bytes:raise PieceError("Source byte budget")
        raw=p.read_bytes()
        if raw.startswith(LFS):raise PieceError("LFS pointer not hydrated")
        sha=hashlib.sha256(raw).hexdigest()
        if expected and (sha,size)!=expected:raise PieceError("Source SHA256/size mismatch")
        self.bytes+=size;self.files[p]={"sha256":sha,"bytes":size,"git_verified":bool(expected)}
        return p


def exact_ref(root,name):
    text=name.replace("\\","/")
    parts=text.split("/")
    if not text or any(p in ("",".","..") for p in parts) or ":" in text:
        raise PieceError("Unsafe reference")
    root=Path(root)
    matches=[p for p in root.rglob("*") if p.is_file() and not p.is_symlink() and (p.relative_to(root).as_posix().casefold()==text.casefold() or (len(parts)==1 and p.name.casefold()==text.casefold()))]
    if len(matches)!=1:raise PieceError("Missing or ambiguous reference "+name)
    return matches[0]


def select_mesh(model,container,source_x=None):
    hits=[]
    for i,n in enumerate(model.get("nodes",[])):
        if "mesh" not in n or "skin" not in n:continue
        m=model["meshes"][n["mesh"]]
        if n.get("name")==container or m.get("name")==container:hits.append(i)
    if not hits and source_x and container.endswith("[Mesh]"):
        # Only accept Assimp's flattened node when the native X hierarchy
        # proves the corresponding anonymous child. Never guess from a suffix.
        from RanPort.Converters.material_slots import source_slots
        source_slots(source_x,container)
        parent=container[:-6]
        hits=[i for i,n in enumerate(model["nodes"]) if "mesh" in n and "skin" in n
              and n.get("name")==parent and not model["meshes"][n["mesh"]].get("name")]
    if len(hits)!=1:raise PieceError("Exact CPS mesh container not uniquely found: "+container)
    selected=hits[0]
    for i,n in enumerate(model["nodes"]):
        if i!=selected:
            n.pop("mesh",None);n.pop("skin",None)
    return model["nodes"][selected]["mesh"]


def image_record(model,binary,image_index,png,rec):
    while len(binary)%4:binary.append(0)
    views=model.setdefault("bufferViews",[])
    view=len(views);views.append({"buffer":0,"byteOffset":len(binary),"byteLength":len(png)})
    binary.extend(png)
    model["images"][image_index]={"bufferView":view,"mimeType":"image/png","name":Path(rec["source"]).name}


def texture_stage(runtime,ref,out,hydrate,cache):
    p=hydrate(resolve_texture(runtime,ref))
    if p not in cache:
        name=hashlib.sha256(p.relative_to(Path(runtime).resolve()).as_posix().encode()).hexdigest()[:16]+".png"
        record=stage_texture(p,out/name)
        if record["native_alpha_mode"]=="UNKNOWN":
            record["native_alpha_mode"]="OPAQUE" if record["alpha_range"][0]==255 else "BLEND"
            record["preview_alpha_approximation"]=True
        cache[p]=record
    return cache[p]


def remove_external_images(model):
    """Preserve embedded images and remove dangling external lookups in the preview."""
    if not any("uri" in image for image in model.get("images", [])):
        return []
    images = []
    textures = []
    image_map = {}
    texture_map = {}
    removed = []
    for i, image in enumerate(model.get("images", [])):
        if "uri" in image:
            removed.append(image["uri"])
            continue
        image_map[i] = len(images)
        images.append(image)
    for i, texture in enumerate(model.get("textures", [])):
        if texture.get("source") in image_map:
            texture_map[i] = len(textures)
            textures.append(dict(texture, source=image_map[texture["source"]]))

    def rewrite(node):
        if isinstance(node, list):
            for item in node:
                rewrite(item)
        elif isinstance(node, dict):
            for key, item in list(node.items()):
                if key.endswith("Texture") and isinstance(item, dict) and "index" in item:
                    if item["index"] in texture_map:
                        item["index"] = texture_map[item["index"]]
                    else:
                        del node[key]
                else:
                    rewrite(item)

    rewrite(model.get("materials", []))
    for key, entries in (("textures", textures), ("images", images)):
        if entries:
            model[key] = entries
        else:
            model.pop(key, None)
    return removed


def prepare_piece(runtime,source,out,hydrate,cache):
    data_root=Path(runtime)/"data"
    source=hydrate(source);piece=decode(source.read_bytes(),source.as_posix())
    skin=hydrate(resolve(data_root,piece["skin"]["text"],"skin"))
    hydrate(resolve(data_root,piece["skeleton"]["text"],"skeleton"))
    raw_glb=out/"raw.glb"
    report=convert_piece(source,data_root,raw_glb)
    model,binary=read_glb(raw_glb.read_bytes())
    meshidx=select_mesh(model,piece["mesh"]["text"],checked_x(skin))
    primitives=model["meshes"][meshidx]["primitives"]
    report["selected_mesh_container"]=piece["mesh"]["text"]
    report["selected_primitives"]=len(primitives)
    report["texture_results"]=[]
    report["material_blockers"]=[]
    mats=piece["materials"]
    active={i:m for i,m in enumerate(mats) if m.get("texture",{}).get("text")}
    overridden=set()
    if active:
        try:
            if len(mats)==1 and len(primitives)==1:
                mapping={0:0}
            else:
                from RanPort.Converters.material_slots import source_slots,primitive_slots
                native=source_slots(checked_x(skin),piece["mesh"]["text"])
                if len(native)!=len(mats):raise PieceError("CPS/native material count mismatch")
                mapping=primitive_slots(model,meshidx,native)
            report["primitive_to_native_material_slot"]=mapping
            for idx,slot in mapping.items():
                if slot not in active:continue
                mat=active[slot]
                try:
                    rec=texture_stage(runtime,mat["texture"]["text"],out/"textures",hydrate,cache)
                    embed_override(model,binary,meshidx,idx,Path(rec["png"]).read_bytes(),dict(rec,zbias_native=mat.get("zbias_native")))
                    report["texture_results"].append(rec)
                    report.setdefault("override_slots",[]).append(slot)
                    overridden.add(idx)
                except Exception as exc:report["material_blockers"].append({"slot":slot,"reason":str(exc)})
            for slot in set(active)-set(mapping.values()):
                report["material_blockers"].append({"slot":slot,"reason":"Active override has no proved primitive"})
        except Exception as exc:report["material_blockers"].append({"slots":list(active),"reason":str(exc)})
    # Load only original material references that remain active after overrides.
    image_records={}
    for idx,primitive in enumerate(primitives):
        if idx in overridden:continue
        if "material" not in primitive:continue
        material=model["materials"][primitive["material"]]
        tex=material.get("pbrMetallicRoughness",{}).get("baseColorTexture")
        if not tex:continue
        image_idx=model["textures"][tex["index"]]["source"]
        image=model["images"][image_idx]
        if "uri" in image:
            try:
                rec=texture_stage(runtime,image["uri"],out/"textures",hydrate,cache)
                image_record(model,binary,image_idx,Path(rec["png"]).read_bytes(),rec)
                image_records[image_idx]=rec
                report["texture_results"].append(rec)
            except Exception as exc:
                report["material_blockers"].append({"texture":image.get("uri"),"reason":str(exc)})
        if image_idx in image_records:
            mode=image_records[image_idx]["native_alpha_mode"];material["alphaMode"]=mode
            if mode=="MASK":material["alphaCutoff"]=0.5
    if any(m.get("status")!="MATERIAL_METADATA_DECODED" for m in mats):
        report["material_blockers"].append({"reason":"Unsupported CPS material metadata"})
    report["removed_external_images"]=remove_external_images(model)
    result=out/"piece.glb"
    result.write_bytes(glb_bytes(model,binary))
    from RanPort.Converters.skin_audit import inspect
    inspect(result.read_bytes())
    report.update(status="TEXTURED_CPS_PREVIEW" if not report["material_blockers"] else "PARTIAL_TEXTURED_CPS_PREVIEW",output=result.as_posix(),sha256=hashlib.sha256(result.read_bytes()).hexdigest())
    write_json(out/"piece-report.json",report)
    return result,report


def invoke(godot,project,script,args,marker):
    local=Path(project)/Path(script).name
    if Path(script).resolve()!=local.resolve():shutil.copyfile(script,local)
    result=subprocess.run([godot,"--headless","--path",str(project),"--script","res://"+local.name,"--",*map(str,args)],capture_output=True,text=True,timeout=180)
    log=result.stdout+"\n"+result.stderr
    if result.returncode or marker not in log or re.search(r"SCRIPT ERROR|Parse Error|Invalid call|Failed to load script",log):
        raise PieceError("Godot conversion failed: "+log[-3000:])
    return log


def playback_groups(groups, frames):
    """Build a full pose from disjoint BIN partitions without changing the source IR."""
    names = {frame["name"] for frame in frames}
    omitted = []
    parts = {}
    for group in groups:
        name = group["name"]
        if name in parts:
            raise PieceError("Duplicate BIN group " + name)
        tracks = {}
        for track in group["tracks"]:
            bone = track["bone_name"]
            if bone not in names:
                # Terminal Max biped markers may be absent in the shipped rig.
                # No weighted joint is excused (the skin binder checks every one).
                if (re.fullmatch(r"Bip01_(?:Head|[LR]_Finger[0-9]+|[LR]_Toe[0-9]+)Nub", bone)
                        and bone[:-3] in names):
                    omitted.append(bone)
                    continue
                raise PieceError("Unmapped animation bone " + bone)
            if bone in tracks:
                raise PieceError("Duplicate BIN track " + bone)
            tracks[bone] = track
        parts[name] = tracks
    upper = parts.get("upper_body", {})
    whole = parts.get("whole_body", {})
    if upper and whole:
        if upper.keys() & whole.keys():
            raise PieceError("Overlapping upper and whole body tracks")
        whole.update(upper)
    return [{"name": name, "tracks": list(tracks.values())}
            for name, tracks in parts.items()], omitted


def clip_selection(animations, requested):
    """Resolve a preview subset against native CHF references, retaining CHF order."""
    wanted = {name.casefold() for name in requested}
    if len(wanted) != len(requested):
        raise PieceError("Duplicate clip requested")
    names = [entry["reference"].casefold() for entry in animations]
    for name in wanted:
        if not name or names.count(name) != 1:
            raise PieceError("Missing or ambiguous CHF animation: " + name)
    return {i for i, name in enumerate(names) if not wanted or name in wanted}


def build(runtime,source,out,hydrate,godot=None,max_clips=0,requested=(),
          *, composition_decoder=decode_chf, piece_extensions=(".cps",)):
    runtime,out=Path(runtime).resolve(),Path(out).resolve()
    if out.is_relative_to(runtime) or out.exists():raise PieceError("Expected new isolated output")
    out.mkdir(parents=True)
    source=hydrate(source);chf=composition_decoder(source.read_bytes(),source.as_posix())
    write_json(out/"character.json",chf)
    report={"source":source.as_posix(),"source_sha256":chf["sha256"],"slots":[],"animations":[],"parity_verified":False}
    rig_path=hydrate(resolve(runtime/"data",chf["skeleton"],"skeleton"))
    rig=decode_rig(checked_x(rig_path),source=rig_path.as_posix());write_json(out/"rig.json",rig)
    cache={};pieces=[];clips=[]
    scripts=Path(__file__).resolve().parent
    (out/"generated").mkdir()
    (out/"project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    for s in chf["slots"]:
        if not s["reference"]:continue
        row=dict(s,status="BLOCKED")
        report["slots"].append(row)
        try:
            if Path(s["reference"]).suffix.casefold() not in piece_extensions:
                raise PieceError("Composition references an unsupported piece family")
            p=exact_ref(runtime/"data"/"skinobject",s["reference"])
            folder=out/("slot_%03d"%s["slot"]);folder.mkdir()
            mesh,info=prepare_piece(runtime,p,folder,hydrate,cache)
            pieces.append(mesh)
            row.update(status=info["status"],output=mesh.as_posix(),material_blockers=info["material_blockers"])
        except Exception as exc:row["reason"]=str(exc)
    selected = clip_selection(chf["animations"], requested)
    for i,ref in enumerate(chf["animations"]):
        row=dict(ref,status="DEFERRED" if i not in selected or (max_clips and i>=max_clips) else "BLOCKED")
        report["animations"].append(row)
        if row["status"]=="DEFERRED":continue
        try:
            cfg=hydrate(exact_ref(runtime/"data"/"animation",ref["cfg_candidate"]))
            meta=decode_cfg(cfg.read_bytes(),cfg.as_posix())
            refs=meta["core"]["references"]
            if Path(refs["skeleton_x"].replace("\\","/")).name.casefold()!=rig_path.name.casefold():
                raise PieceError("CFG references a different skeleton")
            clip=hydrate(exact_ref(runtime/"data"/"animation",ref["bin_candidate"]))
            decoded=decode_bin(clip.read_bytes(),clip.as_posix())
            decoded["timeline"]=timeline(meta)
            cfgout=out/("clip_%03d.cfg.json"%i);write_json(cfgout,meta)
            binout=out/("clip_%03d.bin.json"%i);write_json(binout,decoded)
            row.update(status=decoded["status"],cfg_status=meta["status"])
            if godot and decoded["status"]=="ANIMATION_KEYS_IR_DECODED_UNVERIFIED":
                groups, omitted = playback_groups(decoded["groups"], rig["frames"])
                row["omitted_terminal_markers"] = omitted
                name="clip_%03d"%i
                if groups != decoded["groups"]:
                    binout = out / (name + ".playback.json")
                    write_json(binout, dict(decoded, groups=groups))
                uri="res://generated/"+name+".tscn"
                log=invoke(godot,out,scripts/"export_animation.gd",[out/"rig.json",binout,uri],"NATIVE_ANIMATION_PREVIEW_EXPORTED")
                (out/(name+".log")).write_text(log)
                clips.append({"resource":uri,"name":Path(ref["reference"]).stem})
                row.update(status="NATIVE_ANIMATION_PREVIEW_EXPORTED",resource=uri)
        except Exception as exc:row.update(status="BLOCKED",reason=str(exc))
    if godot and clips and pieces:
        try:
            write_json(out/"clips.json",clips)
            log=invoke(godot,out,scripts/"merge_character_clips.gd",[out/"clips.json","res://generated/character_rig.tscn"],"CHARACTER_CLIP_LIBRARY_PASS")
            (out/"merge.log").write_text(log)
            log=invoke(godot,out,scripts/"assemble_character_preview.gd",["res://generated/character_rig.tscn","res://generated/character.tscn",*pieces],"NATIVE_CHARACTER_ASSEMBLY_PASS")
            (out/"assembly.log").write_text(log)
            report["scene"]="generated/character.tscn";report["status"]="CHARACTER_PREVIEW_ASSEMBLED"
        except Exception as exc:report.update(status="CHARACTER_ASSEMBLY_BLOCKED",reason=str(exc))
    else:report["status"]="CHARACTER_DEPENDENCIES_STAGED"
    report["source_objects"]={p.as_posix():v for p,v in hydrate.files.items()}
    write_json(out/"character-build-report.json",report)
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime",required=True,type=Path);p.add_argument("--character",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path);p.add_argument("--godot");subset = p.add_mutually_exclusive_group()
    subset.add_argument("--max-clips", type=int, default=0)
    subset.add_argument("--clip", action="append", default=[], help="Exact CHF animation reference, repeatable")
    p.add_argument("--hydrate-lfs",action="store_true");p.add_argument("--max-bytes",type=int,default=128*1024*1024)
    a=p.parse_args()
    h=Hydrator(a.runtime,a.hydrate_lfs,a.max_bytes)
    r=build(a.runtime,a.character,a.out,h,a.godot,a.max_clips,a.clip)
    print(json.dumps({k:r[k] for k in ("status","slots","animations")},indent=2))
    if r["status"]=="CHARACTER_ASSEMBLY_BLOCKED":raise SystemExit(2)


if __name__=="__main__":main()
