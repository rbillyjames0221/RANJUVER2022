"""Native-tool preflight, path handling, fixed command and failure regressions."""
from __future__ import annotations

import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile


MOBILE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("android_devtools_under_test", MOBILE / "tools/android_devtools.py")
assert SPEC and SPEC.loader
tools = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tools)


def aar_fixture(path: Path, version: str = "3.4.22", *, header_version: str | None = None,
                arm64: bool = True, classes: bool = True) -> None:
    """Minimal inspection fixture, deliberately not a runnable SDK or library."""
    path.parent.mkdir(parents=True, exist_ok=True)
    header = header_version or version
    class_bytes = io.BytesIO()
    with zipfile.ZipFile(class_bytes, "w") as jar:
        if classes:
            jar.writestr("org/libsdl/app/SDLActivity.class", b"\xca\xfe\xba\xbe" + bytes(8))
    elf = bytearray(20)
    elf[:6] = b"\x7fELF\x02\x01"
    elf[18:20] = (183 if arm64 else 62).to_bytes(2, "little")
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("prefab/prefab.json", json.dumps({"name": "SDL3", "version": version, "schema_version": 2}))
        archive.writestr("prefab/modules/SDL3/module.json", json.dumps({"export_libraries": [":SDL3-shared"]}))
        archive.writestr("prefab/modules/SDL3-Headers/include/SDL3/SDL_version.h",
                         "\n".join(f"#define SDL_{name}_VERSION {value}" for name, value in zip(("MAJOR", "MINOR", "MICRO"), header.split("."))))
        archive.writestr("prefab/modules/SDL3-shared/libs/android.arm64-v8a/abi.json", '{"abi":"arm64-v8a"}')
        archive.writestr("prefab/modules/SDL3-shared/libs/android.arm64-v8a/libSDL3.so", elf)
        archive.writestr("classes.jar", class_bytes.getvalue())


def write(path: Path, text: str = "fixture") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def successful_probe(command, **_kwargs):
    compiler = "javac" in Path(command[0]).name
    return {"command": list(command), "exit_code": 0, "timed_out": False,
            "output": "javac 21.0.6" if compiler else 'openjdk version "21.0.6"',
            "output_truncated": False, "error": None, "duration_seconds": 0.01}


class ProjectFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repository with spaces"
        self.android = self.root / "MobilePort/android"
        for name in ("CMakeLists.txt", "src/main.cpp", "android/settings.gradle.kts",
                     "android/build.gradle.kts", "android/app/build.gradle.kts",
                     "android/gradle/wrapper/gradle-wrapper.properties"):
            target = self.root / "MobilePort" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(MOBILE / name, target)
        self.env = {"HOME": str(Path(self.temp.name) / "empty-home"), "PATH": ""}

    def complete_prerequisites(self):
        self.sdk = Path(self.temp.name) / "Android SDK"
        self.jdk = Path(self.temp.name) / "JDK 21"
        self.env.update(ANDROID_HOME=str(self.sdk), JAVA_HOME=str(self.jdk))
        for name in ("gradlew", "gradlew.bat", "gradle/wrapper/gradle-wrapper.jar"):
            write(self.android / name)
        for name in ("java", "javac"):
            write(tools._executable(self.jdk / "bin", name))
        write(self.sdk / "platforms/android-36/android.jar")
        write(self.sdk / "build-tools/35.0.0/source.properties", "Pkg.Revision=35.0.0")
        for name in ("aapt2", "zipalign"):
            write(tools._executable(self.sdk / "build-tools/35.0.0", name))
        ndk = self.sdk / "ndk/28.2.13676358"
        write(ndk / "source.properties", "Pkg.Revision = 28.2.13676358")
        write(ndk / "build/cmake/android.toolchain.cmake")
        write(tools._executable(ndk / "toolchains/llvm/prebuilt/fixture-host/bin", "clang"))
        write(self.sdk / "cmake/3.22.1/source.properties", "Pkg.Revision=3.22.1")
        write(tools._executable(self.sdk / "cmake/3.22.1/bin", "cmake"))
        aar_fixture(self.android / "app/libs/SDL3.aar")


