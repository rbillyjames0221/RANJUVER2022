"""Export a CPS-linked original X mesh and validate its skin against its rig.

Assimp is an external conversion engine. A successful export is a preview,
not a guarantee of RAN skin deformation, material overrides, or playback parity.
"""
import argparse
import hashlib
import json
from pathlib import Path
from RanPort.Converters.assimp_glb import export_command
import subprocess
import tempfile
import sys

from RanPort.Converters.skin_audit import inspect, SkinError
from RanPort.Converters.skin_piece import decode, resolve, PieceError
from RanPort.Converters.mxf import decode_x, MXFError, MAX_BYTES


def checked_x(path):
    if path.stat().st_size > MAX_BYTES:
        raise PieceError('Mesh exceeds input size limit')
    try:
        return decode_x(path.read_bytes(), path.suffix)
    except MXFError as exc:
        raise PieceError(str(exc)+': '+str(path)) from exc


def export_mesh(mesh, target, rig_names, *, tool=None, runner=subprocess.run, container=None):
    """Publish output only after strict binary skin audit and rig-name matching."""
    mesh, target = Path(mesh), Path(target)
    if target.suffix.lower() != '.glb' or target.exists():
        raise PieceError('Expected new GLB destination')
    decoded = checked_x(mesh)
    from RanPort.Converters.skin_frames import complete_frames
    from RanPort.Converters.material_slots import isolate_mesh
    from RanPort.Converters.vertex_declarations import expand_decldata
    selected = isolate_mesh(decoded, container) if container else decoded
    declared, attributes = expand_decldata(selected, container)
    prepared, restored = complete_frames(declared, rig_names)
    original_hash = hashlib.sha256(mesh.read_bytes()).hexdigest()
    if not rig_names:
        raise PieceError('Empty skeleton')
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as d:
        temp = Path(d)/'converted.glb'
        source = mesh.resolve()
        if prepared != decoded or mesh.suffix.casefold() == '.mxf':
            source = Path(d)/'decoded.x'
            source.write_bytes(prepared)
        result = runner(export_command(source, temp, tool), capture_output=True, text=True, timeout=180)
        if result.returncode != 0 or not temp.is_file():
            raise PieceError('Assimp export failed: '+(result.stderr or result.stdout or '')[-2000:])
        try:
            report = inspect(temp.read_bytes())
        except SkinError as exc:
            if str(exc) != "Weights do not sum to one" or tool is not None:
                raise
            # Re-import the original X. Do not modify a damaged GLB or relax
            # the audit. Assimp ranks the native influences before truncation.
            temp = Path(d) / "four_weights.glb"
            command = [sys.executable, str(Path(__file__).with_name("assimp_glb.py").resolve()),
                       str(source), str(temp), "--limit-weights"]
            retry = runner(command, capture_output=True, text=True, timeout=180)
            if retry.returncode or not temp.is_file():
                raise PieceError("Four-influence reimport failed: " + retry.stderr[-512:]) from exc
            report = inspect(temp.read_bytes())
            report["limited_influences"] = 4
        names = {n for s in report['skinned_meshes'] for n in s['joint_names']}
        missing = sorted(names-set(rig_names))
        if missing:
            raise PieceError('Exported joint names absent from original skeleton: '+', '.join(missing[:20]))
        if hashlib.sha256(mesh.read_bytes()).hexdigest() != original_hash:
            raise PieceError('Original source changed during conversion')
        if target.exists():
            raise PieceError('Destination appeared during conversion')
        # No replacement of existing files, including concurrent writers.
        with target.open('xb') as out:
            out.write(temp.read_bytes())
        report.update(mesh_isolated=selected != decoded, expanded_vertex_declarations=attributes, bind_frames_from_offsets=restored, source_path=mesh.as_posix(), source_sha256=original_hash, decoded_x_sha256=hashlib.sha256(decoded).hexdigest(),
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
    report = export_mesh(mesh, target, {f['name'] for f in rig_data['frames']}, container=piece['mesh']['text'])
    report.update(piece_source_sha256=piece['source_sha256'], rig_source_sha256=hashlib.sha256(rig.read_bytes()).hexdigest(), rig_decoded_x_sha256=rig_data['source_sha256'],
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
