# Rendering, animation, world, input and audio

## Renderer and verified order

This snapshot is Direct3D 9-era code, not a D3D11/Vulkan migration. `GameClient/GameClientWndD3d.cpp:928–1020` uses a Direct3D device, D3DX matrices, D3DRS/D3DTSS state and BeginScene/EndScene. `Lib_Engine/DxFrame/d3dapp.cpp` is the application/device framework. `Tik/DXInclude` and `Tik/DXLib` supply legacy dependencies.

Frame render:
1. Compute fog sky/backdrop state and fog clear color, clear color and depth.
2. BeginScene; render light manager, upload directional light diffuse/ambient/direction and camera position. Iterate seven point light slots, writing position/range and diffuse constants (empty slots receive a zero diffuse value).
3. Transform directional light normal by view matrix, normalize and negate, transpose view and projection matrices; reset world transform to identity and texture stage color modulation.
4. Render global stage, cursor and text, EndScene. Device-object initialization, restore, invalidate and cleanup must follow the framework rather than allocating device resources arbitrarily.

`Lib_Client/DxGameStage.cpp:402–489` in-world draw order:
weather pre-pass → environment → enable vertex fog if available → GLGaeaClient world → character/world effects → effect group player / extra effects → optimization manager → pick-alpha pass → disable fog → weather → cube map → glow texture/render/burn → refraction and wave → postprocess → projectile effects → in-game UI. Some calls are conditional on implementation/capability. Preserve exact pass order, render-target restoration, blend/depth and device reset semantics when modernizing.

## Engine map

| Component | Files/directories | Connections to inspect |
|---|---|---|
| Camera/projection | DxCommon/DxViewPort*, DxCamAniMan | GameClient, stages, picking, frustum, map |
| Light/fog/sky/weather | DxLightMan*, DxFogMan, DxSkyMan*, DxSkyCloud, DxWeatherMan*, DxEnvironment | Level metadata, world pass, element gameplay weather |
| Render targets and effects | DxBackUpRendTarget, DxGlowMan, DxPostProcess, DxCubeMap, DxShadowMap, DxEffToTexMan | Game stage, DxEffect, texture manager |
| Geometry/visibility | DxOctree, DxCommon/NsOCTree*, Collision*, DxQUADTree, Meshs/DxFrameMesh* | GLLevelFile, GLLandManClient, map WLD, object X |
| Characters | Meshs/DxSkinChar*, DxSkinMesh9*, DxSkinObject, DxSkinPiece*, DxCharPart | GLCharacter, GLCrowClient, editor skin tools, skinobject and skeleton data |
| Skeleton/animation | Meshs/DxAnimationManager*, DxSkinAni*, SAnimation*, DxAttBone*, DxBoneCollector | .cfg/.bin animation, .x skeleton, effects and attack timing |
| Material/textures | Meshs/DxMaterial*, DxCommon/TextureManager, MemoryTexture, DxMeshTexMan, DxSequenceUV | DDS/other texture files, mesh and GUI |
| Effects | DxEffect/{Char,EffAni,EffKeep,EffProj,Single}, effect group and projectile managers | EGP/effskin assets, skill/crow animation triggers |
| Navigation/collision | NaviMesh, DxCommon/Collision*, NsCollisionMap, GLQuadTree | World movement, target reach, NPC path and map loading |
| UI/text | GUInterface, TextTexture, D3DFontX/DxFontMan | Lib_ClientUI, GUI XML, font and texture managers |
| Input | DxInputDevice, DxResponseMan, dxincommand | Window messages, stages, UI focus, gameplay |
| Sound | DxSound, DxFrame/dsutil | Sounds/BGM and Sfx, effect and gameplay playback |

Paths in engine rows are relative to RanSource/Lib_Engine unless otherwise noted. Follow the [directory inventory](DIRECTORY_INDEX.md) and generated source references for individual functions.

## Math and migration requirements

The renderer contains vector length/normalization, matrix transform/inverse/transpose, bounding tests, bone blending, time interpolation, texture UV and alpha, camera and projection calculations. The generated implementation pages preserve exact static arithmetic expressions and conditions, instead of replacing D3DX with an unverified equivalent. Test coordinates, handedness, row/column matrix convention, skin transforms, transparency ordering, fog, particle lifetime, animation event timing, and device loss before changing render backend. There are no measured FPS, draw-call or correctness claims in this reference.
