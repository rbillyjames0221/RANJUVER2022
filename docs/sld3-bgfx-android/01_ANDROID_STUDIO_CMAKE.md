# Android Studio + SDL 3.4.22 + bgfx + CMake build design
## Intent
**Native C++20 mobile client; SDL3 supplies app host/events/input/audio/platform abstractions, bgfx supplies GPU rendering; content conversion and network codec live in independent libraries.** Keep the four original Windows servers separate. Original `RanSource/RanOnline.sln` remains authoritative for legacy build comparisons; avoid direct compilation of MFC, DX9, DXUT, Windows OVERLAPPED/ODBC and Win32 UI in the APK.

## Supported configuration proposal (verify at integration)
- **SDL 3.4.22**, exact upstream tag [`release-3.4.22`](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22), is the required version for Android and the shared mobile platform. Use the same release for Java classes, native libraries, and headers. Pin source builds to this tag and verify release packages with the [recorded source/artifact identifiers](REFERENCES.md).
- Android Studio with SDK Manager; **NDK r28c+**, SDK tools matching the [SDL 3.4.22 Android guidance](https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-android.md); CMake 3.27+ as a project choice; Android Gradle Plugin / Kotlin DSL versions locked together in Gradle version catalog before building. Do not leave moving `latest` aliases in CI.
- **Target arm64-v8a first**; optional x86_64 emulator for smoke; evaluate armeabi-v7a only if product telemetry and dependencies justify support. Set `minSdk=26` as a *product decision*, not SDL's minimum (SDL3 supports API 21). `compileSdk` and `targetSdk` follow current store requirements and plugin compatibility; pin after actual dependency build.
- Renderer Android: bgfx **Vulkan first when driver + required GPU features pass; OpenGLES 3.0 fallback**. Probe via `bgfx::getCaps` and renderer init tests, not Android version alone. No D3D renderer on Android. Shader outputs per backend: Vulkan SPIR-V, GLES GLSL/ES; compile with pinned bgfx shaderc and shader profile, ship variants with signatures.
- Android ABI NativeActivity/JNI host: use the **official SDL 3.4.22 `android-project`**, or the SDL 3.4.22 Android AAR + Prefab, **not both simultaneously**. SDLActivity (subclass rather than editing generated core) owns pause/resume/surface. JNI library named `main` as SDL template expects.
- third-party dependencies must have pinned revisions, license checks, symbol/ABI validation (bgfx/bx/bimg), and automated verified download/builds. Do not pack Win32 Tik DirectX libs or legacy game/auth DLLs.

## Proposed tree (design; do not claim it already builds)
~~~text
MobilePort/
  CMakeLists.txt
  cmake/Dependencies.cmake, AndroidOptions.cmake
  client/ App.cpp, PlatformSurface.cpp, SceneRenderer.cpp, ContentStore.cpp,
          ProtocolClient.cpp, UI/*.cpp, game/*.cpp, shader/*.sc
  core/   asset_ir/, legacy_codec/, math/, events/, ids/, network/
  tools/  importers/, assetlint/, shader-build/, pack-builder/
  android/
    settings.gradle.kts; build.gradle.kts
    app/build.gradle.kts
    app/src/main/AndroidManifest.xml
    app/src/main/java/<applicationId>/RanActivity.kt
    app/src/main/assets/bootstrap.json
    app/libs/SDL3.aar (SDL3-3.4.22.aar from the verified release ZIP, renamed locally)
  ios/ CMakeLists.txt, Info.plist, platform/Surface.mm
  studio/ (server-hosted content editors; not inside game APK)
~~~

## CMake target topology
~~~cmake
cmake_minimum_required(VERSION 3.27)
project(RanMobile LANGUAGES C CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(ran_math STATIC core/math/Coordinates.cpp)
add_library(ran_codec STATIC core/legacy_codec/PacketCodec.cpp)
add_library(ran_content STATIC core/asset_ir/ContentIndex.cpp)
add_library(ran_game STATIC client/game/Replica.cpp)
target_link_libraries(ran_game PUBLIC ran_math ran_codec ran_content)

# SDL 3.4.22 via the verified Android AAR/Prefab or matching platform package.
# Artifact/tag verification enforces the version; package discovery alone does not.
find_package(SDL3 CONFIG REQUIRED)
# bgfx must come from a verified/pinned vendor build; target names depend
# on the chosen packaging. Define/verify an imported target bgfx::bgfx
# and link bx/bimg transitively; do NOT assume a random CMake export.
if(ANDROID)
  add_library(main SHARED client/App.cpp client/PlatformSurface.cpp)
  set(app_target main)
else()
  add_executable(ranmobile client/App.cpp client/PlatformSurface.cpp)
  set(app_target ranmobile)
endif()
target_link_libraries(${app_target} PRIVATE ran_game SDL3::SDL3 bgfx::bgfx)
~~~
This conceptual example assumes the declared project source files exist and a compatible `bgfx::bgfx` imported target has actually been configured. **It is not a standalone build.** See the actual [MobilePort/CMakeLists.txt](../../MobilePort/CMakeLists.txt), [Android Studio Gradle project](../../MobilePort/android/app/build.gradle.kts) and [platform entrypoint](../../MobilePort/src/main.cpp); the scaffold uses an SDL3-only option until real bgfx libraries are supplied.

## Gradle ↔ native handshake
~~~kotlin
android {
    namespace = "com.goldrankgames.ranmobile"
    compileSdk = /* pinned SDK level */
    defaultConfig {
        applicationId = "com.goldrankgames.ranmobile"
        minSdk = 26
        targetSdk = /* pinned approved store level */
        ndk { abiFilters += listOf("arm64-v8a") }
        externalNativeBuild {
            cmake { arguments += listOf("-DRAN_MOBILE_CLIENT=ON") }
        }
    }
    buildFeatures { prefab = true }
    externalNativeBuild {
        cmake { path = file("../../CMakeLists.txt") }
    }
}
dependencies {
   implementation(files("libs/SDL3.aar")) // Verified SDL 3.4.22 AAR, renamed locally
}
~~~
For the AAR path, download [`SDL3-devel-3.4.22-android.zip`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-devel-3.4.22-android.zip), verify the outer archive checksum, and copy its `SDL3-3.4.22.aar` to `MobilePort/android/app/libs/SDL3.aar`. Record the extracted AAR hash separately. Prefab metadata, SDLActivity, headers, and native libraries must all match 3.4.22. The local filename and `find_package` call do not enforce this pin; automated artifact/version verification is a required build follow-up.

