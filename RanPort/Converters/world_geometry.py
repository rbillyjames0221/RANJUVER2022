"""Convert WLD0 static geometry to self-contained glTF 2 binary previews.

Original DxStaticMesh.cpp and NsOCTreeSaveLoad.cpp define nested size blocks.
DxCommon/Collision.cpp defines the additional collision tree. Only referenced
faces feed the generated collider. Lighting curves and texture effects remain open.
"""
import hashlib
import io
import math
from pathlib import Path
import struct
from RanPort.Converters.character_config import Reader
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.texture_material import glb_bytes, unpack_image


def block(c,limit=512*1024*1024):
    return Reader(c.take(c.count(limit)))


def layout(fvf):
    # Legacy static XYZ, optional normal, diffuse/specular, up to two float2 UVs.
    if fvf&0x400e!=2 or fvf&~0x0ff2:
        raise PieceError("Unsupported static FVF %x"%fvf)
    count=(fvf>>8)&15
    if count not in (1,2):
        raise PieceError("Unsupported UV count")
    return 12+(12 if fvf&0x10 else 0)+(4 if fvf&0x40 else 0)+(4 if fvf&0x80 else 0)+8*count


def collision_tree(reader, face_count):
    """Read DxAABBNode::LoadFile preorder. Face IDs are local to this mesh."""
    start = reader.pos
    faces = []
    nodes = 0

    def visit(depth):
        nonlocal nodes
        if depth > 96 or nodes >= 4_000_000:
            raise PieceError("Collision tree limit")
        nodes += 1
        bounds = reader.floats(6)
        if any(bounds[i] < bounds[i + 3] for i in range(3)):
            raise PieceError("Inverted collision bounds")
        face = reader.u32()
        if face != 0xffffffff:
            if face >= face_count:
                raise PieceError("Collision face outside mesh")
            faces.append(face)
        for _ in range(2):
            if reader.flag():
                visit(depth + 1)

    visit(0)
    return sorted(set(faces)), nodes, reader.pos - start


