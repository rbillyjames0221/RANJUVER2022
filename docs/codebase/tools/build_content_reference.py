"""Generate UI layout/source/texture links and a bounded SQL schema inventory.
Run at repository root after checkout (UI files are regular Git blobs).
Optional SQL hydration must be limited to RanClient/Database/Other.
No asset rewriting, SQL execution, backup restore or game execution.
"""
from collections import defaultdict, Counter
from pathlib import Path
from urllib.parse import quote
import json, re, subprocess, xml.etree.ElementTree as ET

ROOT = Path.cwd()
OUT = ROOT / "docs/codebase/content-reference"
GUI = ROOT / "RanClient/RAN EP7/data/gui"
SOURCE = ROOT / "RanSource"
SNAPSHOT = "e1ba48e55d97cf692338888fc7eaf463ac257d2e"
BASE = "https://github.com/rbillyjames0221/RANJUVER2022/blob/" + SNAPSHOT + "/"
paths = subprocess.check_output(["git","ls-files","-z","RanSource","RanClient"]).decode("utf-8",errors="replace").split("\0")
paths = [p for p in paths if p]
OUT.mkdir(parents=True,exist_ok=True)
def write(name, value):
    (OUT/name).write_text(value,encoding="utf-8")
def rel(p):
    return p.relative_to(ROOT).as_posix()
def link(p,line=None):
    return "["+p.replace("|",r"\|")+"]("+BASE+quote(p,safe="/")+("#L"+str(line) if line else "")+")"
def md(s):
    return str(s or "").replace("|",r"\|").replace("\n"," ").replace("\r"," ")
def attr(e,tag,keys):
    a=e.find(tag)
    return tuple(a.get(k,"") for k in keys) if a is not None else tuple("" for k in keys)
def parse(raw):
    try: return ET.fromstring(raw)
    except (ET.ParseError,UnicodeDecodeError,LookupError,ValueError):
        for enc in ("utf-8-sig","cp949","cp1252"):
            try:
                t=raw.decode(enc)
                t=re.sub(r'^\s*<\?xml[^?]*\?>',"",t,count=1)
                return ET.fromstring(t)
            except (UnicodeDecodeError,ET.ParseError,ValueError): pass
        raise ValueError("Not parseable XML")
header=(SOURCE/"Lib_Engine/Common/XMLEncrypt.h").read_text(encoding="utf-8",errors="replace")
k1=int(re.search(r"XMLCRYPT_KEY_1\s*=\s*(0x[0-9a-fA-F]+|\d+)",header)[1],0)
k2=int(re.search(r"XMLCRYPT_KEY_2\s*=\s*(0x[0-9a-fA-F]+|\d+)",header)[1],0)
def decode(raw):
    return bytes((((b-(k1^k2))&255)^k1) for b in raw)
lists=defaultdict(list)
for line in (GUI/"XMLList.ini").read_text(encoding="utf-8-sig",errors="replace").splitlines():
    m=re.match(r"\s*(NOR|ENC)\s*=\s*([^;#\r\n]+)",line,re.I)
    if m: lists[m[1].upper()].append(m[2].strip())
files={p.name.casefold():p for p in GUI.iterdir() if p.is_file() and p.suffix.lower()==".xml"}
listed={}
order=[]
missing=[]
for kind in ("NOR","ENC"):
    for name in lists[kind]:
        p=files.get(name.casefold())
        if p is None: missing.append((kind,name));continue
        if p not in listed: order.append(p)
        listed[p]=kind
order+=sorted(p for p in files.values() if p not in listed)
rows_by_file={}
text_by_file={}
recovery_issues=[]
errors=[]
allids=set()
textures=defaultdict(list)
for p in paths:
    if p.startswith("RanClient/"):
        textures[Path(p).name.casefold()].append(p)
