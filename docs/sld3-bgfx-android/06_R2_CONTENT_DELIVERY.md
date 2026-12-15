# Cloudflare R2 secure launcher / patcher / streaming content
## Goals
APK/AAB/IPA contains native signed executable, bootstrap UI, small shader fallback, trusted public-key pins and **minimum playable UI/placeholder content**. Large maps, animations, textures, voices and platform-specific shader packs are **immutable converted data** downloaded after explicit size/network consent. Never use R2 to hot-load new native code (.so/.dylib), executable scripts of unreviewed capability, or client secrets.

## Recommended topology
~~~text
RAN Studio publish (reviewed, deterministic source→IR→mobile packs)
   → offline SHA-256 per blob, dependency closure, format scan
   → store immutable objects in PRIVATE R2 staging
   → test release from isolated account/device
   → sign release manifest with offline signing key (Ed25519 recommended)
   → promote approved immutable objects to production R2 namespace
                ↓
HTTPS API: authenticated manifest, channels, entitlements, rollback metadata
                ↓
Android/iOS patcher
  verify pinned public key → compare installed manifest → plan download
  → selected R2 delivery path (public custom-domain CDN OR short-lived
     S3-endpoint presigned GET for private objects)
  → resumable chunk download → hash check → unpack in private staging
  → verify dependencies, atomic manifest pointer swap → play
~~~
**Do not conflate:** R2 presigned URLs only work with the `<account>.r2.cloudflarestorage.com` S3 API hostname, **not** custom domains. Public asset packs can use R2 **custom domain + Cloudflare cache/WAF** and immutable paths; `r2.dev` is rate-limited and for dev. Private content should use short-lived per-object presigned GET or authenticated Worker streaming/access checks. Public S3 signing credentials remain server-only.

## Proposed manifest contract (canonical serialization before signing)
~~~json
{
  "schema": 1,
  "channel": "stable",
  "build_id": "2026-12-05-example",
  "min_client_version": "0.1.0",
  "max_client_version": "0.x",
  "platform": "android-arm64-vulkan",
  "content_revision": "sha256-of-canonical-index",
  "issued_at": "ISO-8601",
  "expires_at": "ISO-8601",
  "packs": [
    {
      "id": "map-school-001",
      "sha256": "64-lowercase-hex",
      "bytes": 1234567,
      "download_bytes": 1234567,
      "url_path": "/v1/packs/<sha256>.pack",
      "depends_on": ["core-ui-001"],
      "compression": "zstd",
      "decompressed_bytes_limit": 2000000,
      "abi": "data-only",
      "shader_backend": "vulkan",
      "content_version": 1
    }
  ],
  "key_id": "release-key-1",
  "signature": "base64-ed25519-signature"
}
~~~
Numbers and filenames are **examples**, not measured asset sizes. Signed material should be *deterministic canonical JSON or CBOR* excluding `signature`; include channel and platform in signed payload. Native binary embeds only trusted public verification keys and pinned manifest endpoint. Use key rotation with dual-key compatibility and explicit revocation plan.

## Separate Android APK download through Cloudflare R2 (explicit installer flow)
**Yes:** a signed **Android APK** can be stored on R2 and downloaded over HTTPS by an Android browser for private testing or direct non-Play distribution; a Play-generated **AAB is not directly installable**. This is distinct from in-app converted **data-pack** downloads. Never silently install or execute the downloaded APK from an ordinary game client.

Proposed release objects (paths are **examples**, not configured buckets):
```text
<private-or-public-R2>/releases/android/0.1.0/ranmobile-0.1.0-arm64.apk
<private-or-public-R2>/releases/android/0.1.0/release.json
<private-or-public-R2>/v1/packs/sha256/<sha256>.pack
```
`release.json` includes `packageName`, `versionCode`, `versionName`, `abi`, `minSdk`, `apkBytes`, `apkSha256`, `signingCertificateSha256`, `releaseNotes`, `minServerProtocol`, `contentManifestUrl`, and **release metadata signature**. Sign APK with a properly protected keystore, use the same signing identity for updates, check compatibility/monotonic version code and stage to trusted testers before public promotion. Use a **custom domain CDN** for public immutable APK downloads or short-lived S3 endpoint presigned GET/Worker auth for private builds. Never use `r2.dev` as production origin.

