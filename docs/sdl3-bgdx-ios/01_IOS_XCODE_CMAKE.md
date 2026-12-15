# iOS platform integration: SDL 3.4.22 + bgfx Metal, Xcode, CMake
## Toolchain and deployment policy
- Build on a **Mac with supported Xcode**; iOS arm64 device target, optional iOS simulator separately. CMake Xcode generator `-DCMAKE_SYSTEM_NAME=iOS` and `-DCMAKE_OSX_ARCHITECTURES=arm64` for device; set signing team/profile/bundle ID/entitlements in Xcode and pipeline (never repo secrets). Store archives, dSYMs, symbol maps and toolchain versions.
- **SDL 3.4.22:** use `SDL3.xcframework` from the official [`SDL3-3.4.22.dmg`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-3.4.22.dmg) or build from [`release-3.4.22`](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22) (CMake integration still needs verification). Match Android's SDL version and keep headers/runtime aligned. Verify and record package/source identifiers using the [shared vendor pins](../sld3-bgfx-android/REFERENCES.md); include `SDL3/SDL_main.h` in the app entrypoint. UIKit/UIWindow integration and lifecycle callbacks; do not use Android SDLActivity or Linux GLX.
- bgfx: build pins for **Metal** using matching bx/bimg and shaderc toolchain; current bgfx supports iOS 16+. Validate native window handle / Metal layer requirements against the exact revision. A `UIWindow*` from `SDL_PROP_WINDOW_UIKIT_WINDOW_POINTER` is **not automatically** a CAMetalLayer; implement a tested UIView/CAMetalLayer bridge and make bgfx platform data match the backend's expected type.
- iOS packaging: embed/link architecture-compatible frameworks; no exposed mutable .app bundle writes. Bundle bootstrap assets/shaders, move downloaded data to Application Support or Caches. Avoid relying on JIT, downloading dylibs or loading unsigned plugins.

## CMake / Xcode skeleton
~~~cmake
cmake_minimum_required(VERSION 3.27)
project(RanMobileIOS LANGUAGES C CXX OBJCXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_OSX_DEPLOYMENT_TARGET "16.0" CACHE STRING "Minimum iOS")
# SDL version required: 3.4.22, pinned by verified framework/source provenance.
# find_package(SDL3 CONFIG REQUIRED) after verified xcframework/CMake integration.
# Define imported bgfx::bgfx from a tested Metal-capable build.
add_executable(RanMobileIOS MACOSX_BUNDLE
  client/App.cpp ios/PlatformSurface.mm ios/AppLifecycle.mm)
target_link_libraries(RanMobileIOS PRIVATE ran_core SDL3::SDL3 bgfx::bgfx
  "-framework UIKit" "-framework Metal" "-framework QuartzCore")
set_target_properties(RanMobileIOS PROPERTIES
  MACOSX_BUNDLE_GUI_IDENTIFIER "com.goldrankgames.ranmobile")
~~~
This describes required target edges. It is **not copy-paste complete** before `ran_core`, imports, SDL app startup, toolchain package config and asset catalog/signing are implemented. Do **not** use plain `.so`/Gradle AAR dependencies in iOS.

## Native render lifecycle
1. SDL3 window creation and event loop on main/UI thread, query `SDL_GetWindowProperties` for UIKit window.
2. Build/obtain correct Metal layer or view and initialize bgfx PlatformData per checked-out bgfx revision; use `bgfx::RendererType::Metal`, verify capabilities and `bgfx::init` result.
3. Handle safe-area inset, rotation, trait collection, external keyboards/controllers, display scale, high-DPI physical framebuffer dimensions, app background/foreground, thermal/memory warnings, GPU resource restoration.
4. Shader pipeline: original HLSL/fixed-function → audited shader IR → backend-specific bgfx shaderc Metal output; test per-pass depth/blend/order, dynamic lights and shader constants. No direct Android Vulkan shader binaries.
5. Gate an archive on device captures (at least Apple GPU family variety), UI, privacy/permissions, network reconnection and asset integrity; simulator rendering is not device signoff.

## Source compatibility checks
Portable C++ must have **no** Win32 `HANDLE/WNDPROC/OVERLAPPED`, MSVC-only packing assumptions, MFC `CString/CWnd`, D3DX types, old desktop Lua DLL runtime, ODBC/SQL Server native driver, Hackshield/DLL binary dependency or C++ ABI-dependent packet serialization. Keep server-side portions on Windows. For legacy packet layouts use bounded protocol-specific readers; no raw `reinterpret_cast` struct deserialization across architectures.

Upstream docs: https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-ios.md · https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-cmake.md · https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties · https://github.com/bkaradzic/bgfx · https://developer.apple.com/app-store/review/guidelines/.
