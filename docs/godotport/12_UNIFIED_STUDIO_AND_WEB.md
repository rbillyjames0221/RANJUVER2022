# RAN Studio: one suite for legacy content, converted Godot assets and server administration

## Goal

One shared **content catalog + schema + validator + revision history** used by:
1. **RAN Studio Web** (responsive browser: searching/authoring assets, drag/edit, approval, dependency navigation, previews, build/publish and GM administration with strictly scoped rights).
2. **RAN Studio Desktop/Editor** (Godot EditorPlugin and optional native desktop shell: scene/map placement, skeleton/material/VFX inspection, asset authoring, exact 3D preview).
3. **RAN Studio Workers** (isolated converter/validation/render/import/build jobs; no server production credentials).
4. **RAN Studio Admin** (separate protected server-side API for privileged, auditable gameplay/admin actions).

Do **not** promise the browser can directly run the native Godot editor, GDExtension or legacy Win32 editors. Browser custom UI can edit typed IR and preview GLB/WebGL. Native Godot EditorPlugin is the authoritative Godot-specific 3D editing surface. Optional streaming render preview is a separate secured worker; do not grant raw file-system or server-code execution.

## Suggested system

~~~text
                     RAN Studio Web (Next.js/React + TS)
    Catalog | Item/Skill | NPC/Quest | Map | Materials/VFX | 3D Viewer
    UI Designer | Localization | Economy | Tests | Versions | GM/Reports
                              | HTTPS auth and RBAC
                   RAN Studio API (FastAPI or Node TS)
              Auth / permissions / schemas / audit / workflows
             Content graph / blob revisions / locks / review / publish
                  /                |                   \
        SQL or Postgres      Job queue/workers       GM proxy API
      metadata + migrations     isolated sandbox     allowlisted calls
                  \                 |                   /
                source-controlled content and immutable artifacts
                      |
                 Format-specific typed IR
               /                       \
   Original RAN legacy format        Godot native export
 (editor compatibility plugin)       (GLB/.tres/.tscn/shader)
               \                       /
                   Godot EditorPlugin
                 exact scene edit/preview
                      |
             publish immutable tested bundles
                      |
                Godot client content catalog
~~~

**SQL Server stays gameplay database**; Studio catalog may use PostgreSQL (content metadata, index, audit) or SQLite for local-only mode. Never assume editorial SQL table edits are the same as live gameplay server changes.

## Content APIs and data model (proposed design)

Resource: id(UUID), legacy_native_id, type, original_path, original_hash, source_commit, schema_version, converter_version, content_revision, dependencies[], locale, platform_profiles, validation_status, publish_channel, author, approvals, lock_owner, artifact_refs, audit_event_id.

Core API surfaces (versioned /v1):
- GET /assets?query=&type=&status=&tag=&map=&depends_on=, GET /assets/{id} (metadata, IR, original refs, variants).
- POST /imports (reference assets, no trusting arbitrary path), GET /jobs/{id}, POST /jobs/{id}/retry, GET /jobs/{id}/logs.
- POST /assets/{id}/drafts; PATCH /drafts/{id} (optimistic If-Match revision), POST /drafts/{id}/validate.
- POST /drafts/{id}/preview; POST /drafts/{id}/build; POST /drafts/{id}/submit; POST /changes/{id}/approve or reject.
- POST /releases (signed approved artifacts + platform), GET /releases/{id}/diff, POST /releases/{id}/rollback.
- GET /references/{assetId}?direction=inbound|outbound, GET /formats/{id}/fixtures, GET /parity/{runId}.
- Admin endpoints under **/admin/** with separate authentication scopes, server allowlists, action validation, confirmation for destructive jobs and full audit; no generic arbitrary SQL endpoint.

Use explicit resource state transitions: DISCOVERED → DECODED → DRAFT → VALIDATED → PREVIEWED → APPROVED → BUILT → PUBLISHED; on any failure → BLOCKED with reason/fixture. Legacy write-back is an **independent approval step** because a converted Godot asset cannot necessarily serialize to a legacy version.

## Browser editing and preview

- 3D asset browser: GLB preview with orbit/light/LOD switch, material inspector, skeleton/bone tree, animation timeline/play/pause/speed, sockets, equipment overlay, bounding-box/collision/nav debug.
- Map editor: chunk explorer, object placement, height/material brushes (after parser proven), portal/monster/NPC/quest pin views, spawn and nav layers, original vs Godot split-screen compare, draft changes/revisions.
- VFX: effect graph, spawn conditions, shader presets, blend/depth preview, particle curves, timeline events, weather states and performance counters. Godot export worker compiles assets; browser viewer renders visual approximate only if backed by equivalent shader.
- UI designer: live drag/resize for Godot Control schema, anchors, safe areas, themes, text/localization and input modes; original XML/IDs preserved in inspector. Desktop/mobile preview.
- Content forms: typed item/skill/NPC/quest/activity/recipes/taxi fields, validation, native-ID links, impact diff before publish.
- Files: raw immutable asset, decoded IR, converted artifact and thumbnails available as separate provenance-backed tabs.
- Batch operations: find duplicates/missing refs, rename canonical aliases, generate LOD, recalc collision, inspect encodings, dry-run rebuild, rollback.

A browser **must not** directly edit final .res binary and claim original editor compatibility. Edit typed IR or scene descriptor and use native worker for Godot import/exports. Godot Web editor's feature limitations make this especially important; a separately compiled Godot game web export is not equivalent to the native editor.

## Native Godot authoring add-on

Godot EditorPlugin docks: Asset Registry, Converter Jobs, Character & Equipment, Skeleton Preview, VFX, World Chunks, UI Theme/Control IDs, Dependency Graph, Validation Results, Legacy Comparison and Publish. Use EditorInspectorPlugin for typed resource fields, EditorImportPlugin/ScenePostImport for canonical pipelines, UndoRedo/EditorUndoRedoManager for changes and scene save. Integrate with same Studio API using tokens and resource version lock; offline drafts queued and conflict-resolved on reconnect.

## Operational safeguards

RBAC roles: Viewer/Tester, Artist, Level Designer, Content Designer, Localization Editor, QA/Reviewer, Publisher, Support, GM, Senior GM, Operator/Security Admin, System Administrator. Separate game-world privileges from content-editing privileges and require MFA for sensitive roles. MFA/two-person approval for destructive tools and production publishes.

Audit: who/what/when/where, request and character ID, previous/new typed fields (redacted for secrets), business reason, approval chain, hash of release, server response, rollback ID. Use rate limiting, idempotency keys, isolated accounts, scoped service-to-service credentials, signed downloads and secure object storage. No raw production database files in frontend.

## Build/publish guarantee

Changes can be authored in Web or Godot but compile through the **same** canonical IR version and validation pipeline. Do not allow a direct production import path bypassing dependency and parity checks. All online game-economy/admin tools must go through authoritative server commands or safe, reviewed maintenance procedures.

See [13_EDITOR_AND_ADMIN_FEATURE_PARITY](13_EDITOR_AND_ADMIN_FEATURE_PARITY.md) and [14_BUILD_TEST_CI_AND_RELEASE](14_BUILD_TEST_CI_AND_RELEASE.md).
