"""Strict structural audit of skinned GLB assets before Godot import.

RAN uses D3DX skin info bone names and offset matrices (DxSkinMeshLoad9.cpp).
This validates exported skin data, not native-to-export numerical equivalence.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import struct


class SkinError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise SkinError(message)


def at(items, index):
    require(type(index) is int and 0 <= index < len(items), "Invalid array reference")
    return items[index]


def inspect(raw):
    require(20 <= len(raw) <= 512 * 1024 * 1024, "Invalid GLB size")
    require(struct.unpack_from('<4sII', raw) == (b'glTF', 2, len(raw)), "Invalid GLB header")
    chunks = []
    pos = 12
    while pos < len(raw):
        require(pos + 8 <= len(raw), "Truncated chunk header")
        length, kind = struct.unpack_from('<I4s', raw, pos)
        pos += 8
        require(length % 4 == 0 and pos + length <= len(raw), "Invalid chunk bounds")
        chunks.append((kind, raw[pos:pos + length]))
        pos += length
    require([c[0] for c in chunks] == [b'JSON', b'BIN\0'], "Expected JSON and BIN chunks")
    model = json.loads(chunks[0][1])
    binary = chunks[1][1]
    buffers = model.get('buffers', [])
    require(len(buffers) == 1 and 'uri' not in buffers[0], "External or multiple buffers")
    size = buffers[0]['byteLength']
    require(type(size) is int and 0 <= size <= len(binary) <= size + 3, "Invalid buffer size")

    def accessor(index, kind, components, normalized=False):
        a = at(model.get('accessors', []), index)
        require(a['type'] == kind and a['componentType'] in components and 'sparse' not in a, "Unsupported accessor")
        require(bool(a.get('normalized', False)) == normalized, "Unexpected normalization")
        v = at(model.get('bufferViews', []), a['bufferView'])
        require(v['buffer'] == 0, "Invalid buffer reference")
        code = {5121: 'B', 5123: 'H', 5125: 'I', 5126: 'f'}[a['componentType']]
        n = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[kind]
        fmt = struct.Struct('<' + code * n)
        stride = v.get('byteStride', fmt.size)
        start = v.get('byteOffset', 0)
        offset = a.get('byteOffset', 0)
        count = a['count']
        require(all(type(x) is int for x in (stride, start, offset, count, v['byteLength'])), "Noninteger accessor range")
        require(0 < count <= 10_000_000 and stride >= fmt.size and start >= 0 and offset >= 0, "Invalid accessor range")
        require(start + v['byteLength'] <= size and offset + (count - 1) * stride + fmt.size <= v['byteLength'], "Accessor exceeds buffer view")
        require((start + offset) % struct.calcsize(code) == 0 and stride % struct.calcsize(code) == 0, "Unaligned accessor")
        for i in range(count):
            values = fmt.unpack_from(binary, start + offset + i * stride)
            require(all(math.isfinite(x) for x in values), "Nonfinite accessor")
            if normalized:
                values = tuple(x / (255 if code == 'B' else 65535) for x in values)
            yield values

    nodes = model.get('nodes', [])
    skins = model.get('skins', [])
    meshes = model.get('meshes', [])
    parents = {}
    for i, node in enumerate(nodes):
        for child in node.get('children', []):
            at(nodes, child)
            require(child not in parents, "Node has multiple parents")
            parents[child] = i
    for i in range(len(nodes)):
        seen = set()
        while i in parents:
            require(i not in seen, "Node cycle")
            seen.add(i)
            i = parents[i]
    results = []
    for node in nodes:
        if 'skin' not in node:
            continue
        skin = at(skins, node['skin'])
        joints = skin['joints']
        require(joints and len(joints) == len(set(joints)), "Missing or duplicate joints")
        names = [at(nodes, j).get('name', '') for j in joints]
        require(all(names) and len(names) == len(set(names)), "Missing or duplicate joint names")
        matrices = list(accessor(skin['inverseBindMatrices'], 'MAT4', {5126}))
        require(len(matrices) == len(joints), "Inverse bind count mismatch")
        for m in matrices:
            det = m[0]*(m[5]*m[10]-m[6]*m[9])-m[4]*(m[1]*m[10]-m[2]*m[9])+m[8]*(m[1]*m[6]-m[2]*m[5])
            require(abs(det) > 1e-12 and max(abs(m[i]) for i in (3,7,11)) < 1e-5 and abs(m[15]-1) < 1e-5, "Singular or nonaffine inverse bind")
        mesh = at(meshes, node['mesh'])
        vertex_count = 0
        for part in mesh['primitives']:
            attrs = part['attributes']
            positions = list(accessor(attrs['POSITION'], 'VEC3', {5126}))
            require('JOINTS_0' in attrs and 'WEIGHTS_0' in attrs, "Missing skin attributes")
            require(not any(k.startswith(('JOINTS_', 'WEIGHTS_')) and k not in ('JOINTS_0','JOINTS_1','WEIGHTS_0','WEIGHTS_1') for k in attrs), "Unsupported influence set")
            sets = []
            for suffix in ('0', '1'):
                ji, wi = attrs.get('JOINTS_' + suffix), attrs.get('WEIGHTS_' + suffix)
                require((ji is None) == (wi is None), "Incomplete influence set")
                if ji is None:
                    continue
                w = at(model['accessors'], wi)
                sets.append((list(accessor(ji, 'VEC4', {5121,5123})), list(accessor(wi, 'VEC4', {5126} if w['componentType'] == 5126 else {5121,5123}, w['componentType'] != 5126))))
            require(all(len(j) == len(w) == len(positions) for j,w in sets), "Skin vertex count mismatch")
            for i in range(len(positions)):
                influences = [(j,w) for js,ws in sets for j,w in zip(js[i],ws[i])]
                require(all(0 <= j < len(joints) and 0 <= w <= 1 for j,w in influences), "Invalid joint index or weight")
                require(abs(sum(w for _,w in influences)-1) <= 0.01, "Weights do not sum to one")
            require(part.get('mode',4) == 4, "Nontriangle primitive")
            if 'indices' in part:
                indices = list(accessor(part['indices'], 'SCALAR', {5121,5123,5125}))
                require(len(indices)%3 == 0 and all(i[0] < len(positions) for i in indices), "Invalid triangle index")
            else:
                require(len(positions)%3 == 0, "Invalid nonindexed triangles")
            vertex_count += len(positions)
        require(vertex_count > 0, "Empty skinned mesh")
        results.append({'name': node.get('name'), 'joint_names': names, 'vertices': vertex_count, 'inverse_bind_count': len(matrices)})
    require(results, "No bound skinned mesh")
    return {'status': 'SKIN_STRUCTURE_VERIFIED_PARITY_UNVERIFIED', 'sha256': hashlib.sha256(raw).hexdigest(), 'skinned_meshes': results, 'original_parity_verified': False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('glb', type=Path)
    p.add_argument('--report', type=Path)
    args = p.parse_args()
    try:
        result = inspect(args.glb.read_bytes())
    except (ValueError, KeyError, TypeError, IndexError, OSError, struct.error) as exc:
        p.exit(2, 'SKIN_BLOCKED: ' + str(exc) + '\n')
    report = json.dumps(result, indent=2) + '\n'
    if args.report:
        args.report.write_text(report, encoding='utf-8')
    print(report, end='')


if __name__ == '__main__':
    main()
