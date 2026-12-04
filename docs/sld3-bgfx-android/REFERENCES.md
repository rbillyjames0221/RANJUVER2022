# Vendor and source references (checked 2026-12-05)
These links provide upstream behavior; they are not pins. Record version/tag/commit hash and compatible toolchain versions in the actual build lockfile before release.
- SDL3 Android host, .aar/Prefab, minimum build prerequisites: https://wiki.libsdl.org/SDL3/README-android
- SDL3 iOS Xcode/xcframework/SDL_main: https://wiki.libsdl.org/SDL3/README-ios
- SDL3 CMake and iOS system name: https://wiki.libsdl.org/SDL3/README-cmake
- SDL3 native handles (Android ANativeWindow, iOS UIWindow): https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties
- bgfx, supported Android Vulkan/GLES and iOS Metal, shaderc tool: https://github.com/bkaradzic/bgfx and https://bkaradzic.github.io/bgfx/
- bgfx overview: https://github.com/bkaradzic/bgfx/blob/master/docs/overview.rst
- Android Gradle externalNativeBuild/NDK CMake toolchain: https://developer.android.com/ndk/guides/cmake and https://developer.android.com/studio/projects/gradle-external-native-builds
- Cloudflare R2 S3 presigned URL GET/HEAD, no custom-domain presigning: https://developers.cloudflare.com/r2/api/s3/presigned-urls/
- Cloudflare R2 custom domain public bucket/cache vs rate-limited r2.dev: https://developers.cloudflare.com/r2/buckets/public-buckets/
- Apple App Review: no arbitrary downloaded code, IPv6-only and disclose first-run asset sizes: https://developer.apple.com/app-store/review/guidelines/
- Original RAN codebase: [repo source map](../codebase/README.md), [build graph](../codebase/generated/BUILD_INDEX.md), [rendering order](../codebase/RENDERING.md), [UI IDs](../codebase/content-reference/UI_CONTROL_INDEX.md), [protocol](../codebase/NETWORK_DATABASE.md), [59,351 file registry](../godotport/generated/manifest/README.md).
Research and proposals in these docs are **not** assertions that third-party dependencies have been fetched, legally cleared, built, or device-tested.