for p in order:
    raw=p.read_bytes()
    kind=listed.get(p,"unlisted")
    tries=[("encoded",decode(raw)),("plain",raw)] if kind=="ENC" else [("plain",raw),("encoded",decode(raw))]
    data=None
    for mode,b in tries:
        try:
            root=parse(b)
            if root.tag.upper() not in {"INTERFACE","TEXT"}: continue
            data=root
            break
        except ValueError: pass
    if data is None:
        # TinyXML accepts some legacy input that ElementTree rejects. Recover
        # independent records conservatively; preserve the original and flag every
        # non-strict parse. Do not equate tolerant recovery with runtime validity.
        for mode,b in tries:
            txt=b.decode("utf-8-sig",errors="replace")
            if not re.search(r"<(?:INTERFACE|TEXT)(?:\s|>)",txt,re.I): continue
            txt=re.sub(r"<!--.*?-->","",txt,flags=re.S)
            tag="INTERFACE" if re.search(r"<INTERFACE(?:\s|>)",txt,re.I) else "TEXT"
            data=ET.Element(tag)
            expected=r"CONTROL" if tag=="INTERFACE" else r"(?:SENTENSE|WORD)"
            matches=list(re.finditer(r"<("+expected+r")\b[^>]*>.*?</\1\s*>",txt,re.S|re.I))
            if not matches:
                data=None;continue
            failed=0
            for m in matches:
                fragment=m[0]
                try:
                    # Bare & and malformed XML comments are common in old assets.
                    node=ET.fromstring(re.sub(r"&(?!#\d+;|#x[0-9A-Fa-f]+;|amp;|lt;|gt;|apos;|quot;)","&amp;",fragment))
                    data.append(node)
                except ET.ParseError:
                    failed+=1
                    recovery_issues.append((p.name,m.start(), "record could not be parsed independently"))
                    # Keep a record identifier even if the original child structure
                    # cannot be reconstructed. Extract only explicitly quoted fields.
                    opening=fragment.split(">",1)[0]
                    attrs=dict((a,v) for a,_,v in re.findall(r"""([\w:-]+)\s*=\s*(["'])(.*?)\2""",opening,re.S))
                    node=ET.Element(m[1].upper(),attrs)
                    for child in re.finditer(r"<(WINDOW_POS|WINDOW_ALIGN|WINDOW_CHANGE|TEXTURE|TEXTURE_POS|VALUE)\b([^>]*?)(?:/\s*>|>(.*?)</\1\s*>)",fragment,re.S|re.I):
                        ca=dict((a,v) for a,_,v in re.findall(r"""([\w:-]+)\s*=\s*(["'])(.*?)\2""",child[2],re.S))
                        c=ET.SubElement(node,child[1].upper(),ca)
                        if child[1].upper()=="TEXTURE": c.text=(child[3] or "").strip()
                    data.append(node)
            mode=mode+" / tolerant record recovery ("+str(failed)+" lexical records)"
            break
    if data is None:
        errors.append((p.name,kind,"not parseable or recoverable as INTERFACE or TEXT"))
        continue
    if data.tag.upper()=="TEXT":
        entries=[]
        for n in data:
            if n.tag.upper() not in {"SENTENSE","WORD"}: continue
            tid=n.get("Id","")
            entries.append((n.tag,n.get("Ver",""),tid,[(v.get("Lang",""),v.get("Index","")) for v in n.findall("VALUE")]))
            if tid: allids.add(tid)
        text_by_file[p]=(mode,entries)
        continue
    rows=[]
    for c in data.findall("CONTROL"):
        cid=c.get("Id","")
        local=c.get("Local","")
        pos=attr(c,"WINDOW_POS","XYWH")
        align=attr(c,"WINDOW_ALIGN","XY")
        change=attr(c,"WINDOW_CHANGE","XY")
        te=c.find("TEXTURE")
        tex=(te.text or "").strip() if te is not None else ""
        dims=(te.get("SizeX",""),te.get("SizeY","")) if te is not None else ("","")
        rect=attr(c,"TEXTURE_POS","XYWH")
        uv=""
        try:
            x,y,w,h=map(float,rect);sx,sy=map(float,dims)
            uv=", ".join(format(v,".7g") for v in ((x+.25)/sx,(y+.25)/sy,w/sx,h/sy))
        except (ValueError,ZeroDivisionError):pass
        candidates=textures.get(tex.replace("\\","/").split("/")[-1].casefold(),[]) if tex else []
        rows.append((cid,local,pos,align,change,tex,dims,rect,uv,candidates))
        if cid: allids.add(cid)
    rows_by_file[p]=(kind,mode,rows)
