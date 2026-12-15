"""Decode CHF character composition using DxSkinCharDataSaveLoad.cpp.

Preserve every slot and animation reference, without guessing attachments.
"""
import hashlib
import math
import struct
from pathlib import Path
from RanPort.Converters.skin_piece import Cursor, PieceError


class Reader(Cursor):
    def flag(self):
        v=self.u32()
        if v not in (0,1):
            raise PieceError("Invalid native BOOL")
        return bool(v)

    def count(self,limit=65536):
        v=self.u32()
        if v>limit:
            raise PieceError("Excessive record count")
        return v

    def floats(self,n):
        v=list(struct.unpack("<"+"f"*n,self.take(4*n)))
        if not all(math.isfinite(x) for x in v):
            raise PieceError("Nonfinite native float")
        return v

    def text(self):
        return self.string()["text"]

    def fixed(self,n):
        return self.take(n).split(b"\0",1)[0].decode("cp1252","replace")


def serial(raw, expected, mode=None, cipher=None):
    if len(raw)<136 or raw[:128].split(b"\0",1)[0]!=expected:
        raise PieceError("Missing native serial header")
    fileid,version=struct.unpack_from("<II",raw,128)
    payload=raw[136:]
    if version>=0x200 and mode:
        if cipher is None:
            from RanPort.Converters.bytecrypt import OriginalByteCrypt
            cipher=OriginalByteCrypt()
        payload=cipher.decode(mode,payload)
    return fileid,version,Reader(payload)


def decode_chf(raw,source="",cipher=None):
    fileid,version,c=serial(raw,b"default","CONTAINER",cipher)
    if version not in (0x100,0x101,0x102,0x103,0x104,0x106,0x107,0x108,0x200):
        raise PieceError("Unsupported CHF version %04x"%version)
    out={"source":source,"sha256":hashlib.sha256(raw).hexdigest(),"file_id":fileid,"version":version,"slots":[],"animations":[],"original_parity_verified":False}
    if version in (0x101,0x102,0x103):
        out["scale"]=c.floats(1)[0]
    if version==0x200:
        out["skeleton"]=c.text()
    for slot in range(c.count(4096)):
        ref=c.text() if c.flag() else None
        out["slots"].append({"slot":slot,"reference":ref})
    if version!=0x200:
        out["skeleton"]=c.fixed(260) if version==0x100 else c.text()
    for _ in range(c.count()):
        ref=c.fixed(128) if version==0x100 else c.text()
        out["animations"].append({"reference":ref,"cfg_candidate":str(Path(ref.replace("\\","/")).with_suffix(".cfg")),"bin_candidate":str(Path(ref.replace("\\","/")).with_suffix(".bin"))})
    if version==0x200:
        out["scale"],out["height"],out["radius"]=c.floats(3)
        out["max"],out["min"]=c.floats(3),c.floats(3)
        out["world_object"]=c.flag()
    else:
        _legacy_body(c, version, out)
    tail=c.data[c.pos:]
    out.update(status="CHF_COMPOSITION_DECODED" if not tail else "CHF_PREFIX_DECODED_REMAINDER_BLOCKED",
               tail_bytes=len(tail),tail_sha256=hashlib.sha256(tail).hexdigest(),tail_hex=tail.hex())
    return out


def _legacy_body(c, version, out):
    # DxSkinCharDataSaveLoad.cpp: bExist=false ends this version immediately.
    def bounds():
        if c.flag():
            out["max"], out["min"] = c.floats(3), c.floats(3)
        else:
            out["max"], out["min"] = [7, 20, 7], [-7, 0, -7]

    def world():
        if not c.flag():
            return False
        out["world_object"] = c.flag()
        return True

    if version <= 0x103:
        bounds()
        if version == 0x100 or not world():
            return
    else:
        out["scale"] = c.floats(1)[0]
        if version >= 0x106:
            out["legacy_float"] = c.floats(1)[0]
    if not c.flag():
        return
    out["height"], out["radius"] = c.floats(2)
    if version >= 0x103:
        out["bone_scales"] = []
        for _ in range(c.count(4096)):
            bone = {"scale": c.floats(3)}
            if version <= 0x104:
                bone.update(value1=c.u32(), name=c.fixed(16), value2=c.u32(), value3=c.u32())
            else:
                bone["name"] = c.text()
            out["bone_scales"].append(bone)
    if version >= 0x104:
        bounds()
        if not world():
            return
    out["legacy_final_exists_flag"] = c.flag()
