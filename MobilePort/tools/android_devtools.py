#!/usr/bin/env python3
"""Local diagnostics and fixed debug tasks for this repository's Android port.

Inspection never installs dependencies. Gradle runs only after an explicit
invocation and a successful preflight; its normal dependency resolution may
use the network. There is no arbitrary-command, release, install or erase API.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from typing import Any, Mapping, Sequence
import zipfile


DEFAULT_REPO_ROOT = Path(__file__).resolve().parents[2]
PINS = {
    "sdl": "3.4.22", "gradle": "8.13", "agp": "8.13.2",
    "ndk": "28.2.13676358", "cmake": "3.22.1", "compile_sdk": 36,
    "target_sdk": 36, "min_sdk": 26, "java_minimum": 17, "java_maximum": 23,
    "build_tools": "35.0.0",
    "java_baseline": 17, "abi": "arm64-v8a",
}
GRADLE_TASKS = (
    ":app:assembleDebug", ":app:externalNativeBuildDebug",
    ":app:lintDebug", ":app:testDebugUnitTest", "tasks",
)
MAX_OUTPUT_BYTES = 64 * 1024
MAX_COMMAND_SECONDS = 1800
MAX_AAR_BYTES = 512 * 1024 * 1024
SERIAL_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:\[\]-]{0,199}\Z")


def repo_root(value: str | Path | None = None) -> Path:
    return Path(value).expanduser().resolve() if value is not None else DEFAULT_REPO_ROOT


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig") if path.is_file() else ""


def parse_properties(text: str) -> dict[str, str]:
    """Read Java .properties paths, including escaped Windows colons/slashes."""
    def unescape(value: str) -> str:
        def replace(match: re.Match[str]) -> str:
            token = match.group(1)
            if token.startswith("u") and len(token) == 5:
                return chr(int(token[1:], 16))
            return {"t": "\t", "n": "\n", "r": "\r", "f": "\f"}.get(token, token)
        return re.sub(r"\\(u[0-9a-fA-F]{4}|.)", replace, value)

    result: dict[str, str] = {}
    pending = ""
    for raw in text.splitlines():
        line = pending + raw.lstrip()
        trailing = len(line) - len(line.rstrip("\\"))
        if trailing % 2:
            pending = line[:-1]
            continue
        pending = ""
        if not line or line.startswith(("#", "!")):
            continue
        match = re.match(r"((?:\\.|[^\s:=])+)(?:\s*[=:]\s*|\s+)(.*)$", line)
        if match:
            result[unescape(match.group(1))] = unescape(match.group(2))
    return result


def _match(pattern: str, text: str, numeric: bool = False) -> str | int | None:
    match = re.search(pattern, text)
    return (int(match.group(1)) if numeric else match.group(1)) if match else None


def _check(name: str, status: str, detail: str, required: bool = True, **extra: Any) -> dict[str, Any]:
    return {"name": name, "status": status, "required": required, "detail": detail, **extra}


def _blockers(checks: Sequence[dict[str, Any]]) -> list[str]:
    return [f"{item['name']}: {item['detail']}" for item in checks
            if item["required"] and item["status"] != "ok"]


def inspect_project(root: str | Path | None = None) -> dict[str, Any]:
    root = repo_root(root)
    android = root / "MobilePort/android"
    app = _read(android / "app/build.gradle.kts")
    gradle = _read(android / "build.gradle.kts")
    cmake = _read(root / "MobilePort/CMakeLists.txt")
    wrapper = parse_properties(_read(android / "gradle/wrapper/gradle-wrapper.properties"))
    actual = {
        "agp": _match(r'id\("com\.android\.application"\)\s+version\s+"([^"]+)"', gradle),
        "gradle": _match(r"/gradle-([0-9.]+)-(?:bin|all)\.zip$", wrapper.get("distributionUrl", "")),
        "ndk": _match(r'ndkVersion\s*=\s*"([^"]+)"', app),
        "cmake": _match(r'version\s*=\s*"([0-9.]+)"', app),
        "compile_sdk": _match(r"compileSdk\s*=\s*(\d+)", app, True),
        "target_sdk": _match(r"targetSdk\s*=\s*(\d+)", app, True),
        "build_tools": _match(r'buildToolsVersion\s*(?:=\s*)?"([0-9.]+)"', app) or PINS["build_tools"],
        "min_sdk": _match(r"minSdk\s*=\s*(\d+)", app, True),
        "java_baseline": _match(r"sourceCompatibility\s*=\s*JavaVersion\.VERSION_(\d+)", app, True),
        "abi": _match(r'abiFilters\s*\+=\s*listOf\("([^"]+)"\)', app),
        "aar_reference": _match(r'implementation\(files\("([^"]+\.aar)"\)\)', app),
        "prefab": bool(re.search(r"prefab\s*=\s*true", app)),
        "cmake_minimum": _match(r"cmake_minimum_required\(VERSION\s+([0-9.]+)\)", cmake),
        "bgfx_default": _match(r'option\(RAN_ENABLE_BGFX\s+"[^"]*"\s+(ON|OFF)\)', cmake),
    }
    checks = []
    required_files = (
        "MobilePort/android/settings.gradle.kts", "MobilePort/android/build.gradle.kts",
        "MobilePort/android/app/build.gradle.kts", "MobilePort/CMakeLists.txt",
        "MobilePort/src/main.cpp", "MobilePort/android/gradle/wrapper/gradle-wrapper.properties",
    )
    missing = [name for name in required_files if not (root / name).is_file()]
    checks.append(_check("project_files", "missing" if missing else "ok",
                         "Missing: " + ", ".join(missing) if missing else "Native Android project files are present."))
    mismatches = [f"{key}={actual.get(key)!r}; expected {PINS[key]!r}"
                  for key in actual if key in PINS and key != "build_tools" and actual[key] != PINS[key]]
    if actual["aar_reference"] != "libs/SDL3.aar":
        mismatches.append("Android dependency must reference libs/SDL3.aar.")
    if not actual["prefab"]:
        mismatches.append("Android Prefab is not enabled.")
    if actual["cmake_minimum"] != PINS["cmake"]:
        mismatches.append("Native CMake minimum differs from the checked-in 3.22.1 baseline.")
    if not re.search(r"find_package\(SDL3\s+REQUIRED\s+CONFIG\)", cmake):
        mismatches.append("Expected SDL3 CMake package discovery was not found.")
    checks.append(_check("project_pins", "mismatch" if mismatches else "ok",
                         "; ".join(mismatches) if mismatches else "Checked-in Gradle/CMake pins match the documented baseline."))
    return {
        "status": "blocked" if _blockers(checks) else "inspected",
        "repo_root": str(root), "android_project": str(android),
        "expected": dict(PINS), "configured": actual, "checks": checks,
        "blockers": _blockers(checks), "build_executed": False,
        "note": "The SDL version is verified from the supplied AAR by doctor; configuration alone does not prove an APK or device run.",
    }


def run_process(command: Sequence[str], *, cwd: Path | None = None,
                env: Mapping[str, str] | None = None, timeout: int = 20,
                output_limit: int = MAX_OUTPUT_BYTES) -> dict[str, Any]:
    """Drain output continuously while retaining a bounded tail; never use a shell."""
    if not 1 <= timeout <= MAX_COMMAND_SECONDS:
        raise ValueError(f"timeout must be between 1 and {MAX_COMMAND_SECONDS} seconds")
    if not 1 <= output_limit <= MAX_OUTPUT_BYTES:
        raise ValueError("output_limit is outside the supported range")
    started = time.monotonic()
    argv = [str(item) for item in command]
    result: dict[str, Any] = {"command": argv, "exit_code": None, "timed_out": False,
                              "output": "", "output_truncated": False, "error": None}
    kwargs: dict[str, Any] = {"start_new_session": True} if os.name != "nt" else {
        "creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    try:
        process = subprocess.Popen(argv, cwd=cwd, env=dict(env) if env is not None else None,
                                   stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, shell=False, **kwargs)
    except OSError as exc:
        result.update(error=f"{type(exc).__name__}: {exc}", duration_seconds=round(time.monotonic() - started, 3))
        return result
    tail = bytearray()
    state = {"total": 0}
    lock = threading.Lock()

    def drain() -> None:
        assert process.stdout is not None
        try:
            while chunk := process.stdout.read(4096):
                with lock:
                    state["total"] += len(chunk)
                    tail.extend(chunk)
                    if len(tail) > output_limit:
                        del tail[:-output_limit]
        finally:
            process.stdout.close()

    reader = threading.Thread(target=drain, daemon=True)
    reader.start()
    try:
        process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        result["timed_out"] = True
        if os.name == "nt":
            # Stop only the process tree started by this invocation.
            subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=10, check=False)
        else:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        process.wait(timeout=10)
    reader.join(timeout=2)
    with lock:
        result.update(output=bytes(tail).decode("utf-8", errors="replace"),
                      output_truncated=state["total"] > output_limit)
    result.update(exit_code=process.returncode, duration_seconds=round(time.monotonic() - started, 3))
    return result


def java_major(output: str) -> int | None:
    match = re.search(r'(?:version\s+["\']?|javac\s+|openjdk\s+|java\s+)(\d+)(?:\.(\d+))?', output)
    if not match:
        return None
    return int(match.group(2)) if match.group(1) == "1" and match.group(2) else int(match.group(1))


def _path(value: str, base: Path) -> Path:
    path = Path(value).expanduser()
    return (base / path).resolve() if not path.is_absolute() else path.resolve()


def discover_sdk(android: Path, env: Mapping[str, str]) -> tuple[Path | None, str]:
    local = parse_properties(_read(android / "local.properties"))
    if local.get("sdk.dir"):
        return _path(local["sdk.dir"], android), "local.properties sdk.dir"
    for key in ("ANDROID_HOME", "ANDROID_SDK_ROOT"):
        if env.get(key):
            return _path(env[key], android), key
    home = Path(env.get("USERPROFILE") or env.get("HOME") or str(Path.home())).expanduser()
    candidates = [home / "Android/Sdk", home / "Library/Android/sdk"]
    if env.get("LOCALAPPDATA"):
        candidates.insert(0, Path(env["LOCALAPPDATA"]) / "Android/Sdk")
    for path in candidates:
        if path.is_dir():
            return path.resolve(), "common SDK location"
    return None, "not found"


def discover_jdk(android: Path, env: Mapping[str, str]) -> tuple[Path | None, str]:
    props = parse_properties(_read(android / "gradle.properties"))
    if props.get("org.gradle.java.home"):
        return _path(props["org.gradle.java.home"], android), "org.gradle.java.home"
    if env.get("JAVA_HOME"):
        return _path(env["JAVA_HOME"], android), "JAVA_HOME"
    compiler = shutil.which("javac", path=env.get("PATH", ""))
    if compiler:
        return Path(compiler).resolve().parent.parent, "javac on PATH"
    candidates = [Path("/opt/android-studio/jbr"),
                  Path("/Applications/Android Studio.app/Contents/jbr/Contents/Home")]
    if env.get("ProgramFiles"):
        candidates.insert(0, Path(env["ProgramFiles"]) / "Android/Android Studio/jbr")
    for path in candidates:
        if path.is_dir():
            return path.resolve(), "Android Studio JBR"
    return None, "not found"


def _zip_read(archive: zipfile.ZipFile, name: str, limit: int = 2 * 1024 * 1024) -> bytes:
    info = archive.getinfo(name)
    if info.file_size > limit:
        raise ValueError(f"AAR entry exceeds inspection limit: {name}")
    return archive.read(info)


def inspect_aar(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return _check("sdl_aar", "missing", f"Supply SDL {PINS['sdl']} Android AAR at {path}.", path=str(path))
    details: dict[str, Any] = {"path": str(path), "runtime_version_verified": False}
    try:
        if path.stat().st_size > MAX_AAR_BYTES:
            raise ValueError("AAR exceeds the 512 MiB inspection limit.")
        with zipfile.ZipFile(path) as archive:
            names = set(archive.namelist())
            if len(names) > 10000:
                raise ValueError("AAR has too many entries for bounded inspection.")
            prefab = json.loads(_zip_read(archive, "prefab/prefab.json"))
            if not isinstance(prefab, dict):
                raise ValueError("Prefab package metadata must be a JSON object.")
            if prefab.get("name") != "SDL3" or prefab.get("version") != PINS["sdl"]:
                raise ValueError(f"Expected SDL3 Prefab {PINS['sdl']}; found {prefab.get('name')} {prefab.get('version')}.")
            if prefab.get("schema_version") != 2:
                raise ValueError("Expected Prefab schema version 2.")
            module = json.loads(_zip_read(archive, "prefab/modules/SDL3/module.json"))
            if not isinstance(module, dict):
                raise ValueError("SDL3 Prefab module metadata must be a JSON object.")
            headers = [name for name in names if name.endswith("/include/SDL3/SDL_version.h")]
            if not headers:
                raise ValueError("SDL3 version header is absent from Prefab includes.")
            for header_path in headers:
                header = _zip_read(archive, header_path).decode("utf-8", errors="replace")
                parts = [_match(r"#define\s+SDL_" + part + r"_VERSION\s+(\d+)", header)
                         for part in ("MAJOR", "MINOR", "MICRO")]
                if ".".join(str(part) for part in parts) != PINS["sdl"]:
                    raise ValueError("SDL headers do not match the 3.4.22 Prefab version.")
            native = "prefab/modules/SDL3-shared/libs/android.arm64-v8a/libSDL3.so"
            abi_path = "prefab/modules/SDL3-shared/libs/android.arm64-v8a/abi.json"
            abi = json.loads(_zip_read(archive, abi_path))
            if not isinstance(abi, dict):
                raise ValueError("SDL3 ABI metadata must be a JSON object.")
            if abi.get("abi") != "arm64-v8a":
                raise ValueError("SDL Prefab ABI metadata is not arm64-v8a.")
            with archive.open(native) as stream:
                elf = stream.read(20)
            if len(elf) < 20 or elf[:4] != b"\x7fELF" or elf[4:6] != b"\x02\x01" or int.from_bytes(elf[18:20], "little") != 183:
                raise ValueError("SDL arm64 native library is not a 64-bit little-endian AArch64 ELF.")
            with zipfile.ZipFile(io.BytesIO(_zip_read(archive, "classes.jar", 32 * 1024 * 1024))) as classes:
                if _zip_read(classes, "org/libsdl/app/SDLActivity.class")[:4] != b"\xca\xfe\xba\xbe":
                    raise ValueError("classes.jar lacks a valid SDLActivity class header.")
            details.update(prefab_version=prefab["version"], header_version=PINS["sdl"], native_abi="arm64-v8a")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        details["sha256"] = digest.hexdigest()
        return _check("sdl_aar", "ok", "SDL 3.4.22 Prefab, headers, ARM64 ELF and SDLActivity are present; this does not prove runtime behavior or upstream provenance.", **details)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, RuntimeError) as exc:
        return _check("sdl_aar", "mismatch", str(exc), **details)


def _executable(directory: Path, name: str) -> Path:
    return directory / (name + ".exe" if os.name == "nt" else name)


def doctor(root: str | Path | None = None, *, task: str = ":app:assembleDebug",
           env: Mapping[str, str] | None = None) -> dict[str, Any]:
    if task not in GRADLE_TASKS:
        raise ValueError("Unsupported Gradle task. Allowed: " + ", ".join(GRADLE_TASKS))
    root = repo_root(root)
    android = root / "MobilePort/android"
    env = dict(os.environ if env is None else env)
    project = inspect_project(root)
    checks = list(project["checks"])
    wrapper_files = ("gradlew", "gradlew.bat", "gradle/wrapper/gradle-wrapper.jar", "gradle/wrapper/gradle-wrapper.properties")
    missing = [name for name in wrapper_files if not (android / name).is_file()]
    checks.append(_check("gradle_wrapper", "missing" if missing else "ok",
                         "Missing wrapper files: " + ", ".join(missing) if missing else "Complete Gradle wrapper file set is present."))
    sdk, sdk_source = discover_sdk(android, env)
    jdk, jdk_source = discover_jdk(android, env)
    if jdk is None:
        checks.append(_check("jdk", "missing", "JDK 17–23 (including javac) was not found; JDK 17 is the baseline and 21 is supported."))
    else:
        java, javac = _executable(jdk / "bin", "java"), _executable(jdk / "bin", "javac")
        if not java.is_file() or not javac.is_file():
            checks.append(_check("jdk", "missing", f"A full JDK with java and javac is required at {jdk}."))
        else:
            probes = [run_process([str(binary), "-version"], timeout=10, env=env) for binary in (java, javac)]
            majors = [java_major(probe["output"]) for probe in probes]
            okay = all(probe["exit_code"] == 0 and not probe["timed_out"] for probe in probes)
            okay = okay and majors[0] is not None and majors[0] == majors[1] and PINS["java_minimum"] <= majors[0] <= PINS["java_maximum"]
            detail = f"java={majors[0]}, javac={majors[1]}; matching versions 17–23 required for Gradle 8.13 (baseline 17; 21 supported)."
            checks.append(_check("jdk", "ok" if okay else "mismatch", detail,
                                 java_major=majors[0], javac_major=majors[1], probes=probes))
    checks.append(_check("android_sdk", "ok" if sdk and sdk.is_dir() else "missing",
                         f"SDK selected from {sdk_source}: {sdk}" if sdk else "Set sdk.dir in Android local.properties or ANDROID_HOME to an installed SDK."))
    package_checks = []
    if sdk:
        platform = sdk / f"platforms/android-{PINS['compile_sdk']}/android.jar"
        package_checks.append(_check("android_platform", "ok" if platform.is_file() else "missing",
                                     f"Required Android {PINS['compile_sdk']} platform: {platform}"))
        selected_build_tools = project["configured"]["build_tools"]
        build_tools = sdk / "build-tools" / selected_build_tools
        build_revision = parse_properties(_read(build_tools / "source.properties")).get("Pkg.Revision")
        build_tools_ok = build_revision == selected_build_tools and all(
            _executable(build_tools, name).is_file() for name in ("aapt2", "zipalign"))
        package_checks.append(_check("android_build_tools", "ok" if build_tools_ok else "missing" if not build_tools.is_dir() else "mismatch",
                                     f"Required Build Tools {selected_build_tools}, found revision {build_revision!r}; aapt2 and zipalign required at {build_tools}."))
        ndk = sdk / "ndk" / PINS["ndk"]
        revision = parse_properties(_read(ndk / "source.properties")).get("Pkg.Revision")
        clangs = list((ndk / "toolchains/llvm/prebuilt").glob("*/bin/clang.exe" if os.name == "nt" else "*/bin/clang"))
        ndk_ok = revision == PINS["ndk"] and (ndk / "build/cmake/android.toolchain.cmake").is_file() and bool(clangs)
        package_checks.append(_check("android_ndk", "ok" if ndk_ok else "missing" if not ndk.is_dir() else "mismatch",
                                     f"Required NDK {PINS['ndk']}, found revision {revision!r}; toolchain and host clang required at {ndk}."))
        cmake = sdk / "cmake" / PINS["cmake"]
        cmake_binary = _executable(cmake / "bin", "cmake")
        cmake_revision = parse_properties(_read(cmake / "source.properties")).get("Pkg.Revision")
        cmake_ok = cmake_binary.is_file() and cmake_revision == PINS["cmake"]
        package_checks.append(_check("android_cmake", "ok" if cmake_ok else "missing" if not cmake.is_dir() else "mismatch",
                                     f"Required SDK CMake {PINS['cmake']}, found revision {cmake_revision!r}; executable expected at {cmake_binary}."))
    else:
        package_checks = [_check(name, "missing", "Android SDK is not configured.")
                          for name in ("android_platform", "android_build_tools", "android_ndk", "android_cmake")]
    package_checks.append(inspect_aar(android / "app/libs/SDL3.aar"))
    # Listing tasks needs a valid project, wrapper, JDK and SDK, but does not
    # claim that native packages or assets are ready for a compile.
    if task == "tasks":
        for item in package_checks:
            item["required"] = False
    checks.extend(package_checks)
    adb = _executable(sdk / "platform-tools", "adb") if sdk else None
    adb_exists = bool(adb and adb.is_file())
    checks.append(_check("adb", "ok" if adb_exists else "missing", str(adb) if adb_exists else "SDK platform-tools/adb is not installed; needed only for device diagnostics.", required=False))
    blockers = _blockers(checks)
    return {
        "status": "blocked" if blockers else "ready", "ready_to_run_task": not blockers,
        "task": task, "repo_root": str(root), "android_project": str(android),
        "expected": dict(PINS), "configured": project["configured"], "checks": checks,
        "blockers": blockers, "sdk_root": str(sdk) if sdk else None, "sdk_source": sdk_source,
        "jdk_root": str(jdk) if jdk else None, "jdk_source": jdk_source,
        "adb": str(adb) if adb_exists else None, "build_executed": False,
        "note": "Preflight only. No SDK packages are installed, no Gradle tasks run, and no APK/device compatibility is proven.",
    }


def build_plan(root: str | Path | None = None, *, task: str = ":app:assembleDebug",
               offline: bool = False, env: Mapping[str, str] | None = None) -> dict[str, Any]:
    result = doctor(root, task=task, env=env)
    android = Path(result["android_project"])
    # Running the wrapper JAR directly avoids cmd.exe/batch argument parsing on
    # Windows and does not depend on the Unix wrapper's executable bit.
    java = _executable(Path(result["jdk_root"]) / "bin", "java") if result["jdk_root"] else Path("java")
    command = [str(java), "-classpath", str(android / "gradle/wrapper/gradle-wrapper.jar"),
               "org.gradle.wrapper.GradleWrapperMain", "--no-daemon", "--console=plain",
               "--max-workers=2", "-Pandroid.builder.sdkDownload=false"]
    if offline:
        command.append("--offline")
    command.append(task)
    return {"status": result["status"], "task": task, "command": command,
            "cwd": str(android), "offline": offline, "executed": False,
            "blockers": result["blockers"], "preflight": result,
            "network_note": "Normal Gradle distribution/dependency resolution may download pinned dependencies when executed; SDK installation is disabled. --offline does not prevent a missing wrapper distribution from downloading."}


def run_gradle(root: str | Path | None = None, *, task: str = ":app:assembleDebug",
               timeout: int = 600, offline: bool = False,
               env: Mapping[str, str] | None = None) -> dict[str, Any]:
    if not 1 <= timeout <= MAX_COMMAND_SECONDS:
        raise ValueError(f"timeout must be between 1 and {MAX_COMMAND_SECONDS} seconds")
    plan = build_plan(root, task=task, offline=offline, env=env)
    if plan["status"] != "ready":
        return plan
    child_env = dict(os.environ if env is None else env)
    preflight = plan["preflight"]
    child_env["JAVA_HOME"] = preflight["jdk_root"]
    child_env["ANDROID_HOME"] = preflight["sdk_root"]
    child_env["ANDROID_SDK_ROOT"] = preflight["sdk_root"]
    execution = run_process(plan["command"], cwd=Path(plan["cwd"]), env=child_env, timeout=timeout)
    status = "timed_out" if execution["timed_out"] else "succeeded" if execution["exit_code"] == 0 else "failed"
    return {"status": status, "task": task, "executed": True, "execution": execution,
            "device_verified": False, "note": "Success means only that this Gradle task exited 0. It does not prove gameplay, an installed APK, or a device run."}


def _adb(root: str | Path | None, env: Mapping[str, str] | None) -> tuple[Path | None, dict[str, Any]]:
    selected_env = dict(os.environ if env is None else env)
    android = repo_root(root) / "MobilePort/android"
    sdk, source = discover_sdk(android, selected_env)
    binary = _executable(sdk / "platform-tools", "adb") if sdk else None
    if binary is None or not binary.is_file():
        return None, {"status": "blocked", "executed": False,
                      "blockers": ["SDK platform-tools/adb is missing; configure an installed Android SDK."], "sdk_source": source}
    return binary, selected_env


def parse_devices(output: str) -> list[dict[str, str]]:
    devices = []
    for line in output.splitlines():
        fields = line.strip().split()
        if len(fields) < 2 or fields[0] in {"List", "*", "adb:"}:
            continue
        if fields[1] not in {"device", "offline", "unauthorized", "recovery", "sideload", "bootloader", "no"}:
            continue
        devices.append({"serial": fields[0], "state": fields[1], "details": " ".join(fields[2:])})
    return devices


def devices(root: str | Path | None = None, *, env: Mapping[str, str] | None = None) -> dict[str, Any]:
    adb, info = _adb(root, env)
    if adb is None:
        return info
    execution = run_process([str(adb), "devices", "-l"], env=info, timeout=15)
    okay = execution["exit_code"] == 0 and not execution["timed_out"]
    return {"status": "ok" if okay else "failed", "executed": True,
            "devices": parse_devices(execution["output"]) if okay else [], "execution": execution}


def logcat(root: str | Path | None = None, *, serial: str, lines: int = 200,
           env: Mapping[str, str] | None = None) -> dict[str, Any]:
    if not SERIAL_PATTERN.fullmatch(serial):
        raise ValueError("An explicit device serial containing only letters, digits, dots, colons, brackets, underscores or hyphens is required.")
    if isinstance(lines, bool) or not isinstance(lines, int) or not 1 <= lines <= 2000:
        raise ValueError("lines must be an integer between 1 and 2000")
    listing = devices(root, env=env)
    if listing["status"] != "ok":
        return listing
    selected = next((device for device in listing["devices"] if device["serial"] == serial), None)
    if selected is None or selected["state"] != "device":
        return {"status": "blocked", "executed": False, "serial": serial,
                "blockers": ["Selected serial is not an online, authorized device."], "devices": listing["devices"]}
    adb, selected_env = _adb(root, env)
    assert adb is not None
    execution = run_process([str(adb), "-s", serial, "logcat", "-d", "-t", str(lines), "-v", "threadtime"],
                            env=selected_env, timeout=20)
    okay = execution["exit_code"] == 0 and not execution["timed_out"]
    return {"status": "ok" if okay else "failed", "executed": True,
            "serial": serial, "requested_lines": lines, "execution": execution}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, help="Explicit project root; default is based on this script, never the current directory.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="Inspect actual Gradle/CMake configuration without running programs")
    sub.add_parser("doctor", help="Check installed native prerequisites; never install them")
    for name in ("plan", "gradle"):
        command = sub.add_parser(name, help="Plan" if name == "plan" else "Execute a fixed debug Gradle task after preflight")
        command.add_argument("--task", choices=GRADLE_TASKS, default=GRADLE_TASKS[0])
        command.add_argument("--offline", action="store_true", help="Pass --offline to Gradle (wrapper bootstrap may still download its pinned distribution)")
        if name == "gradle":
            command.add_argument("--timeout", type=int, default=600)
    sub.add_parser("devices", help="Read adb devices -l")
    logs = sub.add_parser("logcat", help="Read a bounded logcat snapshot from an explicitly selected device")
    logs.add_argument("--serial", required=True)
    logs.add_argument("--lines", type=int, default=200)
    args = parser.parse_args(argv)
    try:
        if args.command == "status":
            result = inspect_project(args.repo_root)
        elif args.command == "doctor":
            result = doctor(args.repo_root)
        elif args.command == "plan":
            result = build_plan(args.repo_root, task=args.task, offline=args.offline)
        elif args.command == "gradle":
            result = run_gradle(args.repo_root, task=args.task, timeout=args.timeout, offline=args.offline)
        elif args.command == "devices":
            result = devices(args.repo_root)
        else:
            result = logcat(args.repo_root, serial=args.serial, lines=args.lines)
    except (OSError, ValueError) as exc:
        result = {"status": "error", "executed": False, "error": str(exc)}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] in {"ok", "ready", "inspected", "succeeded"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
