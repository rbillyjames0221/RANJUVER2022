# Native RAN Mobile bootstrap — SDL 3.4.22 / bgfx / Android Studio

**Status: implementation scaffold, NOT a fully working RAN client or a verified APK.** The original D3D9 rendering, asset converters, protocol adapters, four-server integration, mobile UI and editors are specified in the documentation but **are not implemented by this bootstrap**.

This repository keeps the original source untouched. Android Studio project: **`MobilePort/android`**. C++ entrypoint: `MobilePort/src/main.cpp`. Build configuration: `MobilePort/CMakeLists.txt`.

## Reproducible toolchain baseline
- Android Studio, **JDK 17**, Gradle **8.13**, Android Gradle Plugin **8.13.2**, Android SDK **36**, NDK **28.2.13676358 (r28c)**, CMake **3.22.1** (a project starting point, verify packages).
- Native ABI **arm64-v8a**, API min 26 (product decision), target SDK 36.
- **SDL 3.4.22** is the required SDL3 baseline for Android and the iOS sibling, pinned to [`release-3.4.22`](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22). For Android, obtain the official [`SDL3-devel-3.4.22-android.zip`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-devel-3.4.22-android.zip), extract `SDL3-3.4.22.aar`, and copy/rename it to `MobilePort/android/app/libs/SDL3.aar`; Prefab must be enabled. A source-built AAR must use the same release tag. Keep SDLActivity, headers, and native libraries version-matched. Verify the release archive against the [recorded upstream digest](../docs/sld3-bgfx-android/REFERENCES.md), then record the extracted AAR SHA256 and SDL version separately. The AAR remains an external dependency. See the [SDL 3.4.22 Android guide](https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-android.md).
- **bgfx** integration is opt-in while vendors are pinned: configure `-DRAN_ENABLE_BGFX=ON` and paths `RAN_BGFX_LIB`, `RAN_BX_LIB`, `RAN_BIMG_LIB`, `RAN_BGFX_INCLUDE_DIR`, `RAN_BX_INCLUDE_DIR`, `RAN_BIMG_INCLUDE_DIR` using Android **arm64** builds of the same bgfx commit and dependencies. By default a **non-rendering SDL3 window** is provided solely to get the Java/NDK/SDL3 toolchain bootstrapped. Rendering on real devices is **NOT** tested; the bgfx path clears the window and does NOT yet render game scenes. A pinned bgfx source build, surface recreation and EGL/Vulkan renderer fallback remain pending.

## Open in Android Studio
1. Install the SDK, NDK r28c, CMake 3.22.1 and JDK17. Open the **MobilePort/android** directory.
2. Place the **SDL 3.4.22 Android AAR**, including SDLActivity and Prefab, in `app/libs/SDL3.aar` as described above. Verify the version and AAR checksum; the stable local filename alone does not enforce the SDL version. Do not place a desktop SDL DLL there.
3. Sync Gradle, build `:app:assembleDebug` for a connected arm64-v8a Android device. The repository includes Gradle build scripts but **no Gradle wrapper executable/JAR**; generate a wrapper using an installed Gradle 8.13 (`gradle wrapper --gradle-version 8.13`) or use IDE-provided Gradle configuration. Absence of the external SDL3 AAR blocks the native build.
4. When Android SDL3-only baseline works, build matching bgfx/bx/bimg Android static libraries, add the CMake cache paths and enable `RAN_ENABLE_BGFX=ON`; test ANativeWindow availability and renderer init on-device. Remove default-off before production release. Further work needs native surface lifecycle handling, Vulkan→GLES fallback and shaderc backend outputs.
5. Do not publish game builds until format/codec/UI/server/R2 gates are green.

## Android Studio and agent tooling

The [repo MCP server](mcp/README.md) and [native Android CLI](tools/android_devtools.py) inspect the actual Gradle/CMake configuration, report missing prerequisites, plan/run supported Gradle tasks, and read ADB diagnostics. External agents use stdio; Gemini inside Android Studio uses the server's loopback Streamable HTTP endpoint. See the [complete setup guide](../docs/sld3-bgfx-android/13_ANDROID_STUDIO_MCP.md) and [agent workflow](AGENTS.md).

This tooling does not supply an SDK, complete the missing wrapper, or convert the starter into a playable game. Its protocol tests and build/device evidence are tracked separately.

## Implemented developer tools
- `python MobilePort/tools/generate_mobile_ledger.py`: **reads all 71** checked-in source/client registry shards, validates all paths and emits one mobile-specific disposition row per original game file (expected baseline **59,351**) and JSON counts; no real conversion is claimed. Output goes into ignored `MobilePort/generated/`.
- `python MobilePort/tools/generate_editor_ledger.py`: creates one row per discovered Editor/GMTool source resource identifier and C++ command-handler candidate (with unverified status); compiles source file existence into an editor/feature coverage starter. This **does not implement or validate** editing behavior or map command routing.
- `python -m unittest discover -s MobilePort/tests -v`: stdlib tool tests. Not a substitute for device or original-server tests.

## Mobile authoring UI and converted-data pack demos
- [Android/iOS browser Studio draft prototype](studio-prototype/README.md): responsive 26-module draft workspace for MobNpc, ItemEdit, TextEdit, Effect, CharEffect, Character, Level, Skill, Quest, GM (read-only) and other documented tools; local JSON import/export and undo. **No legacy binary writer or trusted admin endpoint**.
- [Developer-only converted-content pack tool](tools/dev_pack.py): deterministic content-addressed ZIP pack and SHA-256 checker, refuses original client/server directories and executable/LFS pointer bytes, manifest explicitly **UNSIGNED_DEV_ONLY_RELEASE_BLOCKED**. Production R2 signing/publishing is not implemented.

## Required follow-on implementations
- `core/` portable original IDs, exact protocol framing/cipher/serializer and runtime actor view-models.
- Offline decoder/writer/IR+shader converter for all original formats from `RanClient/RAN EP7`; no raw LFS pointers or Win32 DLLs shipped.
- Actual bgfx world and VFX render queues, material/texture streams, skeleton/animation, water, weather and original UI ID registry.
- Original 4 server roles retained; proven server-authoritative validation and managed IPv6/TLS gateway when needed.
- Signed R2 pack manifest, hash-verified partial download, atomic activate and rollback; no executable code downloaded.
- Unified browser/mobile Studio: typed MobNpc/ItemEdit/TextEdit/Effect/CharEffect/Character/World/Skill/Quest/GM etc editors + independent original format readback and auth/RBAC.
- iOS Metal sibling CMake/Xcode project using **SDL 3.4.22** (`SDL3.xcframework` from that release or the same source tag) + physical Apple device evidence.

## Source of truth
[Android spec](../docs/sld3-bgfx-android/README.md) · [iOS spec](../docs/sdl3-bgdx-ios/README.md) · [original codebase](../docs/codebase/README.md) · [all-file registry](../docs/godotport/generated/manifest/README.md).

**Build/run validation:** no external AAR or bgfx libraries have been installed in this documentation task, so the bootstrap is checked-in source and build configuration, not proven compiled code.