def collision_blob(meshes):
    """Little endian XYZ triangle soup in the reflected coordinate system."""
    result = bytearray(b"RCOL" + struct.pack("<II", 1, 0))
    for m in meshes:
        for face in m.get("collision_faces", ()):
            for index in m["indices"][face * 3:face * 3 + 3]:
                result.extend(struct.pack("<3f", *m["positions"][index]))
    struct.pack_into("<I", result, 8, (len(result) - 12) // 36)
    return bytes(result)


def octree(c,meshes,meta,depth=0):
    if depth>64:
        raise PieceError("Octree depth exceeded")
    if not c.flag():return
    meta["tree_nodes"]+=1
    if meta["tree_nodes"]>100000:
        raise PieceError("Octree node limit")
    c.floats(6)
    b=block(c)
    mesh = None
    if b.flag():
        version=b.u32()
        if version<0x10000:
            fvf=version;land=None
            n,f=b.count(65536),b.count(4000000)
        elif version in (0x10000,0x10001):
            fvf=b.u32();n,f=b.count(65536),b.count(4000000);land=b.u32()
            if land not in (0,1,2):raise PieceError("Unknown land type")
        else:raise PieceError("Unsupported object octree version %x"%version)
        stride=layout(fvf)
        vertices=Reader(b.take(n*stride))
        indices=list(struct.unpack(f"<{f*3}H",b.take(f*6)))
        if not n or not f or any(x>=n for x in indices):
            raise PieceError("Invalid native triangle data")
        if land==0:
            b.take(16*n)
            meta["daynight_blocks"]+=1
        positions=[];normals=[];colors=[];uv=[];uv2=[];invalid_uvs=[]
        referenced = set(indices)
        for vertex_index in range(n):
            x,y,z=vertices.floats(3);positions.append((x,y,-z))
            if fvf&0x10:
                x,y,z=vertices.floats(3);normals.append((x,y,-z))
            if fvf&0x40:
                v=vertices.u32();colors.append(((v>>16&255)/255,(v>>8&255)/255,(v&255)/255,(v>>24&255)/255))
            if fvf&0x80:vertices.u32()
            # Some native solid-color surfaces carry uninitialized UV bits.
            # Preserve those exact bits now. Material/image evidence decides
            # whether export may use canonical UVs; geometry remains strict.
            for channel, target in ((0, uv), (1, uv2)):
                if channel == 1 and ((fvf >> 8) & 15) != 2:
                    continue
                raw_uv = vertices.take(8)
                values = struct.unpack("<2f", raw_uv)
                target.append(values)
                if not all(math.isfinite(value) for value in values):
                    invalid_uvs.append({"vertex": vertex_index, "channel": channel,
                        "raw_u32": list(struct.unpack("<2I", raw_uv)), "raw_hex": raw_uv.hex(),
                        "referenced": vertex_index in referenced})
        for k in range(0,len(indices),3):
            indices[k+1],indices[k+2]=indices[k+2],indices[k+1]
        mesh = dict(positions=positions,normals=normals,colors=colors,uv=uv,uv2=uv2,indices=indices,invalid_uvs=invalid_uvs)
        meshes.append(mesh)
    if b.pos < len(b.data) and b.flag():
        if mesh is None:
            raise PieceError("Collision tree without mesh")
        faces, nodes, _ = collision_tree(b, len(mesh["indices"]) // 3)
        mesh["collision_faces"] = faces
        meta["collision_nodes"] += nodes
        meta["collision_triangles"] += len(faces)
    if b.pos<len(b.data):
        meta["unconverted_node_tail_bytes"]+=len(b.data)-b.pos
    octree(c,meshes,meta,depth+1);octree(c,meshes,meta,depth+1)


def decode_wld0(raw,cipher=None,*,defer_uv_validation=False):
    if len(raw)<164 or raw[:128].split(b"\0",1)[0]!=b"default":
        raise PieceError("Missing WLD0 serial header")
    ver,size=struct.unpack_from("<II",raw,132)
    if ver not in (0x100,0x101,0x102,0x103,0x104,0x200) or size!=24:
        raise PieceError("Unsupported WLD0 header")
    bounds=Reader(raw[140:164]).floats(6)
    payload=raw[164:]
    if ver==0x200:
        if cipher is None:
            from RanPort.Converters.bytecrypt import OriginalByteCrypt
            cipher=OriginalByteCrypt()
        payload=cipher.decode("WLD",payload)
    c=Reader(payload)
    modes=["opaque","mask","blend"] if ver<=0x101 else (["opaque","mask","blend","blend01","blend02"] if ver==0x102 else ["opaque","blend","blend01","blend02","mask"])
    report={"version":ver,"source_sha256":hashlib.sha256(raw).hexdigest(),"bounds_native":bounds,"tree_nodes":0,"collision_nodes":0,"collision_triangles":0,"daynight_blocks":0,"unconverted_node_tail_bytes":0,"materials":[],"blocked":[],"original_parity_verified":False}
    result=[]
    for mode in modes:
        for _ in range(c.count(20000)):
            key=c.text()
            if ver==0x104:c.u32()
            meshver=c.u32();meta=block(c,16*1024*1024)
            if meshver not in (0x100,0x101,0x102,0x103,0x104):
                raise PieceError("Unsupported texture mesh version %x"%meshver)
            if meshver==0x100:
                flags,tex=0,meta.text()
            elif meshver==0x101:
                flags,tex=meta.u32(),meta.text()
            else:
                tex,flags=meta.text(),meta.u32()
            if meshver in (0x103,0x104):meta.flag()
            effects=0 if meshver==0x100 else meta.count(10000)
            record={"map_key":key,"texture":tex,"flags":flags,"mode":mode,"texture_effects":effects,"effect_tail_sha256":hashlib.sha256(meta.data[meta.pos:]).hexdigest()}
            report["materials"].append(record)
            if c.flag():
                typ=c.u32() if meshver==0x104 else 0
                aabbver=c.u32();aabb=block(c)
                if typ!=0 or aabbver!=0x100:
                    report["blocked"].append({"texture":tex,"reason":"Unknown lightmap/AABB subtype","bytes":len(aabb.data)})
                    continue
                aabb.floats(6)
                if aabb.flag():
                    meshes=[]
                    octree(aabb,meshes,report)
                    for mesh in meshes:
                        mesh["material"]=len(report["materials"])-1
                        result.append(mesh)
                if aabb.pos!=len(aabb.data):
                    report["blocked"].append({"texture":tex,"reason":"Trailing AABB data","bytes":len(aabb.data)-aabb.pos})
    if c.pos!=len(payload):
        report["blocked"].append({"reason":"Trailing WLD0 data","bytes":len(payload)-c.pos})
    report.update(meshes=len(result),vertices=sum(len(m["positions"]) for m in result),triangles=sum(len(m["indices"])//3 for m in result),status="WLD0_STATIC_GEOMETRY_PREVIEW")
    report["invalid_uvs"] = [dict(issue, mesh=mesh_index, material=mesh["material"],
                                  texture=report["materials"][mesh["material"]]["texture"])
                            for mesh_index, mesh in enumerate(result) for issue in mesh["invalid_uvs"]]
    report["invalid_uv_count"] = len(report["invalid_uvs"])
    report["referenced_invalid_uv_count"] = sum(issue["referenced"] for issue in report["invalid_uvs"])
    report["uv_validation_deferred"] = bool(defer_uv_validation and report["invalid_uvs"])
    if not defer_uv_validation:
        for issue in report["invalid_uvs"]:
            if issue["texture"]:
                raise PieceError("Nonfinite UV on textured material %d (%s); verified uniform RGBA image required" % (issue["material"], issue["texture"]))
    return result,report


def inspect_wld0_materials(raw,cipher=None):
    """Inspect dependencies without exporting or authorizing invalid UV data."""
    _meshes, report = decode_wld0(raw, cipher, defer_uv_validation=True)
    report["status"] = "WLD0_DEPENDENCIES_INSPECTED"
    return report


def _uniform_texture_evidence(record):
    """Prove uniform RGBA from hydrated source AND its staged PNG, not a name.

    The source hash, PNG hash, dimensions and decoded RGBA must agree. This
    prevents an asserted color or an unrelated replacement PNG from licensing
    a repair. Called only for materials that actually need UV canonicalization.
    """
    from PIL import Image
    required = ("source", "source_sha256", "png", "png_sha256")
    if not isinstance(record, dict) or any(key not in record for key in required):
        raise PieceError("Missing original-image evidence for nonfinite textured UV")
    source, staged = Path(record["source"]), Path(record["png"])
    if source.stat().st_size > 128 * 1024 * 1024 or staged.stat().st_size > 128 * 1024 * 1024:
        raise PieceError("Uniform-texture evidence exceeds file budget")
    original, png = source.read_bytes(), staged.read_bytes()
    source_sha = hashlib.sha256(original).hexdigest()
    png_sha = hashlib.sha256(png).hexdigest()
    if source_sha != record["source_sha256"] or png_sha != record["png_sha256"]:
        raise PieceError("Uniform-texture evidence SHA256 mismatch")
    raw, suffix = unpack_image(original, source.suffix)
    premultiplied = suffix == ".dds" and raw[84:88] in (b"DXT2", b"DXT4")
    if premultiplied:
        raw = raw[:84] + (b"DXT3" if raw[84:88] == b"DXT2" else b"DXT5") + raw[88:]
    with Image.open(io.BytesIO(raw)) as image:
        if image.width * image.height > 16777216:
            raise PieceError("Uniform texture exceeds pixel budget")
        rgba = image.convert("RGBA")
        if premultiplied:
            rgba = Image.frombytes("RGBa", rgba.size, rgba.tobytes()).convert("RGBA")
        extrema = rgba.getextrema()
        if any(low != high for low, high in extrema):
            raise PieceError("Nonfinite UV belongs to a nonuniform RGBA texture")
        dimensions = list(rgba.size)
        pixel_sha = hashlib.sha256(rgba.tobytes()).hexdigest()
        color = [low for low, _high in extrema]
    with Image.open(io.BytesIO(png)) as image:
        if image.format != "PNG" or list(image.size) != dimensions:
            raise PieceError("Staged uniform texture format/dimensions mismatch")
        if hashlib.sha256(image.convert("RGBA").tobytes()).hexdigest() != pixel_sha:
            raise PieceError("Staged PNG differs from original decoded RGBA")
    return {"source": source.as_posix(), "source_sha256": source_sha, "png_sha256": png_sha,
            "decoded_rgba_sha256": pixel_sha, "dimensions": dimensions,
            "rgba": color, "all_rgba_pixels_equal": True}


def _validated_uv_arrays(meshes, report, texture_records):
    """Return export-only arrays; leave original coordinates/bit evidence intact."""
    repaired, evidence, arrays = [], {}, []
    for mesh_index, mesh in enumerate(meshes):
        material_index = mesh["material"]
        material = report["materials"][material_index]
        originals = {(row["channel"], row["vertex"]): row for row in mesh.get("invalid_uvs", [])}
        mesh_arrays = {}
        for channel, key in enumerate(("uv", "uv2")):
            rows = list(mesh[key])
            for vertex_index, values in enumerate(rows):
                if all(math.isfinite(value) for value in values):
                    continue
                if material["texture"]:
                    if material_index not in evidence:
                        if material_index not in texture_records:
                            raise PieceError("Nonfinite UV on textured material %d (%s); verified uniform RGBA image required" % (material_index, material["texture"]))
                        evidence[material_index] = _uniform_texture_evidence(texture_records[material_index])
                    reason = "verified_uniform_rgba_texture"
                else:
                    reason = "untextured_material"
                original = originals.get((channel, vertex_index))
                if original is None:
                    # Non-native callers still cannot emit invalid GLB floats.
                    raw = struct.pack("<2f", *values)
                    original = {"channel": channel, "vertex": vertex_index,
                                "raw_hex": raw.hex(), "raw_u32": list(struct.unpack("<2I", raw)),
                                "referenced": vertex_index in mesh["indices"]}
                repaired.append(dict(original, mesh=mesh_index, material=material_index,
                                     texture=material["texture"], reason=reason, canonical_uv=[0.0, 0.0]))
                rows[vertex_index] = (0.0, 0.0)
            mesh_arrays[key] = rows
        arrays.append(mesh_arrays)
    report["uv_repairs"] = repaired
    report["uv_repair_count"] = len(repaired)
    report["uniform_texture_evidence"] = {str(key): value for key, value in evidence.items()}
    report["uv_validation_deferred"] = False
    return arrays


def to_glb(meshes,report,*,texture_records=None):
    if not meshes:raise PieceError("No supported world geometry")
    uv_arrays = _validated_uv_arrays(meshes, report, texture_records or {})
    model={"asset":{"version":"2.0","generator":"RanPort WLD0 preview"},"scene":0,"scenes":[{"nodes":[]}],"nodes":[],"meshes":[],"materials":[],"accessors":[],"bufferViews":[]}
    binary=bytearray()
    def accessor(rows,kind,fmt,component,bounds=False):
        while len(binary)%4:binary.append(0)
        start=len(binary)
        for row in rows:
            binary.extend(struct.pack("<"+fmt,*row))
        model["bufferViews"].append({"buffer":0,"byteOffset":start,"byteLength":len(binary)-start})
        a={"bufferView":len(model["bufferViews"])-1,"componentType":component,"count":len(rows),"type":kind}
        if bounds:
            a.update(min=[min(r[i] for r in rows) for i in range(3)],max=[max(r[i] for r in rows) for i in range(3)])
        model["accessors"].append(a);return len(model["accessors"])-1
    for material in report["materials"]:
        mode=material["mode"]
        model["materials"].append({"name":material["texture"] or material["map_key"],"pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":1.0},"alphaMode":"MASK" if mode=="mask" else "BLEND" if mode.startswith("blend") else "OPAQUE","extras":{"ran_texture":material["texture"],"ran_flags":material["flags"]}})
    for mesh_index,m in enumerate(meshes):
        attrs={"POSITION":accessor(m["positions"],"VEC3","3f",5126,True),"TEXCOORD_0":accessor(uv_arrays[mesh_index]["uv"],"VEC2","2f",5126)}
        for k,name,kind,fmt in [("normals","NORMAL","VEC3","3f"),("colors","COLOR_0","VEC4","4f"),("uv2","TEXCOORD_1","VEC2","2f")]:
            values = uv_arrays[mesh_index][k] if k == "uv2" else m[k]
            if values:attrs[name]=accessor(values,kind,fmt,5126)
        ind=accessor([(x,) for x in m["indices"]],"SCALAR","H",5123)
        idx=len(model["meshes"])
        model["meshes"].append({"primitives":[{"attributes":attrs,"indices":ind,"material":m["material"]}]})
        model["nodes"].append({"mesh":idx,"name":"WorldChunk_%d"%idx});model["scenes"][0]["nodes"].append(idx)
    return glb_bytes(model,binary)
