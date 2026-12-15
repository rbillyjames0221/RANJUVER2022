# D3D9 → bgfx renderer: world, characters, effects and every pass
## Scope and hard boundaries
Source baseline is **D3D9**, not an existing Vulkan engine. `GameClientWndD3d.cpp:928–1020` and `Lib_Client/DxGameStage.cpp:402–489` specify original stage and pass sequencing. DX9 `SetRenderState`, FVF, D3DX matrices, shaders, device reset and immediate calls are **not** compatible with bgfx; replace renderer with a deliberate scene/data/render graph, not a mechanical function rename. Conversion of old assets and effect definitions occurs offline.

## Verified legacy pass → planned bgfx view/queue → visual and numeric test
| Order | Original path / stage | Mobile renderer module and indispensable parity |
|---:|---|---|
| pre | `GameClientWndD3d` clear fog-color/depth, light constants/view/proj | frame uniforms; correct clear/depth 0..1, ambient/direct light, up to 7 legacy point-light slots, preserve normalization/transform |
| 01 | `DxGameStage` weather prepass | weather opaque/mask pre-queue, depth/blend test |
| 02 | `DxEnvironment` | sky and environment background, horizon, time of day, fog scalar |
| 03 | vertex fog optional | depth/height fog variant, distance curve and material-specific fog flags |
| 04 | `GLGaeaClient` world | streamer world chunks, terrain, static meshes, actor base, occlusion/culling |
| 05 | character/world effect | skinned mesh/weapon and character-attached VFX, event/bone transforms |
| 06 | effect group/player/extra | particles, sprite ribbons, UV animations, special alpha sorting |
| 07 | optimization manager | visibility groups, reused buffers and GPU instancing |
| 08 | `RenderPickAlpha` | selection/picking or alpha-aware ID buffer with depth consistency |
| 09 | fog-off boundary | disabled for explicit foreground/overlay queues |
| 10 | weather draw | snow/rain/cloud/fog compositing; wind density and scale |
| 11 | cube map | reflection probes/cubemap sky parity |
| 12 | glow texture/render/burn | HDR/blur/bloom/gamma or fixed-function approximation with correct source masks |
| 13 | refraction and waves | offscreen scene-color, water and distortion, order depth transparencies |
| 14 | postprocess | tone mapping, grade and texture blend conversion |
| 15 | projectile effect | skill projectile world/event timing and transparency |
| 16 | in-world UI | chat names, labels, health bars, cursor, status, inventory and interface draw |
| final | `EndScene` | bgfx frame submit/present, window resize and resource lifetime |

Order is a **source-derived conceptual map**. Some features are conditional or overlap; final bgfx view IDs and framebuffers must be established by golden per-pass captures. Individual views can contain sorted draw queues, not necessarily 1:1 D3D calls.

## Engine-to-module replacement registry
| Exact source location under `RanSource/Lib_Engine` | Mobile consumer / tool |
|---|---|
| `DxCommon/DxViewPort*, DxCamAniMan` | camera, frustum, picking, viewport/safe UI conversion |
| `DxCommon/DxLightMan*, DxFogMan, DxSkyMan*, DxSkyCloud, DxEnvironment` | directional/point lights, sky/fog/night/weather material variants |
| `DxCommon/DxWeatherMan*, DxWind*` | weather/wind timeline, deterministic VFX weather events |
| `DxCommon/DxGlowMan*, DxPostProcess*, DxCubeMap*, DxBackUpRendTarget*` | framebuffer graph, bloom/reflection/tone mapping |
| `DxCommon/DxShadowMap*, DxEffToTexMan*` | shadow map/cascade experiments and FX textures |
| `DxCommon/NsOCTree*, DxQUADTree*, Collision*, NsCollisionMap*` | coarse world culling, region collision, geometry picking |
| `DxOctree/DxLandMan*, DxOctreeMesh*, CollisionMap*, DxLandGateMan*` | streamed chunks, collision/nav, gates; source data parity |
| `Meshs/DxSkinMesh9*, DxSkinChar*, DxSkinPiece*, DxAttBone*, DxVehicle*` | skinned actor/equipment/socket hierarchy incl. pets and vehicles |
| `Meshs/DxAnimationManager*, DxSkinAniControl*, SAnimation*, DxAniBoneScale*` | clip blending + speed and discrete event timing |
| `Meshs/DxFrameMesh*, DxMaterial*, DxMaterialHLSL*, DxSkinVB_ATT*` | GPU vertex/index/material bindings and shader variants |
| `DxEffect/DxEffectMan*, DxEffectFrame*, DxEffectRenderState*` | effect resource registry, graph stages and render-state adapters |
| `DxEffect/Char/*, EffAni/*, EffKeep/*, EffProj/*, Single/*` | character effect / animated / retained / projectile / single-instance emitters |
| `DxEffect/DxEffectWater*, DxEffectRiver*, DxEffectRainDrop*, DxEffectGrass*, DxEffectCloth*` | water/river/rain/grass/cloth typed VFX modules |
| `DxEffect/DxEffectDot3*, DxEffectToon*, DxEffectFur*, DxEffectSpecular*, DxEffectShadow*` | dedicated material/shader permutations, not one generic shader |
| `DxEffect/DxTexEff*, DxPieceEff*, DxPieceTexEff*` | UV scrolling/rotating, piece VFX, material curve/timeline |
| `DxEffect/DxMapEditMan*, DxMapBlend*, DxEffectTiling*` | **Studio** terrain/paint controls, not runtime-only shader |
| `DxSound/*` | SDL3 audio callback or independently pinned decoder/mixer, spatial cues |

