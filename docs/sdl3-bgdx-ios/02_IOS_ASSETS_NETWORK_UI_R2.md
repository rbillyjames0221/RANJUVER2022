# iOS-specific networking, R2 content storage, responsive UI and editor
Shared mandatory contracts are [Android authority](../sld3-bgfx-android/04_SERVER_AUTHORITY_PROTOCOL.md), [UI parity](../sld3-bgfx-android/05_MOBILE_UI_PARITY.md), [R2 manifest](../sld3-bgfx-android/06_R2_CONTENT_DELIVERY.md), [Studio editors](../sld3-bgfx-android/07_UNIFIED_EDITING_STUDIO.md). No separate iOS content IDs or independently invented protocol.

## Storage and offline/download
- App bundle is immutable: bundle only bootstrap and trusted keys; downloads go into app container `Application Support` for durable content, `Caches` for redownloadable packs, temporary staging for verified install and recovery journal. Respect file protection/encryption class policy, iCloud backup exclusion for redownloadable large packs, disk pressure and storage prompts.
- Use Apple URLSession for foreground HTTPS downloads and resume/range logic where practical; background transfer requires compatible URLSession configuration and **does not** imply arbitrary background game networking or allowed downloads after app termination in all circumstances. Network path changes via NWPathMonitor, no arbitrary raw system privileges.
- Same signed manifest schema, SHA-256, dependency closure and atomic activation. iOS Metal shader pack is **not** interchangeable with Android Vulkan/GLES; use same gameplay and mesh IR IDs with tested platform texture formats and Metal shader binaries.
- On fresh install show truthful data size and obtain consent before downloading substantial required content. Mobile data usage controls, Pause/Resume, checksum and low-storage recovery; do not include server configs or DB snapshots.

## Native UI/platform controls
- UIKit safe areas, Dynamic Type/legibility equivalent inside game options, VoiceOver accessibility where applicable, touch exploration, gestures, external keyboards/mouse/game controllers, text composition and emoji. SDL3 delivers input but does **not automatically** create accessible semantics for every custom bgfx UI; design a native accessibility bridge for interactive control tree.
- iPhone camera notch/island/home indicator and iPad Split View/window size must be tested; inventory/trade/GM confirmation actions need 44pt+ baseline targets in UIKit terms, configurable and usable in landscape.
- Handle keyboard/IME rect, memory warnings, app interrupted/background/suspended, audio interruption, push notification permissions (only if actually needed), account lifecycle and data/privacy requirements.
- Remote Studio authoring: mobile Safari/PWA UI or separately reviewed editor app; server-side converter and preview streaming, local edits only as encrypted draft and no direct live GM/SQL access.

## Original four-server compatibility
- Test iOS IPv6-only/NAT64 networks (Apple App Review 2.5.5) and mobile handoff/reconnect. If original IPv4 literal/client handshake blocks iOS, deploy a tested TLS/IPv6 gateway that retains original ServerLogin/Agent/Field/Session and server-side state transitions. A NAT64 assumption cannot fix hardcoded protocol addresses inside payloads.
- Preserve authoritative item/currency/skill/map/quest/PvP validation; iOS Metal renderer never changes gameplay rules.
- Protect credentials in iOS Keychain; no game passwords in asset cache, crash logs or R2 URLs. Server-approved session resume token policy and duplicate-session handling.

## Client installer distribution: iOS vs Android
Android direct APK HTTPS distribution through R2 can support sideloading subject to OS user consent and signing. **An iOS IPA hosted as a plain R2 file is not a valid unrestricted iPhone installation mechanism.** Use App Store or TestFlight for general distribution, or only authorized provisioned enterprise/ad hoc/MDM channels when eligible. R2 may retain signed release archives privately but iOS must use Apple's accepted install flow. All iOS in-app R2 downloads are **immutable, verified non-executable content**, not native app binary replacement. See [Android APK delivery](../sld3-bgfx-android/06_R2_CONTENT_DELIVERY.md).

## App Store red lines
Review current [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/): `2.5.2` limits downloaded code/feature-changing executable content; `2.5.5` requires IPv6; `4.2.3(i)` requires disclosure/permission for required additional resources. R2 downloads must remain **assets and data**, not bundled unreviewed native code, arbitrary executable scripts or an alternate app installer. Check intellectual-property ownership of original game resources and third-party libraries before distribution.

## iOS acceptance
Test on signed physical iPhone/iPad: first install, offline start, background downloader, interrupted power/network, low disk, NAT64-only hotspot, rotation/multitouch and controller, Metal captures and shaders, thermal pressure, suspend/reconnect with disposable original servers, content rollback. Evidence must cite app build SHA, SDK version, device, asset manifest hash, screenshots and network trace.
