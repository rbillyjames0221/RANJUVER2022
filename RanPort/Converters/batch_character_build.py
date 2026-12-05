"""Bounded CHF batch: each character gets its own native project and report."""
import argparse
from pathlib import Path
import json
from RanPort.Converters.character_build import build,Hydrator
from RanPort.Converters.asset_batch import write_json

def run(runtime,out,selected=None,max_characters=8,max_clips=0,max_bytes=256*1024*1024,godot=None,hydrate_lfs=False):
    runtime,out=Path(runtime).resolve(),Path(out).resolve()
    if out.is_relative_to(runtime) or out.exists() or max_characters<1:raise ValueError("Expected new output and positive character budget")
    out.mkdir(parents=True)
    inputs=sorted((runtime/"data"/"skinobject").rglob("*"),key=lambda p:p.as_posix().casefold())
    h=Hydrator(runtime,hydrate_lfs,max_bytes,max_files=4096)
    report={"characters":[],"original_parity_verified":False};count=0
    for p in inputs:
        if not p.is_file() or p.suffix.casefold()!=".chf":continue
        relative=p.relative_to(runtime).as_posix()
        row={"source":relative,"status":"DEFERRED"}
        report["characters"].append(row)
        if (selected and relative.casefold() not in selected) or count>=max_characters:continue
        count+=1
        try:
            target=out/p.relative_to(runtime).with_suffix("")
            r=build(runtime,p,target,h,godot,max_clips)
            row.update(status=r["status"],report=(target/"character-build-report.json").as_posix(),slots=len(r["slots"]),clips=len(r["animations"]))
        except Exception as exc:row.update(status="BLOCKED",reason=str(exc))
    report.update(hydrated_bytes=h.bytes,hydrated_files=len(h.files),attempted=count)
    write_json(out/"character-batch-report.json",report)
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    p.add_argument("--select",action="append");p.add_argument("--max-characters",type=int,default=8);p.add_argument("--max-clips",type=int,default=0);p.add_argument("--max-bytes",type=int,default=256*1024*1024);p.add_argument("--godot");p.add_argument("--hydrate-lfs",action="store_true")
    a=p.parse_args()
    r=run(a.runtime,a.out,{s.casefold() for s in a.select} if a.select else None,a.max_characters,a.max_clips,a.max_bytes,a.godot,a.hydrate_lfs)
    print(json.dumps({"attempted":r["attempted"],"hydrated_files":r["hydrated_files"],"converted":[c for c in r["characters"] if c["status"]!="DEFERRED"]},indent=2))
    if not r["attempted"] or any(c["status"] in ("BLOCKED","CHARACTER_ASSEMBLY_BLOCKED") for c in r["characters"]):raise SystemExit(2)

if __name__=="__main__":main()
