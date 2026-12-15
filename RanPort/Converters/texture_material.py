"""Native MTF texture decode, PNG staging, source alpha semantics and GLB override.

Native CMemoryTexture: version 0x100, length, image type; add 8 then XOR 0x32.
The preview uses an explicit primitive-to-CPS-slot map. Never infer reordered
Assimp slots from list order. DDS top level only; original compressed mip chain
remains in the original file. Z bias and D3D blend rules are provenance, not parity.
"""
from pathlib import Path
import hashlib
import io
import json
import struct


class TextureError(ValueError):
    pass


def unpack_image(raw,suffix):
    suffix=suffix.casefold()
    if suffix==".mtf":
        if len(raw)<12:
            raise TextureError("Truncated MTF")
        ver,n,kind=struct.unpack_from("<III",raw)
        if ver!=0x100 or n!=len(raw)-12 or kind not in (0,1,2):
            raise TextureError("Invalid MTF header")
        suffix=(".dds",".tga",".bmp")[kind]
        raw=raw[12:].translate(bytes(((x+8)&255)^0x32 for x in range(256)))
    if suffix==".dds" and (len(raw)<128 or raw[:4]!=b"DDS " or struct.unpack_from("<I",raw,4)[0]!=124):
        # Some DDS-named assets (also inside MTF) contain other image types.
        # Accept only explicit signatures or structurally valid TGA candidates.
        if raw.startswith(b"\x89PNG\r\n\x1a\n"):
            suffix=".png"
        elif raw.startswith(b"\xff\xd8\xff"):
            suffix=".jpg"
        elif raw.startswith(b"BM"):
            suffix=".bmp"
        elif (len(raw)>=18 and raw[1] in (0,1) and raw[2] in (1,2,3,9,10,11)
              and raw[16] in (8,16,24,32) and all(struct.unpack_from("<HH",raw,12))):
            suffix=".tga"
        else:
            raise TextureError("Invalid DDS header")
    if suffix==".bmp" and raw[:2]!=b"BM":
        raise TextureError("Invalid BMP header")
    if suffix not in (".dds",".bmp",".tga",".png",".jpg",".jpeg"):
        raise TextureError("Unsupported texture type")
    return raw,suffix


def native_alpha(raw,suffix,name):
    if suffix==".dds":
        fourcc=raw[84:88]
        flags=struct.unpack_from("<I",raw,80)[0]
        if fourcc==b"DXT1":
            return "MASK" if any(x in name.casefold() for x in ("_a.","_a1.","_a2.")) else "OPAQUE"
        if fourcc in (b"DXT2",b"DXT4",b"DXT5"):
            return "BLEND"
        if fourcc==b"DXT3" or flags&3:
            return "MASK"
        if fourcc in (b"\0\0\0\0",):
            return "OPAQUE"
    return "UNKNOWN"


def stage_texture(path,out,*,original_name=None):
    from PIL import Image
    path,out=Path(path),Path(out)
    if path.stat().st_size>128*1024*1024:
        raise TextureError("Oversized texture")
    original=path.read_bytes()
    name=original_name or path.name
    raw,suffix=unpack_image(original,Path(name).suffix)
    premultiplied = suffix==".dds" and raw[84:88] in (b"DXT2",b"DXT4")
    surface = raw
    if premultiplied:
        # DXT2/4 use DXT3/5 block layout but store premultiplied RGB.
        layout = b"DXT3" if raw[84:88]==b"DXT2" else b"DXT5"
        surface = raw[:84] + layout + raw[88:]
    with Image.open(io.BytesIO(surface)) as image:
        if suffix==".tga" and image.format!="TGA":
            raise TextureError("TGA payload could not be confirmed")
        if image.width*image.height>16777216:
            raise TextureError("Texture pixel budget exceeded")
        rgba=image.convert("RGBA")
        if premultiplied:
            rgba=Image.frombytes("RGBa",rgba.size,rgba.tobytes()).convert("RGBA")
        stream=io.BytesIO()
        rgba.save(stream,format="PNG")
        png=stream.getvalue()
        size=list(rgba.size)
        extrema=rgba.getchannel("A").getextrema()
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("xb") as f:
        f.write(png)
    mode=native_alpha(raw,suffix,name)
    return {"source":path.as_posix(),"source_sha256":hashlib.sha256(original).hexdigest(),"decoded_sha256":hashlib.sha256(raw).hexdigest(),"png_sha256":hashlib.sha256(png).hexdigest(),"png":out.as_posix(),"dimensions":size,"payload_type":suffix,"unpremultiplied":premultiplied,"alpha_range":extrema,"native_alpha_mode":mode,"status":"TEXTURE_PNG_PREVIEW","original_parity_verified":False}