class ParsingTests(unittest.TestCase):
    def test_escaped_local_properties_windows_paths(self):
        props = tools.parse_properties("# comment\nsdk.dir=C\\:\\\\Users\\\\Billy\\ James\\\\AppData\\\\Local\\\\Android\\\\Sdk\nkey=value\\\n continued\n")
        self.assertEqual(r"C:\Users\Billy James\AppData\Local\Android\Sdk", props["sdk.dir"])
        self.assertEqual("valuecontinued", props["key"])

    def test_java_version_forms_and_legacy_runtime(self):
        for output, expected in (("javac 21.0.2", 21), ('openjdk version "17.0.14"', 17),
                                 ("openjdk 21.0.5 2024-10-15", 21), ('java version "1.8.0_333"', 8)):
            self.assertEqual(expected, tools.java_major(output))
        self.assertIsNone(tools.java_major("unable to start java"))

    def test_default_root_does_not_use_working_directory(self):
        with patch.object(Path, "cwd", return_value=Path("/unrelated")):
            self.assertEqual(MOBILE.parent, tools.repo_root())

    def test_parse_adb_states_and_ignore_daemon_output(self):
        output = "* daemon started successfully\nList of devices attached\nemulator-5554 device product:test model:Test\nABC unauthorized\nxyz offline\n"
        self.assertEqual(["device", "unauthorized", "offline"], [x["state"] for x in tools.parse_devices(output)])


