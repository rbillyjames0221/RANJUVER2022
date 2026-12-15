"""Hydrate WLD0 and referenced textures, then export a self-contained world GLB.
Includes original collision and native WLD navigation when available, with a
bounded collision-derived preview bake only when native navigation is absent.
"""
import argparse,hashlib,json,re
from pathlib import Path
from RanPort.Converters.character_build import Hydrator,invoke
from RanPort.Converters.texture_material import read_glb,glb_bytes,stage_texture,TextureResolver
from RanPort.Converters.world_geometry import decode_wld0,to_glb,collision_blob
from RanPort.Converters.asset_batch import write_json
from RanPort.Converters.world_navigation import decode_navigation

def _stage_texture(runtime,reference,out,hydrate,cache,resolver):
    path=hydrate(resolver.resolve(reference))
    if path not in cache:
        name=hashlib.sha256(path.relative_to(runtime).as_posix().encode()).hexdigest()[:16]+".png"
        record=stage_texture(path,out/name)
        if record["native_alpha_mode"]=="UNKNOWN":
            record["native_alpha_mode"]="OPAQUE" if record["alpha_range"][0]==255 else "BLEND"
            record["preview_alpha_approximation"]=True
        cache[path]=record
    return cache[path]

def _navigation_evidence(source,hydrate,native_navigation):
    """Preserve original navigation evidence; malformed supplied data must fail."""
    if native_navigation is not None:
        if isinstance(native_navigation,dict):
            return native_navigation
        path=Path(native_navigation)
        if path.stat().st_size>160*1024*1024:
            raise ValueError("Native navigation JSON exceeds the byte budget")
        result=json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(result,dict):
            raise ValueError("Expected native navigation object")
        return result
    sibling=source.with_suffix(".wld")
    if sibling.is_file():
        path=hydrate(sibling)
        return decode_navigation(path.read_bytes(),path.as_posix())
    return None

def build(runtime,source,out,hydrate,godot=None,resolver=None,native_navigation=None):
    runtime,out=Path(runtime).resolve(),Path(out).resolve()
    if out.is_relative_to(runtime) or out.exists():raise ValueError("Expected new output outside original client")
    out.mkdir(parents=True);(out/"generated").mkdir()
    source=hydrate(source)
    meshes,report=decode_wld0(source.read_bytes(),defer_uv_validation=True)
    resolver=resolver or TextureResolver(runtime)
    cache={};report["textures"]=[];report["texture_blockers"]=[]
    staged={}
    for i,m in enumerate(report["materials"]):
        ref=m["texture"]
        if not ref:continue
        try:
            rec=_stage_texture(runtime,ref,out/"textures",hydrate,cache,resolver)
            staged[i]=rec
            report["textures"].append(dict(rec,material_index=i))
        except Exception as exc:report["texture_blockers"].append({"material":i,"texture":ref,"reason":str(exc)})
    report["source_objects"]={p.as_posix():v for p,v in hydrate.files.items()}
    # Resolve/prove actual image content before allowing material-neutral UV
    # canonicalization. Any other nonfinite UV still fails the export.
    try:
        model,binary=read_glb(to_glb(meshes,report,texture_records=staged))
    except Exception as exc:
        report["geometry_export_blocker"]=str(exc)
        write_json(out/"world-report.json",report)
        raise
    for i,rec in staged.items():
        try:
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
        except Exception as exc:report["texture_blockers"].append({"material":i,"texture":report["materials"][i]["texture"],"reason":str(exc)})
    glb=out/"world.glb";glb.write_bytes(glb_bytes(model,binary))
    extra=[]
    if report["collision_triangles"]:
        collision=out/"world.rcol"
        collision.write_bytes(collision_blob(meshes))
        report["collision_sha256"]=hashlib.sha256(collision.read_bytes()).hexdigest()
        extra.append(collision)
    try:
        navigation=_navigation_evidence(source,hydrate,native_navigation)
        if navigation is not None:
            report["native_navigation_source"]={key:value for key,value in navigation.items()
                if key not in {"vertices","triangles","cell_ids","links"}}
            if navigation.get("present") is False and navigation.get("status")=="NATIVE_WORLD_NAVIGATION_ABSENT":
                report["native_navigation_absent"]=True
            else:
                if not extra:
                    raise ValueError("Original navigation requires preserved original collision for this world import")
                if navigation.get("present") is not True or navigation.get("status")!="NATIVE_WORLD_NAVIGATION_DECODED":
                    raise ValueError("Expected decoded native navigation or explicit native absence")
                native_path=out/"world.navigation.json"
                native_path.write_text(json.dumps(navigation,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
                report["native_navigation_json_sha256"]=hashlib.sha256(native_path.read_bytes()).hexdigest()
                extra.append(native_path)
    except Exception as exc:
        report["native_navigation_blocker"]=str(exc)
        write_json(out/"world-report.json",report)
        raise
    report["source_objects"]={p.as_posix():v for p,v in hydrate.files.items()}
    if godot:
        (out/"project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
        try:
            log=invoke(godot,out,Path(__file__).with_name("import_native_world.gd"),[glb,"res://generated/world.tscn",*extra],"NATIVE_WORLD_IMPORT_PASS")
            match=re.search(r"nav_polygons=(\d+)",log)
            if match:report["derived_navigation_polygons"]=int(match[1])
            for line in log.splitlines():
                if line.startswith("NATIVE_WORLD_NAVIGATION "):
                    report["navigation"]=json.loads(line[len("NATIVE_WORLD_NAVIGATION "):])
                    if report["navigation"]["state"] not in {"BAKED","IMPORTED_NATIVE"}:
                        report["derived_navigation_blocker"]=report["navigation"]["state"]
            (out/"import.log").write_text(log);report["native_scene"]="generated/world.tscn"
        except Exception as exc:report["native_scene_blocker"]=str(exc)
    write_json(out/"world-report.json",report)
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime",required=True,type=Path);p.add_argument("--source",required=True,type=Path);p.add_argument("--out",required=True,type=Path);p.add_argument("--godot");p.add_argument("--hydrate-lfs",action="store_true")
    p.add_argument("--native-navigation",type=Path,help="Verified original WLD navigation JSON; otherwise inspect a sibling .wld")
    a=p.parse_args()
    h=Hydrator(a.runtime,a.hydrate_lfs,256*1024*1024)
    r=build(a.runtime,a.source,a.out,h,a.godot,native_navigation=a.native_navigation)
    print(json.dumps({k:r.get(k) for k in ("meshes","vertices","triangles","collision_triangles","derived_navigation_polygons","native_scene","native_scene_blocker","texture_blockers")}|{"textured_materials":len(r["textures"])},indent=2))
    if a.godot and not r.get("native_scene"):raise SystemExit(2)

if __name__=="__main__":main()