# Find exact quoted string IDs in checked-in source; not a resolved C++ call graph.
refs=defaultdict(list)
for p in paths:
    if not p.startswith("RanSource/") or Path(p).suffix.lower() not in {".cpp",".c",".h",".hpp",".inl",".cc",".cxx"}: continue
    for i,line in enumerate((ROOT/p).read_bytes().splitlines(),1):
        if b'"' not in line: continue
        for m in re.finditer(rb'"([^"\\\r\n]+)"',line):
            token=m[1].decode("utf-8",errors="replace")
            if token in allids:
                refs[token].append((p,i))
owners=defaultdict(list)
summary=[]
metrics=Counter(xml_files=len(order),parsed_xml=len(rows_by_file)+len(text_by_file),layout_files=len(rows_by_file),text_resource_files=len(text_by_file),xml_errors=len(errors),missing_list_entries=len(missing),tolerant_layouts=sum("tolerant" in m for _,m,_ in rows_by_file.values()),tolerant_text_files=sum("tolerant" in m for m,_ in text_by_file.values()),lexically_recovered_records=len(recovery_issues))
for index,(p,(kind,mode,rows)) in enumerate(rows_by_file.items(),1):
    name=f"UI-{index:02d}.md"
    summary.append(f"| [{md(p.name)}]({name}) | {kind} | {mode} | {len(rows)} |")
    out=[f"# {p.name}","","Original: "+link(rel(p)),f"","Load-list mode: **{kind}**. Parsed as **{mode}**. {len(rows)} control records. Source links are exact string matches, not proof of runtime creation or ownership.","","Positions and UVs below are XML configuration values; parent positioning and language overrides occur in the engine.","","| ID | Local | X,Y,W,H | Align | Change | Texture / atlas dimensions | Atlas rect | UV rectangle | Source references |","|---|---|---|---|---|---|---|---|---|"]
    for cid,local,pos,align,change,tex,dims,rect,uv,candidates in rows:
        owners[cid].append((name,local))
        metrics["controls"]+=1
        if refs[cid]: metrics["controls_with_literal_source_match"]+=1
        if tex:
            metrics["textured_controls"]+=1
            if candidates: metrics["controls_with_texture_candidate"]+=1
        sr="; ".join("["+Path(q).name+":"+str(n)+"]("+BASE+quote(q,safe="/")+"#L"+str(n)+")" for q,n in sorted(set(refs[cid])))
        texture=md(tex)+(" ("+",".join(dims)+")" if tex else "")
        if candidates: texture+="; "+"; ".join(link(q) for q in candidates)
        out.append("| "+" | ".join([md(cid),md(local),md(",".join(pos)),md(",".join(align)),md(",".join(change)),texture,md(",".join(rect)),md(uv),sr or "—"])+" |")
    write(name,"\n".join(out)+"\n")
metrics["unique_control_ids"]=len(owners)
metrics["unique_ids_with_literal_source_match"]=sum(bool(refs[x]) for x in owners)
textindex=["# Localization and text resources","","These files use TEXT rather than INTERFACE. IDs and language/index metadata only; user-facing strings are not duplicated.","","| File | Parse mode | Records |","|---|---|---:|"]
for i,(p,(mode,entries)) in enumerate(text_by_file.items(),1):
    name=f"TEXT-{i:02d}.md"
    textindex.append(f"| [{md(p.name)}]({name}) | {md(mode)} | {len(entries)} |")
    out=["# "+p.name,"","Original: "+link(rel(p)),"","Parse mode: "+mode,"","| Type | Version | ID | Languages / indexes | Source literal matches |","|---|---|---|---|---|"]
    for typ,ver,tid,langs in entries:
        metrics["text_records"]+=1
        if refs[tid]:metrics["text_records_with_source_match"]+=1
        sr="; ".join("["+Path(q).name+":"+str(n)+"]("+BASE+quote(q,safe="/")+"#L"+str(n)+")" for q,n in sorted(set(refs[tid])))
        out.append("| "+" | ".join([md(typ),md(ver),md(tid),md("; ".join(a+(":"+b if b else "") for a,b in langs)),sr or "—"])+" |")
    write(name,"\n".join(out)+"\n")
