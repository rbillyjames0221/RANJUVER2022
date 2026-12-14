# RAN SDL 3.4.22 + bgfx iOS port
**Status:** PLATFORM DESIGN ONLY; no Xcode archive, signed IPA, Apple device test or complete client conversion is represented as finished. **Naming:** the requested directory is `sdl3-bgdx-ios`; **bgfx** (not "bgdx") is the intended renderer.

This iOS plan is a **sibling platform of the same portable RAN mobile client** described in [Android master plan](../sld3-bgfx-android/README.md), **not** a separate reimplementation of gameplay, parsers, network messages or editors.

Read [01_IOS_XCODE_CMAKE.md](01_IOS_XCODE_CMAKE.md), [02_IOS_ASSETS_NETWORK_UI_R2.md](02_IOS_ASSETS_NETWORK_UI_R2.md), [03_IOS_PARITY_RELEASE.md](03_IOS_PARITY_RELEASE.md) and [source crosswalk](../sld3-bgfx-android/09_SOURCE_CROSSWALK.md).

The shared [MobilePort Android Studio/CMake starter](../../MobilePort/README.md) currently implements an SDL3 Android bootstrap only; the iOS Xcode project remains a documented design, not a generated IPA.

## SDL version baseline — updated 2026-12-14

Use **SDL 3.4.22**, matching Android and pinned to [`release-3.4.22`](https://github.com/libsdl-org/SDL/releases/tag/release-3.4.22). Use `SDL3.xcframework` from [`SDL3-3.4.22.dmg`](https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-3.4.22.dmg) or build it from the same source tag. Headers and linked runtime must match this release. See the [shared artifact/source pins](../sld3-bgfx-android/REFERENCES.md) and [iOS integration guide](01_IOS_XCODE_CMAKE.md). Framework integration, Xcode compilation, signing, and physical-device proof remain pending.

## Required common interfaces
`IWindowSurface`, `IGraphicsDevice`, `IContentStore`, `IInputAdapter`, `IFileSystem`, `ITransport`, `IAudioDevice`, `IRuntimePlatform`, `IEditorPreview`. Platform-specific code implements surfaces/storage/push/background/IME; platform-neutral code owns original IDs, input actions, replica state, packet codec, resource IR, VFX schemas and UI semantics.

**Authoritative service topology unchanged:** four original server roles stay Windows/server side; iPhone/iPad is an untrusted client. Network compatibility must be proven, especially IPv6-only/NAT64 and app suspend/resume. iOS graphics target bgfx **Metal**, not Vulkan/D3D9. All proprietary original client files still need format-aware offline conversion. A phone/tablet-friendly Studio PWA is an editor client, not a reason to ship privileged GM logic or raw SQL into the App Store app.

## Apple-specific must-not-assume
- Apple device compilation/signing requires macOS+Xcode and appropriate signing credentials. Cannot validate iOS merely from Android CI.
- The SDL 3.4.22 iOS documentation recommends `SDL3.xcframework`; integration with bgfx Metal requires native UIView/CAMetalLayer surface proof.
- bgfx current documentation lists iOS/iPadOS/tvOS **16.0+** platform support; validate pinned bgfx release and deployment minimum, regardless of SDL3's separately lower minimum.
- App Store rules on downloadable code, account auth, review access, supplemental asset downloads and IPv6 must be reviewed. R2 is for **content/data**, never remote native code.
- `RAN EP7` assets may be licensed/third-party. App Store review/legal ownership checks are independent of technical conversion.

Cross-platform completion is **E5 device evidence per platform**, not a successful cross-compile.
