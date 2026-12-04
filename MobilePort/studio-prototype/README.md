# Browser/mobile RAN Studio local draft prototype

Open with any static web server, for example:

    cd MobilePort/studio-prototype
    python -m http.server 8090

Then browse http://localhost:8090 (on phone, serve over a trusted LAN HTTPS endpoint if needed). The UI is responsive for Android/iOS browsers, supports typed **draft record editing**, add/duplicate/delete, draft persistence in browser localStorage, undo, JSON import/export, and includes source-based modules for every named original editor plus dedicated Effect and CharEffect.

**It is not an original RAN binary importer/writer, an actual effect renderer, a GM console, a live server editor, or an audited publishing backend.** The data is only `ran-studio-mobile-draft-v1` working JSON; it is not automatically valid .egp/.effskin/.wld/.chf etc. Field sets are provisional UI schemas, not discovered original struct definitions. No login, access control, Cloudflare R2 upload, server-side persistence or multiplayer authority is present. The GM/admin section is intentionally read-only.

This frontend is deliberately independent of the original Windows MFC / Direct3D9 toolchain. Real authoring parity requires source-derived serializers, versioned typed IR, sandboxed server converters, preview workers, approval, RBAC, legacy-editor readback and signed release publishing. See [authoring specification](../../docs/sld3-bgfx-android/07_UNIFIED_EDITING_STUDIO.md) and [full original editor candidate inventory tool](../tools/generate_editor_ledger.py).

**Security note:** localStorage is *not* an encrypted secrets store; never paste game-server credentials, private account details or player information here. JSON import and export stay local to the browser. Avoid using this prototype on a public shared computer.
