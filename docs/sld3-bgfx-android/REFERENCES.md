# Vendor and source references

## SDL 3.4.22 baseline (verified 2026-12-14)

**Required version: SDL 3.4.22** for Android and iOS. Official release: [https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22). Pin the source to tag `release-3.4.22`, resolved to commit [`4efb4a0d95e8187a77f2574d197e6843e483c5bf`](https://github.com/libsdl-org/SDL/commit/4efb4a0d95e8187a77f2574d197e6843e483c5bf). Do not substitute a moving branch or `latest` artifact.

| Platform input | Official artifact | SHA-256 of the outer release artifact |
|---|---|---|
| Android AAR package | [`SDL3-devel-3.4.22-android.zip`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-devel-3.4.22-android.zip) | `803fe14168ce74c638b16a1188d845e893cc52f934795af4cd934861907c3907` |
| Apple framework package | [`SDL3-3.4.22.dmg`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-3.4.22.dmg) | `9f5e89a9280b25ed82fc74f647d56fc75e5aac10da3e79851db43c9725365231` |

These outer-file digests were read from the official GitHub release metadata; they are not hashes of extracted dependencies. Extract `SDL3-3.4.22.aar` from the Android package and copy/rename it to `MobilePort/android/app/libs/SDL3.aar`. Use `SDL3.xcframework` from the Apple package or build from the pinned source. Record extracted AAR/framework hashes separately at integration. Record the actual SDL header and runtime versions, both 3.4.22, in build/device evidence.

This document fixes the intended SDL dependency; automatic dependency acquisition/version enforcement and platform build validation remain implementation work. bgfx/bx/bimg and other dependencies still need their own compatible pins.

- SDL 3.4.22 Android host, AAR/Prefab, minimum build prerequisites: https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-android.md
- SDL 3.4.22 iOS Xcode/xcframework/SDL_main: https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-ios.md
- SDL 3.4.22 CMake and iOS system name: https://github.com/libsdl-org/SDL/blob/release-3.4.22/docs/README-cmake.md
- SDL 3.4.22 release packaging source: https://github.com/libsdl-org/SDL/blob/release-3.4.22/build-scripts/build-release.py

## Additional references (originally checked 2026-12-05)

These links describe upstream behavior; they do not pin the remaining dependencies. Record compatible versions and checksums in the actual build lockfile before release.

- SDL3 native handles (Android ANativeWindow, iOS UIWindow): https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties
- bgfx, supported Android Vulkan/GLES and iOS Metal, shaderc tool: https://github.com/bkaradzic/bgfx and https://bkaradzic.github.io/bgfx/
- bgfx overview: https://github.com/bkaradzic/bgfx/blob/master/docs/overview.rst
- Android Gradle externalNativeBuild/NDK CMake toolchain: https://developer.android.com/ndk/guides/cmake and https://developer.android.com/studio/projects/gradle-external-native-builds
- Cloudflare R2 S3 presigned URL GET/HEAD, no custom-domain presigning: https://developers.cloudflare.com/r2/api/s3/presigned-urls/
- Cloudflare R2 custom domain public bucket/cache vs rate-limited r2.dev: https://developers.cloudflare.com/r2/buckets/public-buckets/
- Apple App Review: no arbitrary downloaded code, IPv6-only and disclose first-run asset sizes: https://developer.apple.com/app-store/review/guidelines/
- Original RAN codebase: [repo source map](../codebase/README.md), [build graph](../codebase/generated/BUILD_INDEX.md), [rendering order](../codebase/RENDERING.md), [UI IDs](../codebase/content-reference/UI_CONTROL_INDEX.md), [protocol](../codebase/NETWORK_DATABASE.md), [59,351 file registry](../godotport/generated/manifest/README.md).
Research and proposals in these docs are **not** assertions that third-party dependencies have been fetched, legally cleared, built, or device-tested.
