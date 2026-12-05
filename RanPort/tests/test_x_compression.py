import struct,unittest,zlib
from RanPort.Converters.x_compression import decompress_x
from RanPort.Converters.x_skeleton import decode_rig

def compress(raw,include_magic=False):
    out=bytearray(raw[:8]+b"tzip"+raw[12:16]+struct.pack("<I",len(raw)))
    prior=b""
    for pos in range(16,len(raw),32768):
        data=raw[pos:pos+32768]
        z=zlib.compressobj(wbits=-15,zdict=prior) if prior else zlib.compressobj(wbits=-15)
        payload=z.compress(data)+z.flush()
        out.extend(struct.pack("<HH2s",len(data),len(payload)+(2 if include_magic else 0),b"CK")+payload)
        prior=data
    return bytes(out)

class CompressionTests(unittest.TestCase):
    def test_multiple_dictionary_blocks(self):
        raw=b"xof 0303txt 0032"+b"abcd"*20000
        for include in (False,True):
            self.assertEqual(decompress_x(compress(raw,include)),raw)
    def test_output_limit(self):
        raw=b"xof 0303txt 0032"+b"z"*1000
        with self.assertRaises(ValueError):decompress_x(compress(raw),100)
    def test_truncation(self):
        raw=b"xof 0303txt 0032"+b"z"*1000
        with self.assertRaises(ValueError):decompress_x(compress(raw)[:-2])
    def test_rig(self):
        raw=b"xof 0303txt 0032\nFrame Bone {}"
        rig=decode_rig(compress(raw),source="test")
        self.assertEqual(rig["frame_count"],1)
        self.assertEqual(rig["encoding"],"tzip")
