"""Source-aligned EFF_PROPGROUP root decoder (no fabricated child nodes)."""
import hashlib
from RanPort.Converters.character_config import serial, Reader
from RanPort.Converters.skin_piece import PieceError

TYPES={2:"particle",3:"ground",4:"mesh",5:"sequence",6:"decal",7:"camera",8:"blur",9:"lightning",16:"move_rotate",17:"skin_mesh",18:"wave",19:"point_light",20:"move_target"}


def decode_egp(raw,source="",cipher=None):
    fid,ver,c=serial(raw,b"EFF_PROPGROUP","EGP",cipher)
    if fid>2 or ver not in (*range(0x100,0x107),0x200):
        raise PieceError("Unsupported EGP version")
    out={"source":source,"sha256":hashlib.sha256(raw).hexdigest(),"version":ver,"flags":c.u32(),"original_parity_verified":False}
    if ver>=0x106:
        out["local"],out["min"],out["max"]=c.floats(3),c.floats(3),c.floats(3)
    else:
        out["max"],out["min"]=c.floats(3),c.floats(3)
        out["local"]=c.floats(3) if ver>=0x102 else [0,0,0]
    if c.flag():
        kind,version,size=c.u32(),c.u32(),c.count(16*1024*1024)
        block=c.take(size)
        node={"type":kind,"type_name":TYPES.get(kind,"unknown"),"version":version,"property_bytes":size,"property_sha256":hashlib.sha256(block).hexdigest(),"property_hex":block.hex()}
        if kind==19 and version==0x101 and size==144:
            p=Reader(block)
            node["matrix"]=p.floats(16)
            node["move"]=p.flag()
            node["begin"],node["lifetime"]=p.floats(2)
            node["flags"]=p.u32()
            node["power_rates"]=p.floats(2);node["power"]=p.floats(4)
            node["scale_rates"]=p.floats(2);node["scale"]=p.floats(4)
            node["color"]=p.floats(4)
            node["preview_supported"]=True
        # Particle v107 property is an all-4-byte x86 structure plus three 256-byte strings.
        if kind==2 and version==0x107 and size==1096:
            p=Reader(block)
            node["matrix"]=p.floats(16);node["move"]=p.flag()
            node["begin"],node["lifetime"]=p.floats(2)
            node["velocity"]=p.floats(3);node["gravity_start"]=p.floats(3);node["gravity_end"]=p.floats(3)
            node["play_time"]=p.floats(2);node["sleep_time"]=p.floats(2)
            node["flags"],node["dummy"],node["center"]=p.u32(),p.u32(),p.u32()
            node["range"]=p.floats(3);node["emission_params"]=p.floats(9)
            node["particles_per_second"]=p.u32()
            node["texture"],node["mesh"],node["child_effect"]=p.fixed(256),p.fixed(256),p.fixed(256)
            node["wind"]=p.floats(3);node["tex_rotate"]=p.floats(1)[0];node["tex_scale"]=p.floats(4)
            node["gravity_curve"]=p.floats(3);node["size_curve"]=p.floats(3);node["alpha_curve"]=p.floats(6)
            node["color_start"],node["color_var"],node["color_end"]=p.floats(4),p.floats(4),p.floats(4)
            node["speed"],node["speed_var"],node["particle_life"],node["particle_life_var"],node["theta"]=p.floats(5)
            node["columns"],node["rows"]=p.u32(),p.u32();node["frame_time"]=p.floats(1)[0]
            node["blend"],node["power"]=p.u32(),p.u32()
            node["preview_supported"]=p.pos==len(block)
        out["root"]=node
    tail=c.data[c.pos:]
    out.update(status="EGP_ROOT_DECODED_CHILDREN_BLOCKED" if out.get("root") else "EGP_EMPTY",tail_bytes=len(tail),tail_sha256=hashlib.sha256(tail).hexdigest(),tail_hex=tail.hex())
    return out