class PreflightTests(ProjectFixture):
    def test_inspects_actual_baseline_and_detects_changed_pin(self):
        report = tools.inspect_project(self.root)
        self.assertEqual("inspected", report["status"])
        self.assertEqual("OFF", report["configured"]["bgfx_default"])
        app = self.android / "app/build.gradle.kts"
        app.write_text(app.read_text().replace('ndkVersion = "28.2.13676358"', 'ndkVersion = "29.0.0"'))
        changed = tools.inspect_project(self.root)
        self.assertEqual("blocked", changed["status"])
        self.assertIn("ndk=", " ".join(changed["blockers"]))

    def test_missing_dependencies_are_blocked_without_build(self):
        with patch.object(tools, "run_process") as execute:
            report = tools.run_gradle(self.root, env=self.env)
        self.assertEqual("blocked", report["status"])
        self.assertIs(report["executed"], False)
        self.assertTrue(any("gradle-wrapper.jar" in blocker for blocker in report["blockers"]))
        execute.assert_not_called()

    def test_local_sdk_setting_wins_even_if_invalid(self):
        write(self.android / "local.properties", "sdk.dir=missing-sdk")
        self.env["ANDROID_HOME"] = str(Path(self.temp.name) / "different-sdk")
        sdk, source = tools.discover_sdk(self.android, self.env)
        self.assertEqual((self.android / "missing-sdk").resolve(), sdk)
        self.assertEqual("local.properties sdk.dir", source)

    def test_jdk_21_is_accepted_and_sdk_packages_remain_pinned(self):
        self.complete_prerequisites()
        with patch.object(tools, "run_process", side_effect=successful_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertEqual("ready", report["status"], report["blockers"])
        self.assertEqual(21, next(c for c in report["checks"] if c["name"] == "jdk")["java_major"])
        write(self.sdk / "ndk/28.2.13676358/source.properties", "Pkg.Revision=29.0.0")
        with patch.object(tools, "run_process", side_effect=successful_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertEqual("blocked", report["status"])
        self.assertIn("android_ndk", " ".join(report["blockers"]))

    def test_java_runtime_without_matching_compiler_does_not_pass(self):
        self.complete_prerequisites()
        def mixed_probe(command, **kwargs):
            result = successful_probe(command, **kwargs)
            if "javac" in Path(command[0]).name:
                result["output"] = "javac 11.0.25"
            return result
        with patch.object(tools, "run_process", side_effect=mixed_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertEqual("blocked", report["status"])
        self.assertIn("jdk:", " ".join(report["blockers"]))

    def test_cmake_must_be_in_the_sdk_with_matching_metadata(self):
        self.complete_prerequisites()
        write(self.sdk / "cmake/3.22.1/source.properties", "Pkg.Revision=4.0.0")
        with patch.object(tools, "run_process", side_effect=successful_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertIn("android_cmake:", " ".join(report["blockers"]))

    def test_jdk24_is_not_supported_by_pinned_gradle(self):
        self.complete_prerequisites()
        def newer_probe(command, **kwargs):
            result = successful_probe(command, **kwargs)
            result["output"] = result["output"].replace("21.0.6", "24.0.1")
            return result
        with patch.object(tools, "run_process", side_effect=newer_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertIn("jdk:", " ".join(report["blockers"]))

    def test_build_tools_missing_is_blocked_and_explicit_version_is_honored(self):
        self.complete_prerequisites()
        shutil.rmtree(self.sdk / "build-tools")
        with patch.object(tools, "run_process", side_effect=successful_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertIn("android_build_tools:", " ".join(report["blockers"]))
        app = self.android / "app/build.gradle.kts"
        app.write_text(app.read_text().replace("compileSdk = 36", 'compileSdk = 36\n    buildToolsVersion = "36.0.0"'))
        write(self.sdk / "build-tools/36.0.0/source.properties", "Pkg.Revision=36.0.0")
        for name in ("aapt2", "zipalign"):
            write(tools._executable(self.sdk / "build-tools/36.0.0", name))
        with patch.object(tools, "run_process", side_effect=successful_probe):
            report = tools.doctor(self.root, env=self.env)
        self.assertEqual("ready", report["status"], report["blockers"])


class AarTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "SDL3.aar"

    def test_version_prefab_arm64_and_java_class_are_inspected(self):
        aar_fixture(self.path)
        result = tools.inspect_aar(self.path)
        self.assertEqual("ok", result["status"])
        self.assertEqual(64, len(result["sha256"]))
        self.assertFalse(result["runtime_version_verified"])

    def test_wrong_version_headers_architecture_and_classes_block(self):
        for options in ({"version": "3.4.20"}, {"header_version": "3.4.18"}, {"arm64": False}, {"classes": False}):
            with self.subTest(options=options):
                aar_fixture(self.path, **options)
                self.assertEqual("mismatch", tools.inspect_aar(self.path)["status"])

    def test_invalid_archive_and_missing_file_are_reported(self):
        self.assertEqual("missing", tools.inspect_aar(self.path)["status"])
        self.path.write_bytes(b"not a zip")
        self.assertEqual("mismatch", tools.inspect_aar(self.path)["status"])

    def test_non_object_metadata_returns_mismatch_instead_of_crashing(self):
        for entry in ("prefab/prefab.json", "prefab/modules/SDL3/module.json",
                      "prefab/modules/SDL3-shared/libs/android.arm64-v8a/abi.json"):
            with self.subTest(entry=entry):
                aar_fixture(self.path)
                with zipfile.ZipFile(self.path) as original:
                    contents = {name: original.read(name) for name in original.namelist()}
                contents[entry] = b"[]"
                with zipfile.ZipFile(self.path, "w") as modified:
                    for name, data in contents.items():
                        modified.writestr(name, data)
                self.assertEqual("mismatch", tools.inspect_aar(self.path)["status"])


class CommandTests(ProjectFixture):
    def test_unknown_release_and_shell_tasks_are_rejected_before_execution(self):
        with patch.object(tools, "run_process") as execute:
            for task in ("clean", ":app:assembleRelease", "installDebug", "tasks; echo hello", "--help"):
                with self.subTest(task=task), self.assertRaises(ValueError):
                    tools.run_gradle(self.root, task=task, env=self.env)
            execute.assert_not_called()

    def test_plan_preserves_space_paths_as_argv_and_does_not_execute_gradle(self):
        self.complete_prerequisites()
        with patch.object(tools, "run_process", side_effect=successful_probe) as execute:
            plan = tools.build_plan(self.root, task=":app:externalNativeBuildDebug", env=self.env)
        self.assertEqual("ready", plan["status"])
        self.assertFalse(plan["executed"])
        self.assertEqual(str(tools._executable(self.jdk / "bin", "java")), plan["command"][0])
        self.assertIn(str(self.android / "gradle/wrapper/gradle-wrapper.jar"), plan["command"])
        self.assertEqual(":app:externalNativeBuildDebug", plan["command"][-1])
        self.assertIn("--max-workers=2", plan["command"])
        self.assertEqual(2, execute.call_count)  # only java/javac version probes

    def test_gradle_nonzero_exit_is_failure_and_receives_selected_environment(self):
        self.complete_prerequisites()
        calls = []
        def runner(command, **kwargs):
            calls.append((command, kwargs))
            result = successful_probe(command, **kwargs)
            if "org.gradle.wrapper.GradleWrapperMain" in command:
                result.update(exit_code=1, output="Could not resolve pinned dependency")
            return result
        with patch.object(tools, "run_process", side_effect=runner):
            result = tools.run_gradle(self.root, env=self.env)
        self.assertEqual("failed", result["status"])
        self.assertTrue(result["executed"])
        self.assertFalse(result["device_verified"])
        self.assertEqual(str(self.sdk), calls[-1][1]["env"]["ANDROID_HOME"])
        self.assertEqual(str(self.jdk), calls[-1][1]["env"]["JAVA_HOME"])

    def test_logcat_requires_safe_explicit_online_serial(self):
        for serial in ("", "-s", "phone;id", "phone with spaces", "phone\nlogcat"):
            with self.subTest(serial=serial), self.assertRaises(ValueError):
                tools.logcat(self.root, serial=serial, env=self.env)
        with patch.object(tools, "devices", return_value={"status": "ok", "devices": [{"serial": "ABC", "state": "unauthorized"}]}):
            result = tools.logcat(self.root, serial="ABC", env=self.env)
        self.assertEqual("blocked", result["status"])
        self.assertFalse(result["executed"])

    def test_logcat_uses_fixed_arguments_and_line_bound(self):
        for lines in (0, 2001, True):
            with self.assertRaises(ValueError):
                tools.logcat(self.root, serial="emulator-5554", lines=lines, env=self.env)
        with patch.object(tools, "devices", return_value={"status": "ok", "devices": [{"serial": "emulator-5554", "state": "device"}]}), \
                patch.object(tools, "_adb", return_value=(Path("/sdk/adb"), self.env)), \
                patch.object(tools, "run_process", side_effect=successful_probe) as execute:
            result = tools.logcat(self.root, serial="emulator-5554", lines=100, env=self.env)
        self.assertEqual("ok", result["status"])
        self.assertEqual(["/sdk/adb", "-s", "emulator-5554", "logcat", "-d", "-t", "100", "-v", "threadtime"], execute.call_args.args[0])


class ProcessTests(unittest.TestCase):
    def test_actual_subprocess_nonzero_and_output_bound(self):
        result = tools.run_process([sys.executable, "-c", "import sys; print('x'*100000); sys.exit(7)"], output_limit=1024)
        self.assertEqual(7, result["exit_code"])
        self.assertTrue(result["output_truncated"])
        self.assertLessEqual(len(result["output"].encode("utf-8")), 1024)

    def test_timeout_terminates_owned_process(self):
        result = tools.run_process([sys.executable, "-c", "import time; time.sleep(10)"], timeout=1)
        self.assertTrue(result["timed_out"])
        self.assertNotEqual(0, result["exit_code"])
        self.assertLess(result["duration_seconds"], 5)

    def test_missing_executable_is_structured_failure(self):
        result = tools.run_process(["/definitely/missing/ran-android-tool"])
        self.assertIsNone(result["exit_code"])
        self.assertIn("FileNotFoundError", result["error"])


if __name__ == "__main__":
    unittest.main()