def resolve_texture(runtime,ref):
    runtime=Path(runtime)
    ref=ref.replace("\\","/")
    parts=ref.split("/")
    if not ref or any(p in ("",".","..") for p in parts) or ":" in ref:
        raise TextureError("Unsafe texture reference")
    candidates=[]
    for root in (runtime/"textures",runtime/"data"/"textures"):
        for p in root.rglob("*"):
            if p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root.resolve()):
                relative=p.relative_to(root).as_posix().casefold()
                if relative==ref.casefold() or (len(parts)==1 and p.name.casefold()==ref.casefold()):
                    candidates.append(p)
    if not candidates and Path(ref).suffix.casefold()!=".mtf":
        return resolve_texture(runtime,str(Path(ref).with_suffix(".mtf")))
    if len(candidates)!=1:
        raise TextureError("Missing or ambiguous texture: "+ref)
    return candidates[0]


def read_glb(raw):
    if len(raw)<20 or struct.unpack_from("<4sII",raw)!=(b"glTF",2,len(raw)):
        raise TextureError("Invalid GLB")
    p=12
    chunks=[]
    while p<len(raw):
        if p+8>len(raw):
            raise TextureError("Truncated GLB")
        n,k=struct.unpack_from("<I4s",raw,p); p+=8
        if n%4 or p+n>len(raw):
            raise TextureError("Invalid GLB chunk")
        chunks.append((k,raw[p:p+n]));p+=n
    if [x[0] for x in chunks]!=[b"JSON",b"BIN\0"]:
        raise TextureError("Expected embedded GLB buffer")
    model=json.loads(chunks[0][1])
    if len(model.get("buffers",[]))!=1 or "uri" in model["buffers"][0]:
        raise TextureError("Unsupported external buffer")
    return model,bytearray(chunks[1][1])


def glb_bytes(model,binary):
    while len(binary)%4: binary.append(0)
    model["buffers"]=[{"byteLength":len(binary)}]
    js=json.dumps(model,separators=(",",":"),allow_nan=False).encode()
    js+=b" "*((-len(js))%4)
    body=struct.pack("<I4s",len(js),b"JSON")+js+struct.pack("<I4s",len(binary),b"BIN\0")+binary
    return struct.pack("<4sII",b"glTF",2,len(body)+12)+body


def embed_override(model,binary,mesh_index,primitive_index,png,record):
    if not png.startswith(b"\x89PNG\r\n\x1a\n") or hashlib.sha256(png).hexdigest()!=record["png_sha256"]:
        raise TextureError("Invalid PNG or mismatched provenance")
    if record["native_alpha_mode"] not in ("OPAQUE","MASK","BLEND"):
        raise TextureError("Unresolved native alpha mode")
    primitive=model["meshes"][mesh_index]["primitives"][primitive_index]
    if "TEXCOORD_0" not in primitive["attributes"]:
        raise TextureError("Missing UV0")
    while len(binary)%4: binary.append(0)
    views=model.setdefault("bufferViews",[])
    view=len(views)
    views.append({"buffer":0,"byteOffset":len(binary),"byteLength":len(png)})
    binary.extend(png)
    images=model.setdefault("images",[])
    image=len(images);images.append({"bufferView":view,"mimeType":"image/png"})
    textures=model.setdefault("textures",[])
    texture=len(textures);textures.append({"source":image})
    materials=model.setdefault("materials",[])
    # Clone instead of modifying a material shared by unrelated pieces.
    m={"name":"CPS_override_"+str(len(materials)),"pbrMetallicRoughness":{"baseColorTexture":{"index":texture},"metallicFactor":0.0,"roughnessFactor":1.0},"alphaMode":record["native_alpha_mode"],"extras":{"source_sha256":record["source_sha256"],"original_parity_verified":False,"legacy_zbias":record.get("zbias_native")}}
    if m["alphaMode"]=="MASK": m["alphaCutoff"]=0.5
    primitive["material"]=len(materials);materials.append(m)
