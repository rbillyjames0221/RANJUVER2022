# RanSource/Lib_Engine/DxEffect

- Snapshot: `e1ba48e55d97cf692338888fc7eaf463ac257d2e`
- Purpose: Effect definitions, resource loaders, instance managers and rendering; subdivided by effect type.
- Direct tracked files: 144; direct subdirectories: 5.
- Extensions: `.cpp`: 89, `.h`: 55.

## Child directories

- [Char](Char/README.md) — Character-linked visual effects.
- [EffAni](EffAni/README.md) — Animated effect implementations.
- [EffKeep](EffKeep/README.md) — Persistent effects.
- [EffProj](EffProj/README.md) — Projected or projectile-related effects; inspect individual definitions for behavior.
- [Single](Single/README.md) — Individual visual effect components.

## Direct files

| File | Blob bytes |
|---|---:|
| DxEffectCloth.cpp | 34766 |
| DxEffectCloth.h | 6237 |
| DxEffectDefine.h | 2336 |
| DxEffectDot3.cpp | 8989 |
| DxEffectDot3.h | 2655 |
| DxEffectFrame.h | 4523 |
| DxEffectFrameSaveLoad.cpp | 991 |
| DxEffectFrameSetSaveLoad.cpp | 1506 |
| DxEffectFur.cpp | 8433 |
| DxEffectFur.h | 2276 |
| DxEffectGlow.cpp | 14281 |
| DxEffectGlow.h | 3401 |
| DxEffectGrass.cpp | 27190 |
| DxEffectGrass.h | 7203 |
| DxEffectLightMap.cpp | 7774 |
| DxEffectLightMap.h | 2268 |
| DxEffectMan.cpp | 17378 |
| DxEffectMan.h | 5517 |
| DxEffectMultiTex.cpp | 35534 |
| DxEffectMultiTex.h | 6632 |
| DxEffectNature.cpp | 48620 |
| DxEffectNature.h | 8085 |
| DxEffectNeon.cpp | 25078 |
| DxEffectNeon.h | 4372 |
| DxEffectRainDrop.cpp | 40820 |
| DxEffectRainDrop.h | 22051 |
| DxEffectRainDropEx.cpp | 39395 |
| DxEffectRainDropFireFly.cpp | 9709 |
| DxEffectReflect.cpp | 11040 |
| DxEffectReflect.h | 6790 |
| DxEffectReflectEX.cpp | 17240 |
| DxEffectRender.h | 1373 |
| DxEffectRenderState.cpp | 17759 |
| DxEffectRenderState.h | 5369 |
| DxEffectRiver.cpp | 34399 |
| DxEffectRiver.h | 14934 |
| DxEffectRiverDraw.cpp | 14726 |
| DxEffectRiverEX.cpp | 20323 |
| DxEffectRiverRainDrop.cpp | 1905 |
| DxEffectShadow.cpp | 21580 |
| DxEffectShadow.h | 12859 |
| DxEffectShadowDraw.cpp | 10313 |
| DxEffectShadowEX.cpp | 14338 |
| DxEffectShadowLow.cpp | 34007 |
| DxEffectShadowLow.h | 8711 |
| DxEffectShadowLowDraw.cpp | 10516 |
| DxEffectShadowStatic.cpp | 42377 |
| DxEffectSpecReflect.cpp | 15501 |
| DxEffectSpecReflect.h | 3623 |
| DxEffectSpecular.cpp | 7946 |
| DxEffectSpecular.h | 2126 |
| DxEffectSpecular2.cpp | 14195 |
| DxEffectSpecular2.h | 3346 |
| DxEffectSpore.cpp | 30979 |
| DxEffectSpore.h | 8121 |
| DxEffectTiling.cpp | 18426 |
| DxEffectTiling.h | 8879 |
| DxEffectTilingEX.cpp | 25718 |
| DxEffectTilingSaveLoad.cpp | 12951 |
| DxEffectToon.cpp | 8594 |
| DxEffectToon.h | 2390 |
| DxEffectWater.cpp | 16464 |
| DxEffectWater.h | 4785 |
| DxEffectWater2.cpp | 29827 |
| DxEffectWater2.h | 6896 |
| DxEffectWaterLight.cpp | 22277 |
| DxEffectWaterLight.h | 5731 |
| DxFrameAni.cpp | 25264 |
| DxFrameAni.h | 4642 |
| DxFrameAniMan.cpp | 11500 |
| DxFrameAniMan.h | 1448 |
| DxLoadShader.cpp | 5319 |
| DxLoadShader.h | 1738 |
| DxMapBlend.cpp | 14851 |
| DxMapBlend.h | 4556 |
| DxMapBlendSaveLoad.cpp | 10023 |
| DxMapEditMan.cpp | 6977 |
| DxMapEditMan.h | 11695 |
| DxMapEditManEx.cpp | 22057 |
| DxMapEditManGrid.cpp | 1198 |
| DxMapEditManHeight.cpp | 15715 |
| DxMapEditManSaveLoad.cpp | 11466 |
| DxMapEditManThread.cpp | 1492 |
| DxMapEditManTile.cpp | 9824 |
| DxPiece.cpp | 27324 |
| DxPiece.h | 7284 |
| DxPiece2.cpp | 3206 |
| DxPieceContainer.cpp | 21770 |
| DxPieceContainer.h | 5342 |
| DxPieceEff.cpp | 27005 |
| DxPieceEff.h | 5332 |
| DxPieceEffMan.cpp | 2342 |
| DxPieceEffMan.h | 872 |
| DxPieceManager.cpp | 27279 |
| DxPieceManager.h | 4968 |
| DxPieceMorph.cpp | 693 |
| DxPieceMorph.h | 696 |
| DxPieceStaticAni.cpp | 11113 |
| DxPieceStaticAni.h | 2249 |
| DxPieceTexEff.cpp | 2998 |
| DxPieceTexEff.h | 1041 |
| DxShaderBump.cpp | 123314 |
| DxShaderDefault.cpp | 57693 |
| DxShaderDot3.cpp | 13136 |
| DxShaderFur.cpp | 4653 |
| DxShaderRain.cpp | 33871 |
| DxShaderReflect.cpp | 24044 |
| DxShaderReflection.cpp | 13795 |
| DxShaderShadow.cpp | 84160 |
| DxShaderSpecular.cpp | 68010 |
| DxShaderStreamSource.cpp | 924 |
| DxShaderToon.cpp | 24454 |
| DxStaticMesh.cpp | 48942 |
| DxStaticMesh.h | 6596 |
| DxStaticMeshThread.cpp | 6187 |
| DxStaticMeshThread.h | 2738 |
| DxStaticPisMan.cpp | 21709 |
| DxStaticPisMan.h | 4949 |
| DxStaticPisManEX.cpp | 4929 |
| DxStaticPisManThread.cpp | 1485 |
| DxTexEff.cpp | 199 |
| DxTexEff.h | 1063 |
| DxTexEffDiffuse.cpp | 6909 |
| DxTexEffDiffuse.h | 1983 |
| DxTexEffFlowUV.cpp | 12056 |
| DxTexEffFlowUV.h | 2449 |
| DxTexEffMan.cpp | 2695 |
| DxTexEffMan.h | 600 |
| DxTexEffRotate.cpp | 7314 |
| DxTexEffRotate.h | 2143 |
| DxTexEffSpecular.cpp | 4111 |
| DxTexEffSpecular.h | 1545 |
| DxTexEffVisualMaterial.cpp | 2846 |
| DxTexEffVisualMaterial.h | 1680 |
| DxTexEffVisualMaterial2.cpp | 112 |
| DxTextureEff.cpp | 91 |
| DxTextureEff.h | 13 |
| DxTextureEffDraw.cpp | 16472 |
| DxTextureEffMan.cpp | 5002 |
| DxTextureEffMan.h | 2073 |
| PossasiHLSL.cpp | 193 |
| ShaderConstant.h | 842 |
| TextureSetDXT.cpp | 2480 |
| TextureSetDXT.h | 926 |
