"""Source-aligned EFF_PROPGROUP root decoder (no fabricated child nodes)."""
import hashlib
from RanPort.Converters.character_config import serial, Reader
from RanPort.Converters.skin_piece import PieceError

TYPES={2:"particle",3:"ground",4:"mesh",5:"sequence",6:"decal",7:"camera",8:"blur",9:"lightning",16:"move_rotate",17:"skin_mesh",18:"wave",19:"point_light",20:"move_target"}


def decode_node(c,depth=0,seen=None):
    import struct
    if seen is None:seen=[0]
    seen[0]+=1
    if depth>64 or seen[0]>4096:raise PieceError("Effect tree limit")
    kind,version,size=c.u32(),c.u32(),c.count(16*1024*1024)
    block=c.take(size)
    node={"type":kind,"type_name":TYPES.get(kind,"unknown"),"version":version,"property_bytes":size,"property_sha256":hashlib.sha256(block).hexdigest(),"property_hex":block.hex()}
    p=Reader(block)
    supported=(kind==19 and version==0x101 and size==144) or (kind==3 and version==0x102 and size==476) or (kind==2 and (version,size) in ((0x106,1124),(0x107,1128)))
    if supported:
        node["matrix"]=p.floats(16);node["move"]=p.flag()
        node["begin"],node["lifetime"]=p.floats(2)
        if kind==19:
            node["flags"]=p.u32()
            node["power_rates"]=p.floats(2);node["power"]=p.floats(4)
            node["scale_rates"]=p.floats(2);node["scale"]=p.floats(4)
            node["color"]=p.floats(4)
        elif kind==3:
            node["flags"]=p.u32();node["frame_time"]=p.floats(1)[0]
            node["columns"],node["rows"]=p.u32(),p.u32()
            node["rotate"]=p.floats(1)[0]
            for field in ("height","size","alpha"):
                node[field+"_rates"]=p.floats(2);node[field]=p.floats(4)
            node["color_start"],node["color_var"],node["color_end"]=p.floats(4),p.floats(4),p.floats(4)
            node["blend"]=p.u32();node["texture"]=p.fixed(256)
        elif kind==2:
            node["velocity"]=p.floats(3);node["gravity_start"]=p.floats(3);node["gravity_end"]=p.floats(3)
            node["play_time"]=p.floats(2);node["sleep_time"]=p.floats(2)
            node["flags"]=p.u32()
            if version==0x107:node["dummy"]=p.u32()
            node["center"]=p.u32()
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
    # EFF_PROPERTY::LoadFile follows subclass block: SMovSound + sibling then child.
    mv,sv=struct.unpack("<HH",c.take(4))
    if mv!=100 or sv not in (100,101):
        raise PieceError("Unsupported EGP sound serializer %s/%s"%(mv,sv))
    ranges=c.floats(2)
    if sv==100:
        filename=c.fixed(256);count=struct.unpack("<H",c.take(2))[0]
    else:
        filename=c.take(c.count(32768)).rstrip(b"\0").decode("cp1252","replace");count=None
    node["sound"]={"versions":[mv,sv],"range":ranges,"file":filename,"buffer_count":count,"loop":c.flag()}
    node["sibling"]=decode_node(c,depth+1,seen) if c.flag() else None
    node["child"]=decode_node(c,depth+1,seen) if c.flag() else None
    return node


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
        checkpoint=c.pos
        try:
            out["root"]=decode_node(c)
        except (ValueError,IndexError) as exc:
            c.pos=checkpoint
            kind,version,size=c.u32(),c.u32(),c.count(16*1024*1024)
            data=c.take(size)
            out["root"]={"type":kind,"type_name":TYPES.get(kind,"unknown"),"version":version,"property_hex":data.hex(),"property_bytes":size}
            out["tree_error"]=str(exc)
    def walk(node):
        if not node:return []
        return [node]+walk(node.get("sibling"))+walk(node.get("child"))
    nodes=walk(out.get("root"))
    tail=c.data[c.pos:]
    out.update(status=("EGP_TREE_DECODED_RENDER_PARITY_BLOCKED" if nodes and not tail and "tree_error" not in out else "EGP_ROOT_DECODED_CHILDREN_BLOCKED" if nodes else "EGP_EMPTY"),
               nodes=len(nodes),preview_supported_nodes=sum(bool(n.get("preview_supported")) for n in nodes),
               tail_bytes=len(tail),tail_sha256=hashlib.sha256(tail).hexdigest(),tail_hex=tail.hex())
    return out
