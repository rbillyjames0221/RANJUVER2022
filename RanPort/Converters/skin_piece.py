"""Read CPS mesh/skeleton/material dependencies using native RAN layouts.

DxSkinPieceSaveLoad.cpp and DxSkinPieceMaterial.cpp define these fields.
User slots, traces and effects are deliberately retained as opaque tail data.
"""
import argparse
import hashlib
import json
from pathlib import Path
import struct


class PieceError(ValueError):
    pass


class Cursor:
    def __init__(self, data):
        self.data, self.pos = data, 0

    def take(self, n):
        if n < 0 or self.pos + n > len(self.data):
            raise PieceError('Truncated CPS field')
        part = self.data[self.pos:self.pos+n]
        self.pos += n
        return part

    def u32(self):
        return struct.unpack('<I', self.take(4))[0]

    def string(self, *, padded=False):
        n = self.u32()
        if not 1 <= n <= 32768:
            raise PieceError('Invalid string length')
        raw = value = self.take(n)
        if padded and value.endswith(b'\0'):
            value = value.rstrip(b'\0') + b'\0'
        if value[-1:] != b'\0' or b'\0' in value[:-1]:
            raise PieceError('Invalid C string')
        return {'text': value[:-1].decode('cp1252', errors='replace'), 'raw_hex': raw[:-1].hex()}


def material(c):
    version, size = c.u32(), c.u32()
    if size > 4 * 1024 * 1024:
        raise PieceError('Oversized material block')
    raw = c.take(size)
    b = Cursor(raw)
    out = {'version': version, 'bytes': size, 'sha256': hashlib.sha256(raw).hexdigest()}
    if version == 0x0100:
        out['texture'] = b.string()
        out['flags'], out['zbias_raw'] = b.u32(), b.u32()
    elif version in (0x0101, 0x0102, 0x0200):
        out['flags'], out['zbias_raw'] = b.u32(), b.u32()
        if version == 0x0102:
            out['legacy_unknown'] = b.u32()
        out['texture'] = b.string()
    elif version == 0x0104:
        out['legacy_shader_prefix_hex'] = b.take(64).hex()
        out['texture'] = b.string()
    else:
        out.update(status='BLOCKED_UNKNOWN_MATERIAL', opaque_hex=raw.hex())
        return out
    if 'flags' in out:
        out['alpha_texture_flag'] = bool(out['flags'] & 1)
        out['zbias_native'] = out['zbias_raw'] * 0.00001
    out['status'] = 'MATERIAL_METADATA_DECODED' if b.pos == size else 'PARTIAL_MATERIAL_TRAILING_BYTES'
    if b.pos != size:
        out['tail_hex'] = raw[b.pos:].hex()
    return out


def decode_metadata(raw, source='', cipher=None):
    """Inspect the 0117 prefix in reports only. Runtime assembly stays strict."""
    return decode(raw, source, cipher, allow_observed=True)


def decode(raw, source='', cipher=None, *, allow_observed=False):
    if raw.startswith(b'version https://git-lfs.github.com/spec/v1'):
        raise PieceError('LFS pointer only')
    if not 4 <= len(raw) <= 64 * 1024 * 1024:
        raise PieceError('CPS size outside bounds')
    # CSerialFile::ReadFileType consumes FILETYPESIZE=128 plus DWORD file ID.
    # SavePiece leaves the file type at the basestream default.
    if len(raw) < 136 or raw[:128].split(b'\0', 1)[0] != b'default':
        raise PieceError('Missing or truncated default CSerialFile header')
    file_id, version = struct.unpack_from('<II', raw, 128)
    supported = (0x0101,0x0102,0x0103,0x0104,0x0105,0x0106,0x0107,0x0108,0x0109,0x0110,0x0112,0x0113,0x0114,0x0115,0x0116,0x0200,0x0201)
    if version not in supported and not (allow_observed and version == 0x0117):
        raise PieceError('Unsupported CPS version %04x' % version)
    payload = raw[136:]
    if version >= 0x0200:
        if cipher is None:
            from RanPort.Converters.bytecrypt import OriginalByteCrypt
            cipher = OriginalByteCrypt()
        payload = cipher.decode('PIECE', payload)
    c = Cursor(payload)
    result = {'schema_version':2, 'source_path':source, 'source_sha256':hashlib.sha256(raw).hexdigest(),
              'file_type':'default', 'file_id':file_id, 'version':version, 'reference':c.u32()}
    if version <= 0x0107:
        result['skin'], result['skeleton'] = c.string(), c.string()
        result['piece_type_native'] = c.u32()
        result['weapon_back_native'] = c.u32() if version >= 0x0106 else None
        result['mesh'] = c.string()
    else:
        result['skeleton'], result['skin'], result['mesh'] = (c.string(padded=True) for _ in range(3))
    if 0x0112 <= version <= 0x0117:
        result['legacy_0112_marker'] = c.u32()
    n = c.u32() if version >= 0x0104 else 0
    if n > 4096:
        raise PieceError('Excessive material count')
    result['materials'] = [material(c) for _ in range(n)]
    if version >= 0x0108:
        result['piece_type_native'], result['weapon_back_native'] = c.u32(), c.u32()
    tail = payload[c.pos:]
    result.update(status='PARTIAL_CPS_DEPENDENCIES_DECODED', decoded_payload_bytes=c.pos,
                  opaque_tail_bytes=len(tail), opaque_tail_sha256=hashlib.sha256(tail).hexdigest(),
                  opaque_tail_hex=tail.hex(), original_parity_verified=False)
    if version == 0x0117:
        result['status'] = 'CPS_0117_OBSERVED_LAYOUT_UNVERIFIED'
    return result


def resolve(root, reference, family):
    """Native name lookup within a family; never choose an ambiguous match."""
    text = reference.replace('\\','/')
    pieces = text.split('/')
    if not text or any(x in ('','.','..') for x in pieces) or ':' in text:
        raise PieceError('Unsafe dependency path')
    base = root / family
    paths = [p for p in base.rglob('*') if p.is_file() and not p.is_symlink()]
    matches = [p for p in paths if p.relative_to(base).as_posix().casefold() == text.casefold() or (len(pieces)==1 and p.name.casefold()==text.casefold())]
    if not matches:
        stem = Path(text).stem.casefold()
        matches = [p for p in paths if p.stem.casefold()==stem and p.suffix.casefold() in ('.x','.mxf')]
    if len(matches) != 1:
        raise PieceError('Missing or ambiguous dependency: ' + reference)
    if not matches[0].resolve().is_relative_to(base.resolve()):
        raise PieceError('Dependency outside asset family')
    return matches[0]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    try:
        data = decode(args.source.read_bytes(), args.source.as_posix())
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')
    except (ValueError, OSError, struct.error) as exc:
        p.exit(2, 'CPS_BLOCKED: '+str(exc)+'\n')


if __name__ == '__main__':
    main()
