# Original source coverage and content developer commands

## Native Android agent tools

Run `python MobilePort/tools/android_devtools.py status` and `doctor` to inspect the checked-in Gradle/CMake configuration and installed native prerequisites. Use `plan --task :app:externalNativeBuildDebug` before requesting a native build, or `gradle --task :app:assembleDebug` to execute the debug APK task when preflight passes.

`configure_mcp.py --client android-studio|codex|cursor|claude` prints configuration for one selected client and the current host's paths; replace the alternatives with the client name. It never overwrites client settings. See [the local MCP server](../mcp/README.md) and [the Android Studio integration guide](../../docs/sld3-bgfx-android/13_ANDROID_STUDIO_MCP.md) for installation, transport selection, and device diagnostics.

## Source inventory and developer content packs

    python MobilePort/tools/generate_mobile_ledger.py
    python MobilePort/tools/generate_mobile_ledger.py --validate-only
    python MobilePort/tools/generate_editor_ledger.py
    python MobilePort/tools/dev_pack.py build --input <already-converted-data> --out <dev-output-dir> --pack-id zone-a
    python MobilePort/tools/dev_pack.py verify --pack <content-hash.pack> --manifest <content-hash.json>
    python -m unittest discover -s MobilePort/tests -v

Generated CSV/JSON reports are ignored by Git by default and have zero verified Android/iOS fields. The mobile ledger reads the 71 CSV shards under docs/godotport/generated/manifest and asserts the 59,351 baseline. Never edit the original checked-in shards to fake parity. The editor ledger reads actual RanSource Editor*.rc, resource.h and C++ message maps; it records candidates and unverified action handlers, not a running editor. Its completeness is limited by code scanning and must be reconciled against real original application menus, dialog initialization and runtime actions.

The dev pack tool **rejects raw legacy source/client roots, nonconverted extensions and LFS pointers** and emits deterministic zip archives with SHA-256 manifests for developer testing. Its manifest is deliberately marked `UNSIGNED_DEV_ONLY_RELEASE_BLOCKED`: it is *not* Ed25519-signed, cannot be published to production R2 as-is, and has no server entitlement, quota, promotion or rollback. Do not treat it as a production patcher.

See docs/sld3-bgfx-android/07_UNIFIED_EDITING_STUDIO.md, docs/sld3-bgfx-android/06_R2_CONTENT_DELIVERY.md and docs/sld3-bgfx-android/08_QUALITY_RELEASE_GATES.md.
