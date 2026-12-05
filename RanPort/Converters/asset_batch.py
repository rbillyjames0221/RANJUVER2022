"""Bounded, resumable asset conversion pass with explicit source dispositions.

Consumes hydrated inputs only. Source LFS verification is performed before
conversion by the existing full_asset_batches tool. Outputs are isolated by
source-relative path, never overwritten, and never marked full parity.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from RanPort.Converters.character_config import decode_chf
from RanPort.Converters.skin_piece import decode as decode_cps
from RanPort.Converters.egp import decode_egp
from RanPort.Converters.texture_material import stage_texture
from RanPort.Converters.world_geometry import decode_wld0,to_glb

SUFFIXES={".chf",".cps",".egp",".wld0",".bin",".cfg",".mtf",".dds",".x",".mxf"}


def write_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+".tmp")
    temp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    temp.replace(path)


def family(p):
    suffix=p.suffix.casefold()
    if suffix==".bin" and "animation" in [x.casefold() for x in p.parts]:return "animation"
    if suffix==".cfg" and "animation" in [x.casefold() for x in p.parts]:return "animation_cfg"
    if suffix in (".x",".mxf") and "skeleton" in [x.casefold() for x in p.parts]:return "rig"
    if suffix in (".x",".mxf") and "object" in [x.casefold() for x in p.parts]:return "object"
    return {".chf":"character",".cps":"piece",".egp":"effect",".wld0":"world",".mtf":"texture",".dds":"texture"}.get(suffix,"unsupported")


def convert_one(p,out,kind):
    raw=p.read_bytes()
    if kind=="character":data=decode_chf(raw,p.as_posix())
    elif kind=="piece":data=decode_cps(raw,p.as_posix())
    elif kind=="effect":data=decode_egp(raw,p.as_posix())
    elif kind=="world":
        meshes,data=decode_wld0(raw)
        out.with_suffix(".glb").write_bytes(to_glb(meshes,data))
    elif kind=="texture":data=stage_texture(p,out.with_suffix(".png"))
    elif kind=="animation":
        from RanPort.Converters.animation_bin import decode_bin
        data=decode_bin(raw,p.as_posix())
    elif kind=="animation_cfg":
        from RanPort.Converters.animation_cfg import decode_cfg
        data=decode_cfg(raw,p.as_posix())
    elif kind=="rig":
        from RanPort.Converters.mxf import decode_x
        from RanPort.Converters.x_skeleton import decode_rig
        data=decode_rig(decode_x(raw,p.suffix),source=p.as_posix())
        data["original_container_sha256"]=hashlib.sha256(raw).hexdigest()
    elif kind=="object":
        import subprocess
        from RanPort.Converters.mxf import decode_x
        from RanPort.Converters.gltf_audit import inspect_glb
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"object.x";path.write_bytes(decode_x(raw,p.suffix))
            dest=out.with_suffix(".glb")
            subprocess.run(["assimp","export",str(path),str(dest.resolve()),"-fglb2"],check=True,timeout=180,capture_output=True)
            data=inspect_glb(dest)
            data["status"]="STATIC_OBJECT_GLB_PREVIEW"
    else:raise ValueError("No converter for family")
    write_json(out,data)
    return data["status"]


def run(root,out,selected=None,max_files=100,max_bytes=128*1024*1024):
    root,out=Path(root),Path(out)
    if out.resolve().is_relative_to(root.resolve()) or max_files<=0 or max_bytes<=0:
        raise ValueError("Unsafe output or budget")
    out.mkdir(parents=True,exist_ok=True)
    rows=[];used=0;size=0
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.is_symlink():continue
        rel=p.relative_to(root)
        kind=family(rel)
        if kind=="unsupported":continue
        row={"source":rel.as_posix(),"family":kind,"state":"DEFERRED","original_parity_verified":False}
        rows.append(row)
        if selected is not None and rel.as_posix() not in selected:continue
        if used>=max_files or size+p.stat().st_size>max_bytes:continue
        used+=1;size+=p.stat().st_size
        with p.open("rb") as f:
            if f.read(42).startswith(b"version https://git-lfs.github.com/spec/v1"):
                row["state"]="LFS_POINTER_BLOCKED";continue
        target=out/rel.parent/(rel.name+".json")
        if target.exists():
            row["state"]="EXISTING_OUTPUT_REQUIRES_NEW_DESTINATION";continue
        target.parent.mkdir(parents=True,exist_ok=True)
        try:
            row["source_sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
            row["state"]=convert_one(p,target,kind)
            row["output"]=target.relative_to(out).as_posix()
        except Exception as exc:
            row.update(state="BLOCKED",reason=str(exc))
    report={"states":dict(Counter(r["state"] for r in rows)),"files":rows,"attempted":used,"bytes":size,"original_parity_verified":False}
    write_json(out/"batch_report.json",report)
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    p.add_argument("--select",action="append");p.add_argument("--max-files",type=int,default=100)
    p.add_argument("--max-bytes",type=int,default=128*1024*1024)
    a=p.parse_args()
    print(json.dumps(run(a.root,a.out,set(a.select) if a.select else None,a.max_files,a.max_bytes)["states"],indent=2))


if __name__=="__main__":main()
