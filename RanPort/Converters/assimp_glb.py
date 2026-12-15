"""Export in an isolated process using either Assimp CLI or its shared library."""
import ctypes as ct
from ctypes.util import find_library
import os
from pathlib import Path
import shutil
import sys


def export_command(source, target, tool=None):
    source, target = str(Path(source).resolve()), str(Path(target).resolve())
    cli = tool or shutil.which("assimp")
    if cli:
        return [cli, "export", source, target, "-fglb2"]
    return [sys.executable, str(Path(__file__).resolve()), source, target]


def export(source, target, limit_weights=False):
    library = find_library("assimp")
    if not library:
        raise RuntimeError("Install assimp-utils or libassimp")
    lib = ct.CDLL(library)
    lib.aiImportFile.argtypes = [ct.c_char_p, ct.c_uint]
    lib.aiImportFile.restype = ct.c_void_p
    lib.aiExportScene.argtypes = [ct.c_void_p, ct.c_char_p, ct.c_char_p, ct.c_uint]
    lib.aiExportScene.restype = ct.c_int
    lib.aiReleaseImport.argtypes = [ct.c_void_p]
    lib.aiReleaseImport.restype = None
    lib.aiGetErrorString.restype = ct.c_char_p
    if Path(target).exists() or Path(target).suffix != ".glb":
        raise ValueError("Expected a new GLB path")
    # aiProcess_Triangulate, plus aiProcess_LimitBoneWeights when the
    # glTF exporter dropped influences without renormalizing its four slots.
    flags = 0x8 | (0x200 if limit_weights else 0)
    scene = lib.aiImportFile(os.fsencode(source), flags)
    if not scene:
        raise RuntimeError(lib.aiGetErrorString())
    try:
        if lib.aiExportScene(scene, b"glb2", os.fsencode(target), 0) != 0:
            raise RuntimeError(lib.aiGetErrorString())
    finally:
        lib.aiReleaseImport(scene)


if __name__ == "__main__":
    export(*sys.argv[1:3], limit_weights=sys.argv[3:] == ["--limit-weights"])
