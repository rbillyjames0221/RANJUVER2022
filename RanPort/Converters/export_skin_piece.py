"""Export a CPS-linked original X mesh and validate its skin against its rig.

Assimp is an external conversion engine. A successful export is a preview,
not a guarantee of RAN skin deformation, material overrides, or playback parity.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from RanPort.Converters.skin_audit import inspect, SkinError
from RanPort.Converters.skin_piece import decode, resolve, PieceError


def checked_x(path):
    raw = path.read_bytes()
    if not raw.startswith(b'xof '):
        raise PieceError('Not an original hydrated DirectX X stream: '+str(path))
    return raw


def export_mesh(mesh, target, rig_names, *, tool=None, runner=subprocess.run):
    """Publish output only after strict binary skin audit and rig-name matching."""
    mesh, target = Path(mesh), Path(target)
    if target.suffix.lower() != '.glb' or target.exists():
        raise PieceError('Expected new GLB destination')
    original = checked_x(mesh)
    if not rig_names:
        raise PieceError('Empty skeleton')
    tool = tool or shutil.which('assimp')
    if not tool:
        raise PieceError('Assimp CLI unavailable')
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as d:
        temp = Path(d)/'converted.glb'
        result = runner([tool, 'export', str(mesh.resolve()), str(temp.resolve()), '-fglb2'], capture_output=True, text=True, timeout=180)
        if result.returncode != 0 or not temp.is_file():
            raise PieceError('Assimp export failed: '+(result.stderr or result.stdout or '')[-2000:])
        report = inspect(temp.read_bytes())
        names = {n for s in report['skinned_meshes'] for n in s['joint_names']}
        missing = sorted(names-set(rig_names))
        if missing:
            raise PieceError('Exported joint names absent from original skeleton: '+', '.join(missing[:20]))
        if mesh.read_bytes() != original:
            raise PieceError('Original source changed during conversion')
        if target.exists():
            raise PieceError('Destination appeared during conversion')
        # No replacement of existing files, including concurrent writers.
        with target.open('xb') as out:
            out.write(temp.read_bytes())
        report.update(source_path=mesh.as_posix(), source_sha256=hashlib.sha256(original).hexdigest(),
                      output_path=target.as_posix(), matching_joint_count=len(names),
                      status='SKIN_GLB_PREVIEW_EXPORTED', original_parity_verified=False)
        return report


def convert_piece(source, data_root, target):
    from RanPort.Converters.x_skeleton import decode_rig
    source, data_root, target = Path(source), Path(data_root), Path(target)
    if target.resolve().is_relative_to(data_root.parent.resolve()):
        raise PieceError('Generated output cannot be inside original client')
    piece = decode(source.read_bytes(), source.as_posix())
    mesh = resolve(data_root, piece['skin']['text'], 'skin')
    rig = resolve(data_root, piece['skeleton']['text'], 'skeleton')
    rig_data = decode_rig(checked_x(rig), source=rig.as_posix())
    report = export_mesh(mesh, target, {f['name'] for f in rig_data['frames']})
    report.update(piece_source_sha256=piece['source_sha256'], rig_source_sha256=rig_data['source_sha256'],
                  original_mesh_container=piece['mesh']['text'], piece_materials=piece['materials'],
                  unresolved=['CPS mesh-container selection','CPS material overrides','texture staging','bind/rest numerical parity','animation binding','user slots, traces and VFX'])
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('piece', type=Path)
    p.add_argument('--data-root', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    try:
        report = convert_piece(args.piece,args.data_root,args.out)
        args.out.with_suffix('.skin-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(report,indent=2))
    except (ValueError, KeyError, TypeError, OSError, subprocess.TimeoutExpired) as exc:
        p.exit(2,'SKIN_EXPORT_BLOCKED: '+str(exc)+'\n')


if __name__=='__main__':
    main()