## Geometry and scene organization
- `.wld/.wld0/.mmp/.lev` must be decoded by original readers/writers, assigned a coordinate profile, and joined to map registry IDs, portals, NPC spawns, collision and minimap tile positions. World IR = map, sector, terrain grid, terrain material layers, static mesh instance, bounds, collision patch, nav region, gate, light, weather region, sound emitter, effect cue.
- Chunk sizes derive from profiling and map topology; proposed local coordinate origins and scene partitioning avoid large-world float jitter. Each chunk pack must contain transitive material/mesh dependencies or reference pinned common packs; GPU resources use LRU eviction and delayed handle frees, not immediate unload while draw queued.
- Render profiles: low (GLES fallback, reduced particles/shadow distance, half-res post), medium (Vulkan selected, stable shadow, normal effects), high (full tested effects/soft particles/refraction). Deterministic quality settings, fps caps and memory thresholds are required; no measured FPS claim.

## Character/animation details
Maintain rest pose, inverse bind, bone IDs, upper/lower mask, idle→run→attack blending, face orientation, weapon/armor/body socket, skin weights, vehicle passenger sockets, pet/summon attachments and ride effects. Original source `DxSkinAniControl.cpp` uses elapsed×`UNITANIKEY_PERSEC`, previous/current layer weights and variant macros: preserve actual key-unit constant and event times. At least first, middle and last frames plus blends/attach effects must match original. Movement snapshots never grant server-side collision bypass or attacks.

## Effect graph taxonomy (no omission by category)
Add emitter modules for sprite/mesh/ribbon/decal, attached bone, timed animation, persistent/keep, projectile, lighting, surface/alpha, UV texture flow, trail, glow, shadow, cloth/grass/wind, water and rain, environmental fog/sky, nested group/subeffect, one-shot sound, impact/contact VFX, animation-event driven, vehicle/weapon/monster skill variants. When an asset uses an unknown opcode/feature, mark `UNKNOWN_BLOCKED` and record precise source `DxEffect` reader branch. CharEffect settings must bind effect native ID, bone name/ID, transform space, time offset, loop/stop rule, material, skill/mob trigger and preview frame.

## Shader and render-state port
- Extract every legacy FVF/vertex attribute, blend state (ONE/ZERO/SRC_ALPHA/etc), depth test/write, stencil, alpha test, cull mode, fog, texture-stage combiners, sampler wraps, dual-sided materials, UV scroll, normal map and light bindings. Map to bgfx `BGFX_STATE_*` plus shader uniforms, framebuffer format and view sort settings. Do not assume HLSL fixed-function → shaderc automatic translation.
- Organize portable shader sources `shaders/src/{static,skinned,terrain,vfx,water,post,ui}` and include variations; compile pinned `shaderc` for Android Vulkan/GLES and iOS Metal. Record material variant bitmask → shader binary mapping, reflection/uniform ABI and fallback for unsupported capabilities.
- Android Vulkan and GLES may differ in framebuffer origin, clip-space Z and half-texel sampling. Convert matrices/projections using bgfx caps and real tests; avoid ad hoc ubiquitous Y flip. Surface alpha blend + HDR/gamma correctness requires GPU captures on three vendor families.
- Recreate offscreen render targets/sequence explicitly (shadow, scene opaque, background, transparent actors, effects, pick, post, UI) and verify draw sorting with water + multiple transparent characters. Baseline render screenshots at known camera/day/weather and timed VFX; tolerance is feature-specific, not arbitrary pixel count.

## Audio and weather/gameplay separation
Audio voice prioritization, 3D attenuation, doppler when original, audio focus and headphones, SFX jitter, BGM loop points, haptics as optional user preference. **Visual weather is not an authority signal**; skill modifiers or environmental damage still come only from ServerField. Pause/resume must restore GPU resources without duplicating world interaction.

Original references: [RENDERING](../codebase/RENDERING.md), [ENGINE_UI_MATH](../codebase/ENGINE_UI_MATH.md), [world/effects Godot mapping for source references](../godotport/10_WORLD_RENDER_CHARACTER_EFFECTS.md).
