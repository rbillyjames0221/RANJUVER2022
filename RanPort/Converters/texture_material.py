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


class TextureResolver:
    """One conversion's immutable input-directory index.

    Building this once avoids walking the complete texture corpus for every
    material. Do not reuse it after adding/removing input files. Ambiguous
    basenames remain errors, including duplicates in the two source roots.
    """
    def __init__(self, runtime, *, identical_duplicates=False):
        runtime = Path(runtime)
        self._relative, self._basenames = {}, {}
        self.identical_duplicates = identical_duplicates
        self.equivalent_sources = {}
        self.fallback_sources = {}
        base = runtime.resolve()
        for root in (runtime / "textures", runtime / "data/textures"):
            resolved_root = root.resolve()
            if root.is_symlink() or not resolved_root.is_relative_to(base):
                continue
            for path in root.rglob("*"):
                if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(resolved_root):
                    continue
                record = (path, resolved_root)
                relative = path.relative_to(root).as_posix().casefold()
                self._relative.setdefault(relative, []).append(record)
                self._basenames.setdefault(path.name.casefold(), []).append(record)

    def _candidates(self, reference):
        reference = reference.replace("\\", "/")
        parts = reference.split("/")
        if not reference or any(p in ("", ".", "..") for p in parts) or ":" in reference or "\0" in reference:
            raise TextureError("Unsafe texture reference")
        table = self._basenames if len(parts) == 1 else self._relative
        # TextureContainer::GetTextureFilePath checks the encrypted MTF first.
        packed = str(Path(reference).with_suffix(".mtf"))
        candidates = table.get(packed.casefold(), []) or table.get(reference.casefold(), [])
        if not candidates and "." in reference:
            # CFileFindTree::FindPathNameNoExtension removes the final suffix
            # and searches the filename keys for that literal substring.
            # The native map picks its first match. Retain ambiguity here so
            # a conversion never guesses between different source contents.
            fragment = reference.rsplit(".", 1)[0].casefold()
            if fragment:
                candidates = [record for name in sorted(table) if fragment in name for record in table[name]]
                if candidates:
                    self.fallback_sources[reference] = dict(rule="NATIVE_FILENAME_SUBSTRING_FALLBACK",
                        fragment=fragment, candidates=[path.as_posix() for path, _root in candidates])
        for path, root in candidates:
            if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root):
                raise TextureError("Texture changed or escaped its source root: " + reference)
        return candidates

    def candidates(self, reference):
        """Return safe candidates for explicit content-equivalence verification."""
        return [path for path, _root in self._candidates(reference)]

    def resolve(self, reference):
        candidates = self._candidates(reference)
        if len(candidates) > 1 and self.identical_duplicates:
            from .pipeline import pointer, digest
            fingerprints = []
            for path, root in candidates:
                if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root):
                    raise TextureError("Texture changed or escaped its source root: " + reference)
                metadata = pointer(path)
                if metadata:
                    fingerprint = (metadata.get("oid"), metadata.get("declared_size"))
                    if not fingerprint[0] or not fingerprint[1]:
                        raise TextureError("Malformed duplicate texture pointer")
                else:
                    fingerprint = (digest(path), path.stat().st_size)
                fingerprints.append(fingerprint)
            if len(set(fingerprints)) == 1:
                candidates = sorted(candidates, key=lambda row: row[0].as_posix())
                self.equivalent_sources[reference] = dict(
                    paths=[path.as_posix() for path, _root in candidates],
                    sha256=fingerprints[0][0], bytes=fingerprints[0][1])
                candidates = candidates[:1]
        if len(candidates) != 1:
            raise TextureError("Missing or ambiguous texture: " + reference)
        path, root = candidates[0]
        if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root):
            raise TextureError("Texture changed or escaped its source root: " + reference)
        return path


def resolve_texture(runtime, ref):
    return TextureResolver(runtime).resolve(ref)


def uniform_image_evidence(path, *, original_name=None):
    """Prove the actual source's entire decoded RGBA image is one color."""
    from PIL import Image
    path = Path(path)
    if path.stat().st_size > 128 * 1024 * 1024:
        raise TextureError("Oversized uniform-image candidate")
    original = path.read_bytes()
    raw, suffix = unpack_image(original, Path(original_name or path.name).suffix)
    premultiplied = suffix == ".dds" and raw[84:88] in (b"DXT2", b"DXT4")
    if premultiplied:
        raw = raw[:84] + (b"DXT3" if raw[84:88] == b"DXT2" else b"DXT5") + raw[88:]
    with Image.open(io.BytesIO(raw)) as image:
        if image.width * image.height > 16777216:
            raise TextureError("Uniform-image pixel budget exceeded")
        rgba = image.convert("RGBA")
        if premultiplied:
            rgba = Image.frombytes("RGBa", rgba.size, rgba.tobytes()).convert("RGBA")
        extrema = rgba.getextrema()
        if any(low != high for low, high in extrema):
            raise TextureError("Duplicate texture is not uniform RGBA")
        return dict(source_sha256=hashlib.sha256(original).hexdigest(), bytes=len(original),
                    dimensions=list(rgba.size), rgba=[low for low, _high in extrema],
                    decoded_rgba_sha256=hashlib.sha256(rgba.tobytes()).hexdigest())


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