These are **architecture snippets with placeholders**. Android Studio should import a complete Gradle project with real pinned versions and SDL3 AAR, and packaging must avoid duplicate `libSDL3.so` or mismatched C++ standard libraries. The authoritative Android NDK toolchain is `<NDK>/build/cmake/android.toolchain.cmake` (Gradle configures it). CI: Android ARM64 debug/release, symbol stripping for release with separate symbols, ABI inspection, dependency SBOM, APK/AAB signing, install/start/login checks and asset integrity smoke tests.

## Platform window + renderer
1. SDL3 `SDL_Init`; create renderer-free `SDL_Window`; obtain `SDL_GetWindowProperties` *on main thread*. Android `SDL_PROP_WINDOW_ANDROID_WINDOW_POINTER` supplies `ANativeWindow*`; do not guess that the EGLSurface is the native window.
2. Before `bgfx::init`, fill `bgfx::PlatformData.nwh` with the native window. Choose requested renderer type (Vulkan or GLES) based on capability and fallbacks; reject uninitialized/null window. Match native lifecycle with bgfx init/shutdown.
3. On `SDL_EVENT_WINDOW_RESIZED`, surface unavailable/restored, orientation, pause/resume and low-memory notifications, synchronize rendering safely; `bgfx::reset(width,height, flags)` only when valid and nonzero. Screen dimensions in physical pixels; UI in dp/scale with safe insets. Never persist a destroyed Android native surface pointer.
4. Poll SDL events, process network snapshots independently, schedule bounded fixed simulation/prediction and variable interpolation, render ordered bgfx view IDs, `bgfx::frame()`. Profile calls and frame pacing.
5. Android storage: app-private internal files for packs, partial downloads in staging, atomic version switch; Android HTTP downloader/service handles device network changes; request no broad external storage permission.

## Explicit alternatives and blockers
- SDL 3.4.22 built from `release-3.4.22` source vs its release AAR/Prefab: choose **one** and pin with checksums.
- bgfx does not load `.x`/`.wld`/`.egp` natively; source converters mandatory.
- Renderer surface concurrency + Metal/Vulkan driver integration require native device builds; avoid claiming cross-compilation proves correctness.
- Original `GameClientWndD3d` device restore code is not portable, but its semantic resource lifetime and scene order provide fixtures.
- Android server socket compatibility is **unverified** until original protocol packet format and handshake have byte fixtures. Never copy Windows socket HANDLE logic directly.

## Original code anchors
`RanSource/GameClient/GameClientWndD3d.cpp`; `RanSource/Lib_Client/DxGlobalStage.cpp` / `DxGameStage.cpp`; `RanSource/Lib_Engine/DxFrame/d3dapp.cpp`; `RanSource/Lib_Engine/DxCommon/DxViewPort.cpp`; `RanSource/Lib_Network/s_NetClient*`.

Upstream: https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-android.md · https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties · https://developer.android.com/ndk/guides/cmake · https://github.com/bkaradzic/bgfx (view current branch before pinning).
