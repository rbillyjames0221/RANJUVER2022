"""Read original DirectX MeshMaterialList slot identities, not Assimp order."""
from pathlib import PurePosixPath
from RanPort.Converters.x_skeleton import _tokens_text,_tokens_binary,MAX_INPUT_BYTES
from RanPort.Converters.skin_piece import PieceError

KINDS={"Frame","Mesh","MeshMaterialList","Material","TextureFilename","TextureFileName"}

def _parse_mesh(raw,container,spans=None):
    if len(raw)<16 or len(raw)>MAX_INPUT_BYTES or raw[:4]!=b"xof ":
        raise PieceError("Unsupported X source")
    if raw[8:12] in (b"bzip",b"tzip"):
        from RanPort.Converters.x_compression import decompress_x
        raw=decompress_x(raw,MAX_INPUT_BYTES)
    if raw[8:12]==b"txt ":ts=_tokens_text(raw[16:])
    elif raw[8:12]==b"bin " and raw[12:16] in (b"0032",b"0064"):
        ts=_tokens_binary(raw[16:],4 if raw[12:16]==b"0032" else 8, spans=spans)
    else:raise PieceError("Unsupported X material encoding")
    blocks=[];stack=[]
    for i,(kind,val) in enumerate(ts):
        if kind!="symbol":continue
        if val=="{":
            typ=None;name=None
            if i>=2 and ts[i-2][0]=="name" and ts[i-2][1] in KINDS and ts[i-1][0]=="name":
                typ,name=ts[i-2][1],ts[i-1][1]
            elif i>=1 and ts[i-1][0]=="name" and ts[i-1][1] in KINDS:typ=ts[i-1][1]
            template=any(ts[j]==("name","template") for j in range(max(0,i-3),i)) or (bool(stack) and blocks[stack[-1]]["template"])
            b={"type":typ,"name":name,"start":i,"parent":stack[-1] if stack else None,"template":template,"children":[]}
            idx=len(blocks);blocks.append(b)
            if stack:blocks[stack[-1]]["children"].append(idx)
            stack.append(idx)
        elif val=="}":
            if not stack:raise PieceError("Unbalanced X material block")
            blocks[stack.pop()]["end"]=i
    if stack:raise PieceError("Truncated X material block")
    candidates=[]
    for b in blocks:
        if b["type"]!="Mesh" or b["template"]:continue
        parent=blocks[b["parent"]] if b["parent"] is not None else {}
        frame=parent.get("name") if parent.get("type")=="Frame" else None
        # DxSkinMesh9::SetupNameOnMeshContainer names anonymous child frames.
        if not frame and parent.get("type")=="Frame" and parent["parent"] is not None:
            grand=blocks[parent["parent"]]
            if grand["type"]=="Frame" and grand["name"]:
                frame=grand["name"]+"[Mesh]"
        if b["name"]==container or (not b["name"] and frame==container):
            candidates.append(b)
    if len(candidates)!=1:raise PieceError("Native X material container not unique: "+container)
    return raw, ts, blocks, candidates[0]


def isolate_mesh(raw, container):
    """Keep each CPS mesh's own inverse binds before Assimp merges skins by name."""
    if raw[8:12] not in (b"bin ", b"bzip"):
        return raw
    spans = {}
    data, _, blocks, selected = _parse_mesh(raw, container, spans)
    remove = []
    for block in blocks:
        if block["type"] != "Mesh" or block["template"] or block is selected:
            continue
        first = block["start"] - (2 if block["name"] is not None else 1)
        remove.append((16 + spans[first], 18 + spans[block["end"]]))
    if not remove:
        return raw
    result = bytearray()
    cursor = 0
    for begin, end in remove:
        if begin < cursor or end <= begin:
            raise PieceError("Overlapping mesh blocks")
        result.extend(data[cursor:begin])
        cursor = end
    result.extend(data[cursor:])
    _parse_mesh(result, container)
    return bytes(result)


def source_slots(raw,container):
    _, ts, blocks, selected = _parse_mesh(raw, container)
    material_defs={}
    def material(b):
        textures=[]
        for j in b["children"]:
            k=blocks[j]
            if k["type"] in ("TextureFilename","TextureFileName"):
                textures.extend(v for t,v in ts[k["start"]+1:k["end"]] if t=="string")
        if len(textures)>1:raise PieceError("Multiple native textures in slot")
        return {"name":b["name"],"texture":textures[0] if textures else None}
    for b in blocks:
        if b["type"]=="Material" and b["name"] and not b["template"]:
            material_defs.setdefault(b["name"],[]).append(b)
    lists=[blocks[j] for j in selected["children"] if blocks[j]["type"]=="MeshMaterialList"]
    if len(lists)!=1:raise PieceError("Native mesh material list not unique")
    ml=lists[0];children=[blocks[j] for j in ml["children"]]
    limit=children[0]["start"] if children else ml["end"]
    nums=[v for k,v in ts[ml["start"]+1:limit] if k=="number"]
    if len(nums)<2 or any(int(n)!=n or n<0 for n in nums):raise PieceError("Invalid native material index list")
    slots,faces=int(nums[0]),int(nums[1])
    if not 1<=slots<=4096 or len(nums)!=2+faces or any(n>=slots for n in nums[2:]):raise PieceError("Native material index count mismatch")
    result=[]
    for b in children:
        if b["type"]=="Material":result.append(material(b))
        elif b["type"] is None:
            names=[v for k,v in ts[b["start"]+1:b["end"]] if k=="name"]
            defs=material_defs.get(names[0],[]) if len(names)==1 else []
            if len(defs)!=1:raise PieceError("Unresolved native material reference")
            result.append(material(defs[0]))
        else:raise PieceError("Unexpected native material declaration")
    if len(result)!=slots:raise PieceError("Native material declaration count mismatch")
    return result

def basename(s):
    return PurePosixPath(s.replace("\\","/")).name.casefold() if s else ""

def primitive_slots(model,meshidx,slots):
    """Only exact unique declared material name / texture evidence. Fail closed."""
    mapped={}
    for i,p in enumerate(model["meshes"][meshidx]["primitives"]):
        if "material" not in p:raise PieceError("Primitive has no material")
        m=model["materials"][p["material"]]
        tex=m.get("pbrMetallicRoughness",{}).get("baseColorTexture")
        uri=None
        if tex:
            img=model["images"][model["textures"][tex["index"]]["source"]]
            uri=img.get("uri")
        name_hits={j for j,s in enumerate(slots) if s["name"] and s["name"]==m.get("name")}
        tex_hits={j for j,s in enumerate(slots) if uri and basename(s["texture"])==basename(uri)}
        if name_hits and tex_hits:
            hits=name_hits&tex_hits
        else:hits=name_hits or tex_hits
        if len(hits)!=1:raise PieceError("Cannot prove native slot for primitive %d"%i)
        mapped[i]=next(iter(hits))
    return mapped
