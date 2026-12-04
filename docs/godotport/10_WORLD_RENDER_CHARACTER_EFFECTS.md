# World, terrain, rendering, animation, VFX, lighting, water and audio

This is the **render-order and asset dependency checklist**. The original implementation is D3D9; Godot cannot consume its rendering commands or legacy shader state directly.

## Verified render sequencing

GameClientWndD3d.cpp:928–1020 clears fog-color and depth, BeginScene, uploads direct/ambient/point lights and camera/view/projection constants, renders active global stage and UI/cursor/text, EndScene. DxGameStage.cpp:402–489 runs weather prepass → environment → optional vertex fog → GLGaeaClient world → terrain/character effects → group/extra/optimized effects → pick-alpha → disable fog → weather → cube map → glow/texture/burn → refraction → waves → postprocess → projectile effects → in-game UI.

**Parity goal is equivalent appearance and semantics, not blindly recreating D3D9 draw-call order.** Capture screenshots/depth/material state at original pass boundaries and compare modern Godot compositor/canvas behavior.

## World and level

| Existing location | Required export | Runtime replacement / acceptance |
|---|---|---|
| data/map/*.wld, *.wld0 | world object/terrain data + chunk manifest | terrain mesh, collision layers, LOD, streaming |
| data/map/*.mmp | minimap/axis resources | minimap Godot UI and map coords |
| data/glogic/level/*.lev | level metadata, gates, spawns/effects | portable runtime level resources |
| data/object/*.x | static map/world meshes | GLB static meshes, materials |
| data/piece/*.pis/*.pie/*.pie15 | placed pieces and references | scene placements, instance IDs |
| textures/map, textures/map/ldg, textures/minimap | material/minimap source | texture platform profiles |
| Lib_Engine/DxOctree, NaviMesh, DxCommon/Collision* | scene tree, cull, collision and nav readers | world cells, physics and nav region resources |
| Lib_Client/G-Logic/GLMapList*, GLLevel*, GLLandMan* | transitions and active lands | scene manager and server-authoritative transitions |

Validate axis and units, tile blending, terrain heights, portal/land gates, collision surface vs visual mesh, NPC spawns, map transitions, streaming boundaries, IDs and region-specific gameplay flags. Start with one map; expand via batch verification. Consider MultiMesh for repeated props, independent cull groups and LOD budgets; no claims of FPS without benchmark.

## Characters, animation, equipment, pets and vehicles

- Meshs/DxSkinChar*, DxSkinMesh9*, DxSkinPiece*, DxAttBone*, DxVehicleData*, DxAnimationManager*, DxSkinAniControl* → Skeleton3D, MeshInstance3D/skin, AnimationPlayer/AnimationTree, attachment nodes and native typed equipment schema.
- data/skeleton/*.x + data/skin/*.x + data/skinobject/* + data/animation/* + data/piece/* + textures/char/mob/bike/costum → a **single connected character graph**. Exporting only one mesh loses equipment and animation relationships.
- Validate parent bones, rest pose, inverse-bind, skin weights, animation keys/upper-lower masks, event timings, attachment pivot, weapon positions, hit animation, attack ranges, pet/summon follow, vehicle passenger joints and costume overrides.
- Preserve native item/character/pet/vehicle identifiers. Equip appearance changes are server-authoritative state, Godot only updates visuals.
- Render scalability: shared mesh/material resources, skeletal animation LOD, geometry LOD, distant actor impostors after fidelity tests, visibility budgeting and platform-specific animation tick rates.

## Effects and postprocess

| Legacy source/behavior | Godot approach | Test |
|---|---|---|
| DxSkyMan/DxSkyCloud, DxEnvironment | WorldEnvironment / sky shader and scene | day/night, sun direction, original horizon and brightness |
| DxFogMan, DxLightMan | environment fog, DirectionalLight3D/OmniLight3D | fog color/range, up to seven legacy point slots mapped by scene rule |
| DxWeatherMan, DxEffectRainDrop*, Nature/Spore | shader+particles, weather controller | rain/snow, transitions, wind, gameplay-vs-visual separation |
| DxEffectWater*, River*, DxEnvironment refraction/wave | water mesh shaders, optional compositor | transparent layering, refraction, waves, UV, shore edges |
| DxEffectShadow*, ShadowMap | Godot shadows/decals | skin shadow, static shadow and light bleed |
| DxGlowMan, DxPostProcess, DxCubeMap | HDR glow, compositor, reflection/environment | layering, target restoration and visibility |
| DxEffect/Char, EffAni/Keep/Proj/Single, DxTexEff* | VFX graph, shader materials, event binding | EGP/effskin lifetimes and attachment location |
| DxEffectCloth, Fur, Grass, Toon, Specular and shader variations | dedicated material/mesh variants (GPU/CPU as needed) | no claim of generic equivalent |
| GLGaeaClient::RenderPickAlpha | equivalent picking/visibility rule | selection and combat target overlap |

Don't assume alpha-clip, additive blending, alpha sorting, depth write, double-sided materials, moving UV, fixed-function lighting, HLSL multipass, glow and transparent water translate automatically. Explicit per-material import profiles and golden images needed.

## Audio, input and world camera

- DxSound and sounds/bgm + sfx → Godot AudioStreamPlayers, positioned sound and buses; preserve event IDs, looping, latency, environmental dampening and per-platform settings.
- DxInputDevice/DxResponseMan → Godot InputMap, keyboard/mouse/gamepad/touch; preserve chat focus, modal input trapping, character skills/camera/selection and mobile ergonomic controls.
- DxViewPort and camera stage logic → Camera3D and source-convention transforms; verify picking projection and inventory/minimap interactions.
- Device-loss/reset management in old D3D9 must not be copied; Godot owns swapchain. Port any semantic resource-restore behavior through asset/content reload testing.

## Minimum parity matrix

One map with terrain/objects/portals and weather, one NPC/monster, one skeleton/equipment set, multiple animations/blend, 10+ representative EGP classes, water with alpha ordering, shadows, minimap, model/item material variants, 3 target GPUs and 2 aspect ratios. Repeat with full dataset only after converter error/unknown counts reach zero for required sets.

Authoritative references: [RENDERING](../codebase/RENDERING.md), [ENGINE_UI_MATH](../codebase/ENGINE_UI_MATH.md), [CONTENT_ASSETS](../codebase/CONTENT_ASSETS.md).
