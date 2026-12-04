# Asset conversion architecture: P1 = every RanClient file accounted for

## Tools and reproducible build stack

| Job | Proposed tool | Mandatory caveats |
|---|---|---|
| Ground-truth inventory | Git, Git LFS, Python 3.12+, tree-index tool | GitHub Contents listings stop at 1,000 entries; use git ls-files and hydrate LFS intentionally |
| Legacy serializer recovery | Original VS2022 editors/readers, C++ test harness and debugger | Compile with matching flags; original readers remain format oracle until proven |
| Portable decoders and IR | C++20 or Rust + binary-reader and structured schemas | Choose by fixture support; do not re-implement cryptography from guesses |
| Mesh/skinning .x | Assimp as exploratory importer, original Dx* loaders as truth, Blender for visual verification | Assimp is a candidate only; test .x skin weights, materials, frames and keyframes |
| Canonical model export | Khronos glTF 2.0/GLB libraries, Blender/headless batch | Godot recommends glTF; maintain material/animation sidecars for unsupported semantics |
| Images | ImageMagick or appropriate DDS/BCn decoder, GPU texture pipeline | Preserve BC format/alpha/normal/channel conventions and license |
| Audio | FFmpeg only for reviewed formats/rights | Validate looping, cue points, pitch and spatial/audio routing |
| Godot content import | Godot --headless --editor --import, EditorImportPlugin/EditorScenePostImport | Pin Godot version; collect parser errors, warnings and imported-resource metadata |
| Native integration | godot-cpp + CMake/SCons + Android NDK / Apple toolchain | Build ABI-targeted .gdextension; test version compatibility |
| Content metadata | SQLite or PostgreSQL catalog, JSON schema/Protobuf IR, SHA-256 | Files remain source-of-truth; database stores indexes and revisions |
| Golden images + automated tests | Godot test harness, Playwright for Studio UI, image-diff/scene assertions | Visual similarity is one check, not proof of behavioral parity |
| Editing and preview | Godot EditorPlugin plus browser UI and scene preview | Browser cannot directly edit Godot native resources without server converters/validated API |
| Server authority | Existing Windows ServerLogin/Agent/Field/Session and SQL Server | Use disposable test account, DB and configs; avoid modifying original server initially |

## Full staged pipeline

~~~text
RanClient (immutable; Git LFS hydrated for selected batch)
  → tracked file registry + casefold/path check + binary signature check
  → reader/writer owner discovery (RanSource exact source lines)
  → typed format decoder and typed IR (independent of Godot)
  → canonical stable-ID/dependency graph and link validator
  → format-specific conversion (mesh, animation, world, VFX, UI, data, audio)
  → Godot import (pin engine version and feature flags)
  → authored Godot-native assets/scenes and cross-platform import cache
  → semantic roundtrip + golden visual/rule comparison
  → content bundle registry + platform filtering
  → Godot client export / unified Studio authoring workspace
~~~

Each run emits conversion report JSON and dependency visualization; use immutable inputs and content-addressed output cache. Never overwrite original files. Convert all files in **staged batches** because original binary bytes are ~6.76 GB and not currently hydrated by the documentation generator.

## Canonical IR and IDs

Proposed record: original_path, legacy_extension, format_signature, format_version, legacy_id, parent_id, locale_id, dependency_ids, fields, unknown_fields, import_transform, scale, source_offset, raw_sha256, converter_version, schema_version, warnings, exported_artifacts, exported_sha256, consumed_by. Byte-level unknown fields must be preserved or flagged. For nonlossless Godot graphics outputs keep a canonical lossless IR that Studio can edit and re-export without depending on a one-way GLB→original binary roundtrip.

**Resource identities:** do not derive durable IDs from generated Godot resource paths. Preserve original RAN item/skill/map/character IDs. Maintain a separate content UUID mapping and original case-preserved path. Rename/alias files via tracked migration rules; detect duplicates and references missing under case-sensitive file systems.

## Required conversion stages and tool commands

1. Enumerate everything: tools/build_manifest.py → CSV and summary JSON; baseline filecount and tree hashes check.
2. Group by signature and reader, not extension only; create fixture manifest for each version branch and edge case.
3. Hydrate *selected* LFS files with git lfs pull --include paths and verify OID/size. Retain hash rather than asset bytes in review docs.
4. Decode original record into JSON/Protobuf structured IR with explicit endian, packing, field order, count and version.
5. Record all typed references; compute directed graph, cycle report, case-collision report, dangling ID count.
6. Convert mesh/skeleton/skin and animations into glTF with a single signed coordinate-convention profile; map textures and material state into Godot.
7. Convert worlds into versioned map chunks with collision/nav/occlusion, preserve paths and map transitions.
8. Convert UI control IDs and text into a new Godot UI registry, with mode 'legacy-faithful' and mode 'responsive-redesign'.
9. Convert item, skill, monster, quest, dialogue, economy and event data into *server-approved* typed editable records; no gameplay authority transferred to client.
10. Headless import and track Godot errors, runtime memory budget and platform bundles.
11. Run original-reader ↔ IR semantic tests, original-frame ↔ Godot visual tests, and cross-platform smoke; block export on missing dependencies.
12. Publish a **signed manifest of allowed artifacts** for runtime consumption; Studio tools keep audit and revision history.

## Family-level blockers and quality gates

- **Animation:** 12,963 animation directory files include cfg, bin, rcc; must preserve bone hierarchy, time units, interpolation, events. No conversion claimed.
- **Character:** skin/skinobject/skeleton/piece dependencies are joint graph; isolated mesh GLB success does not constitute character success.
- **Map:** WLD, WLD0, LEV, MMP, level links, minimap and terrain material associations must match, including weather/lighting and spawn/nav semantics.
- **VFX:** EGP/effskin material and scheduler mapping requires deterministic event/particle parity.
- **Gameplay:** client data is read-only representation of authoritative rules; do not ship glogicserver private data and database backups.
- **UI:** 41 XML layouts plus control IDs, encoded records and texture atlases; preserve interactive behavior.
- **Runtime Windows files:** D3DX/MFC/Hackshield/executable are **retired**, not converted into Godot.
- **Unexpected files:** emit BLOCKED_UNKNOWN_KIND; don't ignore backups, alternate extensions, nested artwork or lfs pointer-only files.

## Build reproducibility & content publication

Content build key = SHA256(original bytes + canonical decoder version + IR schema + converter options + Godot import version + platform profile). On any dependency change, invalidate downstream builds. Produce content diff including added/deleted/moved files, changed native IDs, changed NPC spawns, altered stat/skill rates, changed materials and animation timings. Configure staging, approval, rollback, and production release channels for Studio publishing.

Release success = every client-required file either validated and included or documented as intentionally excluded/retired; zero unresolved mandatory refs; all fixture platforms pass. The exhaustive CSV contains tracked originals, including skipped server-only files, so no file silently disappears.

References: [CONTENT_ASSETS](../codebase/CONTENT_ASSETS.md) · [DATA_FORMATS](../codebase/DATA_FORMATS.md) · [LFS manifest](../codebase/generated/LFS_INDEX.md) · [source index](../codebase/generated/SOURCE_INDEX.md).
