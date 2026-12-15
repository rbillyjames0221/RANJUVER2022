"""Compile decoded original EGP tree to native Godot preview nodes.
Unknown effect types and missing textures are explicit blockers, not placeholders.
"""
import argparse,json
from pathlib import Path
from RanPort.Converters.character_build import Hydrator,texture_stage,invoke
from RanPort.Converters.egp import decode_egp
from RanPort.Converters.asset_batch import write_json

def build(runtime,source,out,hydrate,godot):
    runtime,out=Path(runtime).resolve(),Path(out).resolve()
    if out.is_relative_to(runtime) or out.exists():raise ValueError("Expected new output outside original client")
    out.mkdir(parents=True);(out/"generated").mkdir()
    source=hydrate(source);data=decode_egp(source.read_bytes(),source.as_posix())
    cache={};report={"source":source.as_posix(),"tree_status":data["status"],"nodes":data["nodes"],"source_sha256":data["sha256"],"original_parity_verified":False,"textures":[],"blocked":[]}
    def walk(node):
        if not node:return
        if not node.get("preview_supported"):report["blocked"].append({"type":node["type_name"],"version":node["version"],"reason":"Unsupported native property layout"})
        elif node["type"] in (2,3):
            try:
                rec=texture_stage(runtime,node["texture"],out/"textures",hydrate,cache)
                node["preview_png"]=rec["png"];report["textures"].append(rec)
            except Exception as exc:report["blocked"].append({"type":node["type_name"],"texture":node.get("texture"),"reason":str(exc)})
        walk(node.get("sibling"));walk(node.get("child"))
    walk(data.get("root"))
    write_json(out/"effect.json",data)
    (out/"project.godot").write_text('config_version=5\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    try:
        log=invoke(godot,out,Path(__file__).with_name("export_effect_preview.gd"),[out/"effect.json","res://generated/effect.tscn"],"NATIVE_EGP_PREVIEW_PASS")
        (out/"import.log").write_text(log);report["scene"]="generated/effect.tscn"
    except Exception as exc:report["scene_blocker"]=str(exc)
    report["source_objects"]={p.as_posix():v for p,v in hydrate.files.items()}
    write_json(out/"effect-report.json",report);return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime",required=True,type=Path);p.add_argument("--source",required=True,type=Path);p.add_argument("--out",required=True,type=Path);p.add_argument("--godot",required=True);p.add_argument("--hydrate-lfs",action="store_true")
    a=p.parse_args();r=build(a.runtime,a.source,a.out,Hydrator(a.runtime,a.hydrate_lfs,64*1024*1024),a.godot)
    print(json.dumps(r,indent=2))
    if not r.get("scene"):raise SystemExit(2)

if __name__=="__main__":main()
