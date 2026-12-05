import json
import struct
import unittest
from RanPort.Converters.skin_audit import inspect, SkinError


def fixture(weights=(1.,0.,0.,0.), joint=0, singular=False, cycle=False):
    binary = bytearray()
    views, accessors = [], []
    def add(fmt, rows, kind, component):
        offset = len(binary)
        for row in rows:
            binary.extend(struct.pack('<'+fmt,*row))
        views.append(dict(buffer=0, byteOffset=offset, byteLength=len(binary)-offset))
        accessors.append(dict(bufferView=len(views)-1, componentType=component, count=len(rows), type=kind))
        return len(accessors)-1
    pos = add('3f', [(0,0,0),(1,0,0),(0,1,0)], 'VEC3',5126)
    j = add('4H', [(joint,0,0,0)]*3,'VEC4',5123)
    w = add('4f', [weights]*3,'VEC4',5126)
    m = add('16f', [(0 if singular else 1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1)],'MAT4',5126)
    model = dict(asset={'version':'2.0'}, buffers=[{'byteLength':len(binary)}], bufferViews=views, accessors=accessors,
                 nodes=[{'name':'root','children':[0]} if cycle else {'name':'root'}, {'name':'mesh','mesh':0,'skin':0}],
                 skins=[{'joints':[0],'inverseBindMatrices':m}], meshes=[{'primitives':[{'attributes':{'POSITION':pos,'JOINTS_0':j,'WEIGHTS_0':w}}]}])
    data = json.dumps(model).encode(); data += b' '*((-len(data))%4)
    binary.extend(b'\0'*((-len(binary))%4))
    body = struct.pack('<I4s',len(data),b'JSON')+data+struct.pack('<I4s',len(binary),b'BIN\0')+binary
    return struct.pack('<4sII',b'glTF',2,len(body)+12)+body


class SkinAuditTests(unittest.TestCase):
    def test_valid(self):
        r=inspect(fixture()); self.assertEqual(r['skinned_meshes'][0]['vertices'],3); self.assertFalse(r['original_parity_verified'])
    def test_invalid_weight_sum(self):
        with self.assertRaisesRegex(SkinError,'sum'): inspect(fixture(weights=(.5,0,0,0)))
    def test_invalid_joint(self):
        with self.assertRaisesRegex(SkinError,'joint index'): inspect(fixture(joint=1))
    def test_singular_bind(self):
        with self.assertRaisesRegex(SkinError,'Singular'): inspect(fixture(singular=True))
    def test_cycle(self):
        with self.assertRaisesRegex(SkinError,'cycle'): inspect(fixture(cycle=True))
    def test_truncated(self):
        with self.assertRaises(SkinError): inspect(fixture()[:-2])
    def test_nonfinite_weight(self):
        with self.assertRaisesRegex(SkinError,'Nonfinite'): inspect(fixture(weights=(float('nan'),0,0,0)))


if __name__=='__main__': unittest.main()