write("TEXT_RESOURCES.md","\n".join(textindex)+"\n")
write("RECOVERY_ISSUES.md","# Legacy XML recovery issues\n\nRecovered fields are lexical candidates, not proof of valid runtime XML. Offsets below are character positions in the in-memory text.\n\n"+"\n".join(f"- {md(p)} @ {n}: {md(e)}" for p,n,e in recovery_issues)+"\n")
index=["# UI control ID reverse index","","All actual layout IDs; duplicate IDs and locales are retained.","","| ID | Layout pages / locale | Source reference count |","|---|---|---|"]
for cid in sorted(owners):
    index.append("| "+md(cid)+" | "+"; ".join(f"[{n}]({n}) ({md(l)})" for n,l in owners[cid])+" | "+str(len(set(refs[cid])))+" |")
write("UI_CONTROL_INDEX.md","\n".join(index)+"\n")
# Index SQL object declaration names only. Never include rows, literals, bodies, credentials or backups.
sqls=[p for p in paths if p.startswith("RanClient/Database/Other/") and Path(p).suffix.lower()==".sql"]
sqlout=["# SQL script object inventory","","Read-only metadata: declaration names, not a schema restore or executed SQL. No rows or procedure bodies are published.","","| Script | Status | CREATE / ALTER declarations (lexical candidates) |","|---|---|---|"]
sqlpattern=re.compile(r"\b(?:CREATE(?:\s+OR\s+ALTER)?|ALTER)\s+(TABLE|PROC(?:EDURE)?|VIEW|FUNCTION|TRIGGER|INDEX|DATABASE|SCHEMA)\s+((?:\[[^\]\r\n]+\]|[A-Za-z_#][\w$#@]*)(?:\s*\.\s*(?:\[[^\]\r\n]+\]|[A-Za-z_#][\w$#@]*))*)",re.I)
for p in sqls:
    raw=(ROOT/p).read_bytes()
    if raw.startswith(b"version https://git-lfs.github.com/spec/v1"):
        metrics["sql_pointer_only"]+=1
        sqlout.append(f"| {link(p)} | LFS pointer only | — |");continue
    txt=raw.decode("utf-16",errors="replace") if raw.startswith((b"\xff\xfe",b"\xfe\xff")) else raw.decode("utf-8-sig",errors="replace")
    txt=re.sub(r"/\*.*?\*/|--[^\n]*|'(?:''|[^'])*'"," ",txt,flags=re.S)
    objects=sorted(set((a.upper(),b) for a,b in sqlpattern.findall(txt)))
    metrics["sql_scripts_read"]+=1
    metrics["sql_declaration_candidates"]+=len(objects)
    sqlout.append(f"| {link(p)} | read | "+("; ".join(md(a+" "+b) for a,b in objects) or "none detected")+" |")
write("SQL_OBJECTS.md","\n".join(sqlout)+"\n")
report=["# Client UI and SQL content reference","","UI layouts are parsed using the existing repository's byte decoder where needed. Exact ID matches and filename matches are candidates, not a runtime call graph. No asset bytes, SQL bodies, or account records are published.","","## Coverage","","| Metric | Count |","|---|---:|"]+[f"| {k} | {v} |" for k,v in sorted(metrics.items())]+["","## Layouts","","| Layout | List flag | Parsed as | Controls |","|---|---|---|---:|"]+summary+["","[Reverse control-ID index](UI_CONTROL_INDEX.md) · [Text resource index](TEXT_RESOURCES.md) · [SQL declaration index](SQL_OBJECTS.md) · [Recovery issues](RECOVERY_ISSUES.md)","","## Missing list entries / parse failures",""]+[f"- Missing: {md(k)} {md(n)}" for k,n in missing]+[f"- Parse failure: {md(n)} ({md(k)}): {md(e)}" for n,k,e in errors]+["","Unlisted XML files are documented but are not assumed to be loaded. Unmatched IDs may be dynamically constructed or unused; unmatched textures may use alternate names or packages. SQL scripts are only read if hydrated; backup files are not restored."]
write("README.md","\n".join(report)+"\n")
write("coverage.json",json.dumps(dict(metrics),indent=2,sort_keys=True)+"\n")
print(json.dumps(dict(metrics),sort_keys=True))
