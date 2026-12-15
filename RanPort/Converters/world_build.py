"""Hydrate WLD0 and referenced textures, then export a self-contained world GLB.
Includes source collision and derived preview navigation when available.
"""
import argparse,hashlib,json,re
from pathlib import Path
from RanPort.Converters.character_build import Hydrator,texture_stage,invoke
from RanPort.Converters.texture_material import read_glb,glb_bytes
from RanPort.Converters.world_geometry import decode_wld0,to_glb,collision_blob
from RanPort.Converters.asset_batch import write_json

def build(runtime,source,out,hydrate,godot=None):
    runtime,out=Path(runtime).resolve(),Path(out).resolve()
    if out.is_relative_to(runtime) or out.exists():raise ValueError("Expected new output outside original client")
    out.mkdir(parents=True);(out/"generated").mkdir()
    source=hydrate(source)
    meshes,report=decode_wld0(source.read_bytes())
    model,binary=read_glb(to_glb(meshes,report))
    cache={};report["textures"]=[];report["texture_blockers"]=[]
    for i,m in enumerate(report["materials"]):
        ref=m["texture"]
        if not ref:continue
        try:
            rec=texture_stage(runtime,ref,out/"textures",hydrate,cache)
            png=Path(rec["png"]).read_bytes()
            while len(binary)%4:binary.append(0)
            view=len(model["bufferViews"]);model["bufferViews"].append({"buffer":0,"byteOffset":len(binary),"byteLength":len(png)})
            binary.extend(png)
            images=model.setdefault("images",[]);idx=len(images);images.append({"bufferView":view,"mimeType":"image/png","name":Path(rec["source"]).name})
            textures=model.setdefault("textures",[]);tid=len(textures);textures.append({"source":idx})
            material=model["materials"][i]
            material["pbrMetallicRoughness"]["baseColorTexture"]={"index":tid}
            if material["alphaMode"]=="MASK":material["alphaCutoff"]=0.5
            material["extras"]["source_texture_sha256"]=rec["source_sha256"]
            report["textures"].append(dict(rec,material_index=i))
        except Exception as exc:report["texture_blockers"].append({"material":i,"texture":ref,"reason":str(exc)})
    glb=out/"world.glb";glb.write_bytes(glb_bytes(model,binary))
    extra=[]
    if report["collision_triangles"]:
        collision=out/"world.rcol"
        collision.write_bytes(collision_blob(meshes))
        report["collision_sha256"]=hashlib.sha256(collision.read_bytes()).hexdigest()
        extra.append(collision)
    report["source_objects"]={p.as_posix():v for p,v in hydrate.files.items()}
    if godot:
        (out/"project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
        try:
            log=invoke(godot,out,Path(__file__).with_name("import_native_world.gd"),[glb,"res://generated/world.tscn",*extra],"NATIVE_WORLD_IMPORT_PASS")
            match=re.search(r"nav_polygons=(\d+)",log)
            if match:report["derived_navigation_polygons"]=int(match[1])
            (out/"import.log").write_text(log);report["native_scene"]="generated/world.tscn"
        except Exception as exc:report["native_scene_blocker"]=str(exc)
    write_json(out/"world-report.json",report)
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime",required=True,type=Path);p.add_argument("--source",required=True,type=Path);p.add_argument("--out",required=True,type=Path);p.add_argument("--godot");p.add_argument("--hydrate-lfs",action="store_true")
    a=p.parse_args()
    h=Hydrator(a.runtime,a.hydrate_lfs,256*1024*1024)
    r=build(a.runtime,a.source,a.out,h,a.godot)
    print(json.dumps({k:r.get(k) for k in ("meshes","vertices","triangles","collision_triangles","derived_navigation_polygons","native_scene","native_scene_blocker","texture_blockers")}|{"textured_materials":len(r["textures"])},indent=2))
    if a.godot and not r.get("native_scene"):raise SystemExit(2)

if __name__=="__main__":main()
