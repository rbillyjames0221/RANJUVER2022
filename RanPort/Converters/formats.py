"""Low-level non-lossy signature inspections; this is NOT a decoder.

DDS header coordinates are derived from the public DirectDraw surface layout:
  magic 0:4; header length 4; flags 8; height 12; width 16;
  mip count 28; DDS_PIXELFORMAT length 76; FourCC 84.
Follow with source texture/material interpretation and validated transcoding.
"""
from __future__ import annotations

import pathlib
import struct
from typing import Any


class HeaderError(ValueError):
    pass


def inspect_header(path: pathlib.Path) -> dict[str, Any]:
    suffix = path.suffix.casefold()
    with path.open("rb") as stream:
        head = stream.read(148)
    result: dict[str, Any] = {"extension": suffix, "valid": False}
    if suffix == ".dds":
        if len(head) < 128 or head[:4] != b"DDS ":
            raise HeaderError("DDS magic/header is missing or truncated")
        (size, height, width, mips, pixel_format_size) = (
            struct.unpack_from("<I", head, 4)[0],
            struct.unpack_from("<I", head, 12)[0],
            struct.unpack_from("<I", head, 16)[0],
            struct.unpack_from("<I", head, 28)[0],
            struct.unpack_from("<I", head, 76)[0],
        )
        if size != 124 or pixel_format_size != 32:
            raise HeaderError("Unsupported DDS header sizes")
        if not 0 < width <= 32768 or not 0 < height <= 32768 or mips > 20:
            raise HeaderError("Invalid DDS dimensions/mipmap count")
        fourcc = head[84:88].rstrip(b"\0").decode("ascii", "replace")
        result.update(valid=True, width=width, height=height, mips=mips,
                      fourcc=fourcc, "alpha_proven": False)
        if fourcc == "DX10":
            if len(head) < 148:
                raise HeaderError("Truncated DDS DX10 header")
            dxgi, dimension, misc, array, misc2 = struct.unpack_from("<IIIII", head, 128)
            if not 0 < array <= 65536:
                raise HeaderError("Invalid DDS array count")
            result.update(dxgi_format=dxgi, resource_dimension=dimension,
                          misc_flags=misc, array_size=array, alpha_mode=misc2)
        return result
    if suffix == ".x":
        if len(head) < 16 or not head.startswith(b"xof "):
            raise HeaderError("Not a recognized DirectX .x header (xof )")
        fmt = head[8:12].decode("ascii", "replace")
        if fmt not in ("txt ", "bin ", "tzip", "bzip"):
            raise HeaderError("Unknown DirectX .x encoding: " + fmt)
        result.update(valid=True, x_version=head[4:8].decode("ascii", "replace"),
                      encoding=fmt.strip(), precision=head[12:16].decode("ascii", "replace"),
                      "skinning_verified": False)
        return result
    prefix = {
        ".png": head.startswith(b"\x89PNG\r\n\x1a\n"),
        ".jpg": head.startswith(b"\xff\xd8\xff"),
        ".jpeg": head.startswith(b"\xff\xd8\xff"),
        ".bmp": head.startswith(b"BM") and len(head) >= 26,
        ".wav": head.startswith(b"RIFF") and len(head) >= 12 and head[8:12] == b"WAVE",
        ".ogg": head.startswith(b"OggS"),
    }
    if suffix == ".tga":
        if len(head) < 18:
            raise HeaderError("Truncated TGA")
        width, height = struct.unpack_from("<HH", head, 12)
        valid = head[2] in (1, 2, 3, 9, 10, 11) and 0 < width <= 32768 and 0 < height <= 32768
        if not valid:
            raise HeaderError("Unsupported or invalid TGA header")
        result.update(valid=True, width=width, height=height, encoding=head[2])
        return result
    if suffix in prefix:
        if not prefix[suffix]:
            raise HeaderError("Content signature does not match extension " + suffix)
        result["valid"] = True
        if suffix == ".png" and len(head) >= 24:
            result["width"], result["height"] = struct.unpack_from(">II", head, 16)
        return result
    raise HeaderError("No safe header inspector for " + suffix)