Android visitor opens the project download site, chooses a compatible signed arm64 APK, receives a browser/system download, approves Android's **Install unknown apps** prompt if sideloading is allowed, then uses the OS installer. Android **does not silently install an update** without required platform/user authorization. Treat OS safety warnings and signing-cert mismatches as security failures, not prompts to disable protections. Publish checksums and official link, do not instruct people to bypass scanning. Prefer Google Play install/update where available and compliant. Android store policies and Play policy on self-updaters apply if a Play-distributed app is used.

**iOS does not support Android-style arbitrary `.ipa` installation from an R2 download link.** A signed IPA can be archived to private storage, but ordinary users need App Store/TestFlight (or an eligible and properly provisioned enterprise/ad hoc/MDM distribution flow). R2 still serves signed game data to the installed iOS app. See [iOS distribution note](../sdl3-bgdx-ios/02_IOS_ASSETS_NETWORK_UI_R2.md).

## First install and delta flow
1. Probe network and available app-private disk, display actual bytes to download and optional Wi-Fi-only mode; support user cancel. Core pack selection computed via transitive dependency closure and entitlement rules from authenticated API, not guessed filenames.
2. Fetch HTTPS manifest; validate TLS/server identity, signature, expiration, minimum app version, platform/backend, entitlement and anti-rollback policy. Reject rollback to revoked manifests unless explicit server-approved rollback with safe epoch handling.
3. Compare installed verified pack SHA-256 and sizes. Download missing packs in parallel **within measured concurrency and bandwidth budget**; use HTTP range/conditional requests when delivery path supports it. Use `ETag` as cache/resume hint, **never** as cryptographic authenticity substitute.
4. For each pack write `<id>.part` in staging, store resumable offset+expected size/sha and manifest revision in transactional journal. On retry, verify partial range + validators, handle server returning 200 instead of 206 by restarting cleanly. Enforce compressed/decompressed byte ceilings, entry counts and path sandbox; no ZIP slip/symlink escape.
5. Verify actual SHA-256 after completion **before** unpack/use; validate internal per-entry hashes and dependency graph; fsync/safe staged rename according to platform filesystem API. Only then atomically change `active_manifest` pointer. Keep prior known-good manifest/pack refs until successful startup.
6. Stream optional zones/costumes with prioritization around player position and latency; never allow terrain/collision mismatch across live map transitions. Gameplay collision and entity rules remain original ServerField authority.
7. On crash/power loss resume from journal; zero trust for stale downloads; garbage-collect only unreferenced packs after retention and disk pressure policy. Show progress by bytes, speed measured (not promised), retry status and available space.
8. Apply **native application updates via Play Store/App Store** only. Asset/schema incompatibilities require min app version gate and proper store release.

## Cache controls and privacy
Immutable path contains content hash → long-lived cache policy; mutable `manifest/stable` → short TTL or no-store and signature. CDN cache purge strategy for emergency revocation, and ability to move clients to prior signed manifest. Never cache per-user entitlement URLs publicly or leak session tokens in query logs. R2 keys stay in Worker/backend secrets; restricted write roles and audit object creation/promotion. Avoid client-side bucket listing.

## Cost/performance calculations
- Initial download `D = Σ compressed_pack_bytes + bootstrap`. If network effective throughput `R` bytes/s, theoretical minimum transfer time `T=D/R`; actual T includes TLS, retries, device I/O, decompression and CDN; no hard ETA promise.
- Peak staging storage `S ≥ installed_old + planned_new + largest_temp_unpack + journal`; use measured size + low-disk threshold. Batch in-place reuse only when verified.
- RAM/VRAM: `sum resident textures + geometry + CPU decode scratch + renderer transients + UI buffers`; do not load whole legacy archive. 2D full-mip texture overhead ≈ 4/3 base pixels, before allocator overhead.
- Network load `Egress ≈ active_installations × average_first_download + daily_active × average_delta`; CDN hit ratio affects origin request and egress costs. Calculate using current R2 pricing and real CDN statistics rather than fixed fabricated figures.

## Test matrix
Tampered manifest, expired key, wrong platform, wrong shader backend, old-client version, missing pack dependency, hash mismatch, 206 resume, 200 restart, 403 expired presign, 404 missing object, CDN stale response, 429/5xx exponential retry with jitter, interrupted install, low disk, offline-only mode, R2 outage, key rotation, rollback and device time skew.

Cloudflare docs: https://developers.cloudflare.com/r2/api/s3/presigned-urls/ · https://developers.cloudflare.com/r2/buckets/public-buckets/.
