"""Original CMemoryXFile wrapper, from DxCommon/MemoryXFile.{cpp,h}.

The 12-byte header contains version 0x100, payload length and file type.
BYTE addition wraps modulo 256 before XOR. Decode only to validated X streams.
"""
import struct


class MXFError(ValueError):
    pass


MAX_BYTES = 128 * 1024 * 1024


def decode_x(raw, suffix):
    if len(raw) > MAX_BYTES:
        raise MXFError('Mesh exceeds input size limit')
    if suffix.casefold() == '.mxf':
        if len(raw) < 12:
            raise MXFError('Truncated MXF header')
        version, length, file_type = struct.unpack_from('<III', raw)
        if version != 0x100 or length != len(raw)-12:
            raise MXFError('MXF version or payload size mismatch')
        raw = raw[12:].translate(bytes(((x+4)&255)^0x48 for x in range(256)))
    elif suffix.casefold() != '.x':
        raise MXFError('Unsupported mesh extension')
    if len(raw) < 16 or raw[:4] != b'xof ' or raw[4:8] not in (b'0302', b'0303') or raw[8:12] not in (b'txt ', b'bin ', b'tzip', b'bzip') or raw[12:16] not in (b'0032', b'0064'):
        raise MXFError('Not a hydrated DirectX X stream')
    return raw
