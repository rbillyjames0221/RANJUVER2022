"""Bounded MSZIP decompression for DirectX X files (tzip and bzip).

Independent implementation of chunk framing. The six-byte prefix after the
X header contains total uncompressed size and the first block's output size.
Some writers count CK in compressed size; accept only framing that validates
all chunk sizes and total. Reference: Assimp XFileParser compressed X reader,
https://github.com/assimp/assimp/blob/master/code/AssetLib/X/XFileParser.cpp
"""
import struct
import zlib

def decompress_x(raw,max_output=48*1024*1024):
    if raw[8:12] not in (b"bzip",b"tzip"):return raw
    if len(raw)<26 or raw[:4]!=b"xof ":raise ValueError("Truncated compressed X header")
    declared=struct.unpack_from("<I",raw,16)[0]
    if declared<16 or declared>max_output:raise ValueError("Compressed X output limit")
    results=[]
    for include_magic in (False,True):
        try:
            p=20;out=bytearray();previous=b""
            while p<len(raw):
                if len(raw)-p<6:raise ValueError("Truncated MSZIP header")
                expanded,compressed,magic=struct.unpack_from("<HH2s",raw,p);p+=6
                size=compressed-(2 if include_magic else 0)
                if magic!=b"CK" or not 0<expanded<=32768 or not 0<size<=32786 or p+size>len(raw):
                    raise ValueError("Invalid MSZIP block")
                if 16+len(out)+expanded>max_output:raise ValueError("MSZIP output limit")
                args={"wbits":-15}
                if previous:args["zdict"]=previous[-32768:]
                d=zlib.decompressobj(**args)
                data=d.decompress(raw[p:p+size],expanded+1);p+=size
                if len(data)!=expanded or d.unconsumed_tail or d.unused_data:raise ValueError("MSZIP size mismatch")
                out.extend(data);previous=data
            if declared not in (len(out),len(out)+16):raise ValueError("Compressed X total size mismatch")
            encoding=b"bin " if raw[8:12]==b"bzip" else b"txt "
            results.append(raw[:8]+encoding+raw[12:16]+bytes(out))
        except (ValueError,zlib.error,struct.error):continue
    if not results or any(x!=results[0] for x in results):
        raise ValueError("MSZIP framing, length or dictionary validation failed")
    return results[0]
