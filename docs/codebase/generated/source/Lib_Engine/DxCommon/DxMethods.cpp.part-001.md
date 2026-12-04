# RanSource/Lib_Engine/DxCommon/DxMethods.cpp — part 1

[Back to file index](DxMethods.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2) `DxVertexFVF.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxVertexFVF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxVertexFVF.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L4) `DxMethods.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/DxMethods.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.h)
- [L1632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1632) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L2236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2236) `MatrixDecompose.h` — relative-exact: [RanSource/Lib_Engine/DxCommon/MatrixDecompose.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/MatrixDecompose.h)


## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L10) **declaration** `const D3DXVECTOR3 vDIRORIG = D3DXVECTOR3(0,0,-1);`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L25-L26) **preproc_function_def** `#define __DETERM2X2__(a,b,c,d) (((a) * (d)) - ((b) * (c)))`
- [L220–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L220-L223) **declaration** `static D3DMATRIX MatBillBoard = D3DXMATRIX(1.f,0.f,0.f,0.f, 0.f,1.f,0.f,0.f, 0.f,0.f,1.f,0.f, 0.f,0.f,0.f,1.f );`
- [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L225-L228) **declaration** `static D3DXMATRIX MATBILLBOARD = D3DXMATRIX(1.f,0.f,0.f,0.f, 0.f,1.f,0.f,0.f, 0.f,0.f,1.f,0.f, 0.f,0.f,0.f,1.f );`
- [L626–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L626-L632) **struct_specifier** `SHADOWTEX2`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L628) **field_declaration** `D3DXVECTOR4 vPos;`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L629) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L630) **field_declaration** `D3DXVECTOR2 vTex2;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L631) **field_declaration** `static const DWORD FVF;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L633) **declaration** `const DWORD SHADOWTEX2::FVF = D3DFVF_XYZRHW\|D3DFVF_TEX2;`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L635) **declaration** `SHADOWTEX2 g_sShadowVert[4];`
- [L780–785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L780-L785) **struct_specifier** `SHADOWTEX`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L782) **field_declaration** `D3DXVECTOR4 vPos;`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L783) **field_declaration** `D3DCOLOR cColor;`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L784) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L894–898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L894-L898) **struct_specifier** `SHADOWTEX`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L896) **field_declaration** `D3DXVECTOR4 vPos;`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L897) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L1001–1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1001-L1005) **struct_specifier** `SHADOWTEX`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1003) **field_declaration** `D3DXVECTOR4 vPos;`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1004) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L1106–1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1106-L1110) **struct_specifier** `SHADOWTEX`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1108) **field_declaration** `D3DXVECTOR4 vPos;`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1109) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L1196–1200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1196-L1200) **struct_specifier** `METHOD_RECT`
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1198) **field_declaration** `D3DXVECTOR4 vPos;`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1199) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L1202–1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1202-L1205) **declaration** `METHOD_RECT g_sPos[4] = { D3DXVECTOR4( 0.f, 0.f, 1.f, 1.f ), D3DXVECTOR2( 0.f, 0.f ), D3DXVECTOR4( 0.f, 0.f, 1.f, 1.f ), D3DXVECTOR2( 1.f, 0.f ), D3DXVECTOR4( 0.f, 0.f, 1.f, 1.f ), D3DXVECTOR2( 0.f, 1.f ), D3DXVECTOR4( 0.f, 0.f, 1.f, 1.f ), D3DXVECTOR2( 1.f, 1.f ) };`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1207) **declaration** `DWORD g_dwRectSIZE = sizeof(METHOD_RECT);`
- [L1473–1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1473-L1478) **struct_specifier** `SHADOWTEX`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1475) **field_declaration** `D3DXVECTOR3 vPos;`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1476) **field_declaration** `D3DCOLOR cColor;`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1477) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L2354–2358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2354-L2358) **union_specifier** `FastSqrtUnion`
- [L2356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2356) **field_declaration** `float f;`
- [L2357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2357) **field_declaration** `unsigned int i;`


## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L8) `#endif`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L25) `#define __DETERM2X2__(a,b,c,d) (((a) * (d)) - ((b) * (c)))`


## Function list
- [L12–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L12-L23) `void D3DXVec3Combine ( D3DXVECTOR3* pCOMBINE, const D3DXVECTOR3* V1, const float fScale1, const D3DXVECTOR3* v2, const float fScale2 )` → [`D3DXVec3Combine`](../../../symbols/9e.md#sym-9e92863abacb6e46f1edacbc1a67222fac130459)
- [L27–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L27-L34) `static float Determinant3X3 ( float a1, float a2, float a3, float b1, float b2, float b3, float c1, float c2, float c3 )` → [`Determinant3X3`](../../../symbols/b8.md#sym-b89cce7fd18022da489d5623dba48ab561bf78b0)
- [L36–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L36-L54) `float D3DXMatrixDeterminantX ( const D3DXMATRIX* pM )` → [`D3DXMatrixDeterminantX`](../../../symbols/3c.md#sym-3cca0376c3299a65f68c4998ff7f9fac95fe6610)
- [L56–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L56-L175) `BOOL D3DXMatrixDecomp ( const D3DMATRIX &Mat, DXDECOMP &Decomp )` → [`D3DXMatrixDecomp`](../../../symbols/3d.md#sym-3d537a729d282c7601145157375c437177365542)
- [L177–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L177-L197) `BOOL D3DXMatrixDecompX ( const D3DMATRIX &Mat, D3DXVECTOR3 &vTrans, D3DXVECTOR3 &vRotate, D3DXVECTOR3 &vScale )` → [`D3DXMatrixDecompX`](../../../symbols/a4.md#sym-a416de5886395f7167916bec196c0b6973a8dbe1)
- [L199–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L199-L218) `BOOL D3DXMatrixCompX ( D3DMATRIX &Mat, const D3DXVECTOR3 &vTrans, const D3DXVECTOR3 &vRotate, const D3DXVECTOR3 &vScale )` → [`D3DXMatrixCompX`](../../../symbols/ac.md#sym-acafc6c10350e9fd485c503d9fe09945165f14e3)
- [L230–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L230-L275) `D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView )` → [`DxBillboardLookAt`](../../../symbols/11.md#sym-11a6bbb67d720da42299fc11f0dc39e802c8540b)
- [L277–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L277-L298) `D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos, D3DXVECTOR3 *UpPos )` → [`DxBillboardLookAt`](../../../symbols/11.md#sym-11a6bbb67d720da42299fc11f0dc39e802c8540b)
- [L300–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L300-L316) `D3DXMATRIX& DxBillboardLookAtHeight ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView )` → [`DxBillboardLookAtHeight`](../../../symbols/9e.md#sym-9eb8a693cfc2d2f262758a7c1ee9280d2e83bab3)
- [L318–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L318-L343) `D3DMATRIX& DxBillboardLookAtGround ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos )` → [`DxBillboardLookAtGround`](../../../symbols/ea.md#sym-ea6bb66f2ba317e44957398b1419ae91a115844c)
- [L345–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L345-L388) `D3DMATRIX& DxBillboardLookAtDir ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos )` → [`DxBillboardLookAtDir`](../../../symbols/16.md#sym-162279a4f92d1b294cad14e7b674d062a37743c2)
- [L390–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L390-L433) `D3DMATRIX& DxBillboardLookAtDir ( const D3DXVECTOR3 *Dir )` → [`DxBillboardLookAtDir`](../../../symbols/16.md#sym-162279a4f92d1b294cad14e7b674d062a37743c2)
- [L435–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L435-L457) `D3DMATRIX& DxBillboardLookAtDirXZ ( D3DXVECTOR3 *Dir )` → [`DxBillboardLookAtDirXZ`](../../../symbols/ba.md#sym-ba1146d53533b8df562531e3d2350082b44f91cd)
- [L459–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L459-L472) `D3DXVECTOR3 DxSplit ( D3DXPLANE *vPlane, D3DXVECTOR3 *vPos1, D3DXVECTOR3 *vPos2 )` → [`DxSplit`](../../../symbols/df.md#sym-dfb83aab308c1fcaa923c41866456dfc9f49e601)
- [L474–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L474-L489) `D3DXVECTOR3 DxBezier ( D3DXVECTOR3 vParent, D3DXVECTOR3 vPrevPos, D3DXVECTOR3 vPrevPos2 )` → [`DxBezier`](../../../symbols/73.md#sym-7387fefe3a54a487aef9bc722ef574827fb240d7)
- [L496–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L496-L504) `DWORD VectortoRGBA( D3DXVECTOR3* v, FLOAT fHeight )` → [`VectortoRGBA`](../../../symbols/33.md#sym-33253841171e6e2f4545838d775c723ed7373dfc)
- [L506–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L506-L538) `D3DXVECTOR2 DxPosToTexUV( D3DXVECTOR3 vPos, const D3DXMATRIX& matVP, const DWORD dwWidth, const DWORD dwheight )` → [`DxPosToTexUV`](../../../symbols/4d.md#sym-4df12ace7d4a90703d1504407ee2c8e249673b2e)
- [L540–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L540-L576) `void DxSetTextureMatrix ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage, const D3DXMATRIX& matVP )` → [`DxSetTextureMatrix`](../../../symbols/e4.md#sym-e4c5800def2b07ce6485c2449f2eb714fb56ee03)
- [L578–612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L578-L612) `void DxSetTextureMatrix( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage, const D3DXVECTOR3& vDir )` → [`DxSetTextureMatrix`](../../../symbols/e4.md#sym-e4c5800def2b07ce6485c2449f2eb714fb56ee03)
- [L614–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L614-L624) `void DxResetTextureMatrix ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage )` → [`DxResetTextureMatrix`](../../../symbols/ac.md#sym-ace2a429623a5cf0b6418351b17bfc2bba2d9fa8)
- [L637–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L637-L723) `void D3DXImageBlur( const LPDIRECT3DDEVICEQ pd3dDevice, const LPDIRECT3DTEXTUREQ pSrcTex, const float fTexWidth, const float fTexHeight )` → [`D3DXImageBlur`](../../../symbols/d4.md#sym-d4a05c59058d3964795d8cfd1fab90ee55885b94)
- [L725–772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L725-L772) `void DxImageMove ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, const D3DXVECTOR2 vMoveUV, const BOOL bNew, const DWORD dwFVF, const D3DCOLOR cColor, D3DXVECTOR2 vTexUV, const DWORD dwTexSize )` → [`DxImageMove`](../../../symbols/f3.md#sym-f34928b6169334cf3819f70762b607b9726fe770)
- [L774–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L774-L886) `void DxImageMoveDiffuse ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXVECTOR2 vMoveUV, const D3DCOLOR cColor, const DWORD dwTexSize, D3DXVECTOR2 vTexUV )` → [`DxImageMoveDiffuse`](../../../symbols/ba.md#sym-baed2ab054bf1cf8a6a226b9f360f37a3b7350f3)
- [L888–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L888-L983) `void DxImageMoveNoDiffuse ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXVECTOR2 vMoveUV, const DWORD dwTexSize, D3DXVECTOR2 vTexUV )` → [`DxImageMoveNoDiffuse`](../../../symbols/3f.md#sym-3f306dcce336bc7146a25a4b56a80ba8d20c9f5b)
- [L985–1088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L985-L1088) `void DxImageMapRHW ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, const BOOL bNew, const DWORD dwTexSize )` → [`DxImageMapRHW`](../../../symbols/a7.md#sym-a77c8fcfffc6cc00117d8c7dd85338078ab6b5a4)
- [L1090–1194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1090-L1194) `void DxImageMapRHW( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, LPDIRECT3DSURFACEQ pDestZBuffer, const BOOL bNew, const DWORD dwWidth, const DWORD dwHeight )` → [`DxImageMapRHW`](../../../symbols/a7.md#sym-a77c8fcfffc6cc00117d8c7dd85338078ab6b5a4)
- [L1209–1278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1209-L1278) `void DxImageMap ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, const DWORD dwTexSize )` → [`DxImageMap`](../../../symbols/88.md#sym-8883df05d8d4a1e294bbfd42eddb11a9f0332cf2)
- [L1280–1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1280-L1349) `void DxImageMap( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTex0, LPDIRECT3DTEXTUREQ pSrcTex1, LPDIRECT3DSURFACEQ pDestSurf, const DWORD dwTexSize )` → [`DxImageMap`](../../../symbols/88.md#sym-8883df05d8d4a1e294bbfd42eddb11a9f0332cf2)
- [L1351–1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1351-L1428) `void D3DXImageCopy ( const LPDIRECT3DDEVICEQ pd3dDevice, const LPDIRECT3DTEXTUREQ pSrcTex, const LPDIRECT3DSURFACEQ pDestSuf, const UINT nPoint, const UINT nFull, const UINT nTexSize )` → [`D3DXImageCopy`](../../../symbols/88.md#sym-8823628cc5c3efc5fe86106b18155410c684bcfd)
- [L1430–1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1430-L1572) `void DxImageMap ( LPDIRECT3DDEVICEQ pd3dDevice, LPDIRECT3DTEXTUREQ pSrcTexture, LPDIRECT3DSURFACEQ pDestSurface, D3DCOLOR cColor, const DWORD dwTexSize )` → [`DxImageMap`](../../../symbols/88.md#sym-8883df05d8d4a1e294bbfd42eddb11a9f0332cf2)
- [L1574–1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1574-L1604) `std::string GetSpecularName ( std::string strSrcName, std::string strAddName )` → [`GetSpecularName`](../../../symbols/15.md#sym-15f187173a8ed5643970c09360f9df02ac2be09f)
- [L1606–1631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1606-L1631) `std::string ChangeExtName( std::string strSrcName, std::string strExtName )` → [`ChangeExtName`](../../../symbols/bc.md#sym-bc6c81bcde814f05ae41257d11f6578ec1180b1a)
- [L1634–1669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1634-L1669) `void LPD3DXMESH_Save( CSerialFile& SFile, LPD3DXMESH pMesh )` → [`LPD3DXMESH_Save`](../../../symbols/c5.md#sym-c550a2c446ef9e1c2d8d1634dfb146eccefd8244)
- [L1671–1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1671-L1680) `void SetSubSetNum( LPD3DXMESH pMesh, const D3DXATTRIBUTERANGE& pAttrib )` → [`SetSubSetNum`](../../../symbols/7e.md#sym-7e7d276631bf748c7ee4f5ec462ef4847c9c564e)
- [L1682–1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1682-L1730) `void LPD3DXMESH_Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile, LPD3DXMESH& pMesh )` → [`LPD3DXMESH_Load`](../../../symbols/55.md#sym-55a06560c354a63066577e6cdd0b646455eb1e6d)
- [L1733–1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1733-L1752) `void MakeFolder(const char *dir)` → [`MakeFolder`](../../../symbols/2c.md#sym-2c6abca24e6c742afc4463eea3e019a03aa16f91)
- [L1754–1797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1754-L1797) `void D3DXClipVolumeTransform ( CLIPVOLUME &sOut, const CLIPVOLUME &sCV, const D3DXMATRIX& matWorld )` → [`D3DXClipVolumeTransform`](../../../symbols/56.md#sym-5666979b77eaa31154060018c18aacbf7aac1709)
- [L1799–1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1799-L1820) `void D3DXMatrixMultiply_MM ( D3DXMATRIX& sOut, const D3DXMATRIX& sM1, const D3DXMATRIX& sM2 )` → [`D3DXMatrixMultiply_MM`](../../../symbols/14.md#sym-144f919793d11110a1faf950861b20b1fa013965)
- [L1822–1840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1822-L1840) `void D3DXMatrixMultiply_RM ( D3DXMATRIX& sOut, const D3DXMATRIX& sRotate, const D3DXMATRIX& sM )` → [`D3DXMatrixMultiply_RM`](../../../symbols/10.md#sym-1093588b877b210635b16071b6f381934a2f46e4)
- [L1842–1860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1842-L1860) `void D3DXMatrixMultiply_RM2 ( const D3DXMATRIX& sRotate, D3DXMATRIX& sOut )` → [`D3DXMatrixMultiply_RM2`](../../../symbols/05.md#sym-054ee4d4146dc2f6f72c0e24b1d8ef7175afbce8)
- [L1862–1886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1862-L1886) `void D3DXMatrixMultiply_RM3 ( D3DXMATRIX& sOut, const D3DXMATRIX& sRotate )` → [`D3DXMatrixMultiply_RM3`](../../../symbols/20.md#sym-207f70b141cf871a3ab35b298e998f33710c68ad)
- [L1888–1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1888-L1893) `void D3DXMatrixMultiply_SM_fUp ( const float& fScale, D3DXMATRIX& sOut )` → [`D3DXMatrixMultiply_SM_fUp`](../../../symbols/71.md#sym-71ae5d6b5873581165cc193341ce7d3fc4f4423b)
- [L1895–1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1895-L1903) `void D3DXMatrixMultiply_SM_fDown ( const float& fScale, D3DXMATRIX& sOut )` → [`D3DXMatrixMultiply_SM_fDown`](../../../symbols/b5.md#sym-b5f07e144d91135380aafb32d885f7e838e164b8)
- [L1905–1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1905-L1910) `void D3DXMatrixMultiply_SM ( D3DXMATRIX& sOut, const D3DXVECTOR3& vScale )` → [`D3DXMatrixMultiply_SM`](../../../symbols/ea.md#sym-ea25a932710c4538d15152d69aaaff1f02c5f2ee)
- [L1912–1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1912-L1918) `void D3DXMatrixMultiply_MIRROR ( D3DXMATRIX& sOut )` → [`D3DXMatrixMultiply_MIRROR`](../../../symbols/22.md#sym-22beef8df516be1feff43db0d46a9d7b5087080e)
- [L1920–1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1920-L1936) `void D3DXMatrixBillboard ( D3DXMATRIX& sOut, const D3DXVECTOR3 *Dir )` → [`D3DXMatrixBillboard`](../../../symbols/15.md#sym-154b8ceb8eff4106786237fedeab29170d19dbb1)
- [L1938–1944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1938-L1944) `void D3DXMatrixBillboardGround ( D3DXMATRIX& sOut )` → [`D3DXMatrixBillboardGround`](../../../symbols/8a.md#sym-8a0644d1e3e61fa3c500e0ef071fa73d0af8b443)
- [L1946–1986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1946-L1986) `void D3DXMatrixAABBTransform( D3DXVECTOR3& vMax, D3DXVECTOR3& vMin, const D3DXMATRIX& sM )` → [`D3DXMatrixAABBTransform`](../../../symbols/b2.md#sym-b286aa03cb95cc41f3084bcab41042c45cabe331)
- [L1988–2055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L1988-L2055) `BOOL IsEqual( const D3DXVECTOR3& vScale, const D3DXQUATERNION& sQuat, const D3DXMATRIX& matWorld )` → [`IsEqual`](../../../symbols/22.md#sym-22d310211b772bdd398388032391a25523494f14)
- [L2057–2099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2057-L2099) `D3DXQUATERNION* D3DXFromMatrixToQuaternion(D3DXQUATERNION *pOut, const D3DXMATRIX *pM)` → [`D3DXFromMatrixToQuaternion`](../../../symbols/84.md#sym-84779badfeb7cd28c36a37266e6b9f98ca091352)
- [L2102–2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2102-L2190) `BOOL IsQuatLikeMat( const D3DXVECTOR3& vScale, D3DXQUATERNION& sQuat, const D3DXMATRIX& matWorld )` → [`IsQuatLikeMat`](../../../symbols/57.md#sym-57633a641ac6b116d19144d408909da0387070ef)
- [L2192–2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2192-L2235) `BOOL GetQuaternion( D3DXVECTOR3& vScale, D3DXQUATERNION& sQuat, D3DXMATRIX matWorld )` → [`GetQuaternion`](../../../symbols/75.md#sym-758b14c12fa963c92cdfe5c2d87954bf4681ebe4)
- [L2239–2352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2239-L2352) `BOOL D3DXMatrixToSQT( D3DXVECTOR3& vScale, D3DXQUATERNION& sQuat, D3DXVECTOR3 &Trans, D3DXMATRIX matWorldIN )` → [`D3DXMatrixToSQT`](../../../symbols/97.md#sym-97ca26449ad934ea431b09aa65fdf23c96c8ba70)
- [L2360–2387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L2360-L2387) `void build_sqrt_table()` → [`build_sqrt_table`](../../../symbols/c3.md#sym-c3f6a3cb2de91094c8d9b8ccd867c1ef89860d33)


### D3DXVec3Combine — [L12–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L12-L23)

`void D3DXVec3Combine ( D3DXVECTOR3* pCOMBINE, const D3DXVECTOR3* V1, const float fScale1, const D3DXVECTOR3* v2, const float fScale2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L16) **call_expression** `GASSERT ( pCOMBINE )`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L17) **call_expression** `GASSERT ( V1 )`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L18) **call_expression** `GASSERT ( v2 )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L20) **assignment_expression** `pCOMBINE->x = ( V1->x * fScale1 ) + ( v2->x * fScale2 )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L20) **binary_expression** `( V1->x * fScale1 ) + ( v2->x * fScale2 )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L20) **binary_expression** `V1->x * fScale1`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L20) **binary_expression** `v2->x * fScale2`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L21) **assignment_expression** `pCOMBINE->y = ( V1->y * fScale1 ) + ( v2->y * fScale2 )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L21) **binary_expression** `( V1->y * fScale1 ) + ( v2->y * fScale2 )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L21) **binary_expression** `V1->y * fScale1`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L21) **binary_expression** `v2->y * fScale2`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L22) **assignment_expression** `pCOMBINE->z = ( V1->z * fScale1 ) + ( v2->z * fScale2 )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L22) **binary_expression** `( V1->z * fScale1 ) + ( v2->z * fScale2 )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L22) **binary_expression** `V1->z * fScale1`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L22) **binary_expression** `v2->z * fScale2`


### Determinant3X3 — [L27–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L27-L34)

`static float Determinant3X3 ( float a1, float a2, float a3, float b1, float b2, float b3, float c1, float c2, float c3 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L31) **binary_expression** `a1 * __DETERM2X2__ ( b2, b3, c2, c3 )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L31) **call_expression** `__DETERM2X2__ ( b2, b3, c2, c3 )`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L31-L32) **binary_expression** `a1 * __DETERM2X2__ ( b2, b3, c2, c3 ) - b1 * __DETERM2X2__ ( a2, a3, c2, c3 )`
- [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L31-L33) **binary_expression** `a1 * __DETERM2X2__ ( b2, b3, c2, c3 ) - b1 * __DETERM2X2__ ( a2, a3, c2, c3 ) + c1 * __DETERM2X2__ ( a2, a3, b2, b3 )`
- [L31–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L31-L33) **return_statement** `return a1 * __DETERM2X2__ ( b2, b3, c2, c3 ) - b1 * __DETERM2X2__ ( a2, a3, c2, c3 ) + c1 * __DETERM2X2__ ( a2, a3, b2, b3 );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L32) **binary_expression** `b1 * __DETERM2X2__ ( a2, a3, c2, c3 )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L32) **call_expression** `__DETERM2X2__ ( a2, a3, c2, c3 )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L33) **binary_expression** `c1 * __DETERM2X2__ ( a2, a3, b2, b3 )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L33) **call_expression** `__DETERM2X2__ ( a2, a3, b2, b3 )`


### D3DXMatrixDeterminantX — [L36–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L36-L54)

`float D3DXMatrixDeterminantX ( const D3DXMATRIX* pM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L38) **call_expression** `GASSERT ( pM )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L45) **assignment_expression** `a1 = pM->_11`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L45) **assignment_expression** `b1 = pM->_12`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L45) **assignment_expression** `c1 = pM->_13`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L45) **assignment_expression** `d1 = pM->_14`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L46) **assignment_expression** `a2 = pM->_21`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L46) **assignment_expression** `b2 = pM->_22`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L46) **assignment_expression** `c2 = pM->_23`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L46) **assignment_expression** `d2 = pM->_24`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L47) **assignment_expression** `a3 = pM->_31`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L47) **assignment_expression** `b3 = pM->_32`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L47) **assignment_expression** `c3 = pM->_33`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L47) **assignment_expression** `d3 = pM->_34`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L48) **assignment_expression** `a4 = pM->_41`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L48) **assignment_expression** `b4 = pM->_42`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L48) **assignment_expression** `c4 = pM->_43`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L48) **assignment_expression** `d4 = pM->_44`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L50) **binary_expression** `a1 * Determinant3X3 ( b2, b3, b4, c2, c3, c4, d2, d3, d4 )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L50) **call_expression** `Determinant3X3 ( b2, b3, b4, c2, c3, c4, d2, d3, d4 )`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L50-L51) **binary_expression** `a1 * Determinant3X3 ( b2, b3, b4, c2, c3, c4, d2, d3, d4 ) - b1 * Determinant3X3 ( a2, a3, a4, c2, c3, c4, d2, d3, d4 )`
- [L50–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L50-L52) **binary_expression** `a1 * Determinant3X3 ( b2, b3, b4, c2, c3, c4, d2, d3, d4 ) - b1 * Determinant3X3 ( a2, a3, a4, c2, c3, c4, d2, d3, d4 ) + c1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, d2, d3, d4 )`
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L50-L53) **binary_expression** `a1 * Determinant3X3 ( b2, b3, b4, c2, c3, c4, d2, d3, d4 ) - b1 * Determinant3X3 ( a2, a3, a4, c2, c3, c4, d2, d3, d4 ) + c1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, d2, d3, d4 ) - d1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, c2, c3, c4 )`
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L50-L53) **return_statement** `return a1 * Determinant3X3 ( b2, b3, b4, c2, c3, c4, d2, d3, d4 ) - b1 * Determinant3X3 ( a2, a3, a4, c2, c3, c4, d2, d3, d4 ) + c1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, d2, d3, d4 ) - d1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, c2, c3, c4 );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L51) **binary_expression** `b1 * Determinant3X3 ( a2, a3, a4, c2, c3, c4, d2, d3, d4 )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L51) **call_expression** `Determinant3X3 ( a2, a3, a4, c2, c3, c4, d2, d3, d4 )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L52) **binary_expression** `c1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, d2, d3, d4 )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L52) **call_expression** `Determinant3X3 ( a2, a3, a4, b2, b3, b4, d2, d3, d4 )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L53) **binary_expression** `d1 * Determinant3X3 ( a2, a3, a4, b2, b3, b4, c2, c3, c4 )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L53) **call_expression** `Determinant3X3 ( a2, a3, a4, b2, b3, b4, c2, c3, c4 )`


### D3DXMatrixDecomp — [L56–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L56-L175)

`BOOL D3DXMatrixDecomp ( const D3DMATRIX &Mat, DXDECOMP &Decomp )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L65) **assignment_expression** `mLocal = Mat`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L68) **binary_expression** `mLocal._44 == 0.0f`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L68) **if_statement** `if ( mLocal._44 == 0.0f )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L68) **return_statement** `return FALSE;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L70) **assignment_expression** `fTemp = 1.0f / mLocal._44`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L70) **binary_expression** `1.0f / mLocal._44`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L71) **assignment_expression** `i = 0`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L71) **binary_expression** `i < 4`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L71) **for_statement** `for ( i = 0; i < 4; i++ )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L71) **update_expression** `i++`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L72) **assignment_expression** `j = 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L72) **binary_expression** `j < 4`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L72) **for_statement** `for ( j = 0; j < 4; j++ )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L72) **update_expression** `j++`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L74) **assignment_expression** `mLocal.m[i][j] *= fTemp`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L77) **assignment_expression** `mPerspect = mLocal`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L78) **assignment_expression** `mPerspect._14 = 0.0f`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L79) **assignment_expression** `mPerspect._24 = 0.0f`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L80) **assignment_expression** `mPerspect._34 = 0.0f`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L81) **assignment_expression** `mPerspect._44 = 1.0f`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L85) **assignment_expression** `fDeterminant = D3DXMatrixDeterminantX ( &mPerspect ) == 0.0f`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L85) **binary_expression** `D3DXMatrixDeterminantX ( &mPerspect ) == 0.0f`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L85) **call_expression** `D3DXMatrixDeterminantX ( &mPerspect )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L85) **if_statement** `if ( fDeterminant = D3DXMatrixDeterminantX ( &mPerspect ) == 0.0f )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L86) **return_statement** `return FALSE;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L88) **binary_expression** `mLocal._14 != 0.0f`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L88) **binary_expression** `mLocal._14 != 0.0f \|\| mLocal._24 != 0.0f`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L88) **binary_expression** `mLocal._14 != 0.0f \|\| mLocal._24 != 0.0f \|\| mLocal._34 != 0.0f`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L88) **binary_expression** `mLocal._24 != 0.0f`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L88) **binary_expression** `mLocal._34 != 0.0f`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L88) **if_statement** `if ( mLocal._14 != 0.0f \|\| mLocal._24 != 0.0f \|\| mLocal._34 != 0.0f )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L90) **assignment_expression** `prhs.x = mLocal._14`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L91) **assignment_expression** `prhs.y = mLocal._24`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L92) **assignment_expression** `prhs.z = mLocal._34`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L93) **assignment_expression** `prhs.w = mLocal._44`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L95) **call_expression** `D3DXMatrixInverse ( &mInvPerspect, &fDeterminant, &mPerspect )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L97) **call_expression** `D3DXMatrixTranspose ( &mTempInvPerspect, &mInvPerspect )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L99) **call_expression** `D3DXVec4Transform ( &psol, &prhs, &mTempInvPerspect )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L101) **assignment_expression** `Decomp[DECOMP_PERSPX] = psol.x`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L102) **assignment_expression** `Decomp[DECOMP_PERSPY] = psol.y`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L103) **assignment_expression** `Decomp[DECOMP_PERSPZ] = psol.z`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L104) **assignment_expression** `Decomp[DECOMP_PERSPW] = psol.w`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L106) **assignment_expression** `mLocal._14 = mLocal._24 = mLocal._34 = 0.0f`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L106) **assignment_expression** `mLocal._24 = mLocal._34 = 0.0f`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L106) **assignment_expression** `mLocal._34 = 0.0f`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L107) **assignment_expression** `mLocal._44 = 1.0f`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L111) **assignment_expression** `Decomp[DECOMP_PERSPX] = 0.0f`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L112) **assignment_expression** `Decomp[DECOMP_PERSPY] = 0.0f`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L113) **assignment_expression** `Decomp[DECOMP_PERSPZ] = 0.0f`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L114) **assignment_expression** `Decomp[DECOMP_PERSPW] = 0.0f`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L117) **assignment_expression** `i = 0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L117) **binary_expression** `i < 3`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L117) **for_statement** `for ( i = 0; i < 3; i++ )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L117) **update_expression** `i++`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L119) **assignment_expression** `Decomp[DECOMP_TRANSX + i] = mLocal.m[3][i]`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L119) **binary_expression** `DECOMP_TRANSX + i`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L120) **assignment_expression** `mLocal.m[3][i] = 0.0f`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L123) **assignment_expression** `i = 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L123) **binary_expression** `i < 3`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L123) **for_statement** `for ( i = 0; i < 3; i++ )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L123) **update_expression** `i++`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L125) **assignment_expression** `row[i].x = mLocal.m[i][0]`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L126) **assignment_expression** `row[i].y = mLocal.m[i][1]`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L127) **assignment_expression** `row[i].z = mLocal.m[i][2]`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L130) **assignment_expression** `Decomp[DECOMP_SCALEX] = D3DXVec3Length ( &row[0] )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L130) **call_expression** `D3DXVec3Length ( &row[0] )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L131) **call_expression** `D3DXVec3Normalize ( &row[0], &row[0] )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L132) **assignment_expression** `Decomp[DECOMP_SHEARXY] = D3DXVec3Dot ( &row[0], &row[1] )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L132) **call_expression** `D3DXVec3Dot ( &row[0], &row[1] )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L133) **call_expression** `D3DXVec3Combine ( &row[1], &row[1], 1.0, &row[0], -Decomp[DECOMP_SHEARXY] )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L133) **unary_expression** `-Decomp[DECOMP_SHEARXY]`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L135) **assignment_expression** `Decomp[DECOMP_SCALEY] = D3DXVec3Length ( &row[1] )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L135) **call_expression** `D3DXVec3Length ( &row[1] )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L136) **call_expression** `D3DXVec3Normalize ( &row[1], &row[1] )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L137) **assignment_expression** `Decomp[DECOMP_SHEARXY] /= Decomp[DECOMP_SCALEY]`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L139) **assignment_expression** `Decomp[DECOMP_SHEARXZ] = D3DXVec3Dot ( &row[0], &row[2] )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L139) **call_expression** `D3DXVec3Dot ( &row[0], &row[2] )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L140) **call_expression** `D3DXVec3Combine ( &row[2], &row[2], 1.0f, &row[0], -Decomp[DECOMP_SHEARXZ] )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L140) **unary_expression** `-Decomp[DECOMP_SHEARXZ]`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L141) **assignment_expression** `Decomp[DECOMP_SHEARYZ] = D3DXVec3Dot ( &row[1], &row[2] )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L141) **call_expression** `D3DXVec3Dot ( &row[1], &row[2] )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L142) **call_expression** `D3DXVec3Combine ( &row[2], &row[2], 1.0f, &row[1], -Decomp[DECOMP_SHEARYZ] )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L142) **unary_expression** `-Decomp[DECOMP_SHEARYZ]`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L144) **assignment_expression** `Decomp[DECOMP_SCALEZ] = D3DXVec3Length ( &row[2] )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L144) **call_expression** `D3DXVec3Length ( &row[2] )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L145) **call_expression** `D3DXVec3Normalize ( &row[2], &row[2] )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L146) **assignment_expression** `Decomp[DECOMP_SHEARXZ] /= Decomp[DECOMP_SCALEZ]`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L147) **assignment_expression** `Decomp[DECOMP_SHEARYZ] /= Decomp[DECOMP_SCALEZ]`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L149) **call_expression** `D3DXVec3Cross ( &pdum3, &row[1], &row[2] )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L151) **binary_expression** `D3DXVec3Dot ( &row[0], &pdum3 ) < 0`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L151) **call_expression** `D3DXVec3Dot ( &row[0], &pdum3 )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L151) **if_statement** `if ( D3DXVec3Dot ( &row[0], &pdum3 ) < 0 )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L153) **assignment_expression** `i = 0`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L153) **binary_expression** `i < 3`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L153) **for_statement** `for ( i = 0; i < 3; i++ )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L153) **update_expression** `i++`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L157) **assignment_expression** `Decomp[DECOMP_SCALEX + i] *= -(Decomp[DECOMP_SCALEX + i])`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L157) **binary_expression** `DECOMP_SCALEX + i`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L157) **unary_expression** `-(Decomp[DECOMP_SCALEX + i])`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L158) **assignment_expression** `row[i] *= -1.0f`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L162) **assignment_expression** `Decomp[DECOMP_ROTATEX] = (float) asin ( -row[0].z )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L162) **call_expression** `asin ( -row[0].z )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L162) **cast_expression** `(float) asin ( -row[0].z )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L162) **unary_expression** `-row[0].z`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L163) **binary_expression** `cosf ( Decomp[DECOMP_ROTATEX] ) != 0.0f`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L163) **call_expression** `cosf ( Decomp[DECOMP_ROTATEX] )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L163) **if_statement** `if ( cosf ( Decomp[DECOMP_ROTATEX] ) != 0.0f )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L165) **assignment_expression** `Decomp[DECOMP_ROTATEY] = (float) atan2 ( row[1].z, row[2].z )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L165) **call_expression** `atan2 ( row[1].z, row[2].z )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L165) **cast_expression** `(float) atan2 ( row[1].z, row[2].z )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L166) **assignment_expression** `Decomp[DECOMP_ROTATEZ] = (float) atan2 ( row[0].y, row[0].x )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L166) **call_expression** `atan2 ( row[0].y, row[0].x )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L166) **cast_expression** `(float) atan2 ( row[0].y, row[0].x )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L170) **assignment_expression** `Decomp[DECOMP_ROTATEY] = (float) atan2 ( row[1].x, row[1].y )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L170) **call_expression** `atan2 ( row[1].x, row[1].y )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L170) **cast_expression** `(float) atan2 ( row[1].x, row[1].y )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L171) **assignment_expression** `Decomp[DECOMP_ROTATEZ] = 0`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L174) **return_statement** `return TRUE;`


### D3DXMatrixDecompX — [L177–197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L177-L197)

`BOOL D3DXMatrixDecompX ( const D3DMATRIX &Mat, D3DXVECTOR3 &vTrans, D3DXVECTOR3 &vRotate, D3DXVECTOR3 &vScale )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L182) **call_expression** `D3DXMatrixDecomp ( Mat, Decomp )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L182) **if_statement** `if ( !D3DXMatrixDecomp ( Mat, Decomp ) )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L182) **return_statement** `return FALSE;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L182) **unary_expression** `!D3DXMatrixDecomp ( Mat, Decomp )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L184) **assignment_expression** `vRotate.x = Decomp[DECOMP_ROTATEX]`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L185) **assignment_expression** `vRotate.y = Decomp[DECOMP_ROTATEY]`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L186) **assignment_expression** `vRotate.z = Decomp[DECOMP_ROTATEZ]`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L188) **assignment_expression** `vTrans.x = Decomp[DECOMP_TRANSX]`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L189) **assignment_expression** `vTrans.y = Decomp[DECOMP_TRANSY]`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L190) **assignment_expression** `vTrans.z = Decomp[DECOMP_TRANSZ]`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L192) **assignment_expression** `vScale.x = Decomp[DECOMP_SCALEX]`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L193) **assignment_expression** `vScale.y = Decomp[DECOMP_SCALEY]`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L194) **assignment_expression** `vScale.z = Decomp[DECOMP_SCALEZ]`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L196) **return_statement** `return TRUE;`


### D3DXMatrixCompX — [L199–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L199-L218)

`BOOL D3DXMatrixCompX ( D3DMATRIX &Mat, const D3DXVECTOR3 &vTrans, const D3DXVECTOR3 &vRotate, const D3DXVECTOR3 &vScale )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L204) **call_expression** `D3DXMatrixTranslation ( &matTrans, vTrans.x, vTrans.y, vTrans.z )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L206) **call_expression** `D3DXQuaternionRotationYawPitchRoll ( &qRotate, vRotate.x, vRotate.y, vRotate.z )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L207) **call_expression** `D3DXMatrixRotationQuaternion ( &matRotate, &qRotate )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L209) **call_expression** `D3DXMatrixScaling ( &matScale, vScale.x, vScale.y, vScale.z )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L215) **assignment_expression** `Mat = matScale * matRotate * matTrans`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L215) **binary_expression** `matScale * matRotate`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L215) **binary_expression** `matScale * matRotate * matTrans`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L217) **return_statement** `return TRUE;`


### DxBillboardLookAt — [L230–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L230-L275)

`D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L261) **assignment_expression** `MATBILLBOARD._11 = matView._11`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L261) **assignment_expression** `MATBILLBOARD._21 = matView._21`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L261) **assignment_expression** `MATBILLBOARD._31 = matView._31`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L262) **assignment_expression** `MATBILLBOARD._12 = matView._12`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L262) **assignment_expression** `MATBILLBOARD._22 = matView._22`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L262) **assignment_expression** `MATBILLBOARD._32 = matView._32`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L263) **assignment_expression** `MATBILLBOARD._13 = matView._13`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L263) **assignment_expression** `MATBILLBOARD._23 = matView._23`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L263) **assignment_expression** `MATBILLBOARD._33 = matView._33`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L265) **call_expression** `D3DXMatrixInverse ( &MATBILLBOARD, NULL, &MATBILLBOARD )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L267) **assignment_expression** `MATBILLBOARD._14 = MATBILLBOARD._24 = MATBILLBOARD._34 = 0.f`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L267) **assignment_expression** `MATBILLBOARD._24 = MATBILLBOARD._34 = 0.f`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L267) **assignment_expression** `MATBILLBOARD._34 = 0.f`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L268) **assignment_expression** `MATBILLBOARD._44 = 1.f`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L270) **assignment_expression** `MATBILLBOARD._41 = BillboardPos->x`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L271) **assignment_expression** `MATBILLBOARD._42 = BillboardPos->y`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L272) **assignment_expression** `MATBILLBOARD._43 = BillboardPos->z`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L274) **return_statement** `return MATBILLBOARD;`


### DxBillboardLookAt — [L277–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L277-L298)

`D3DMATRIX& DxBillboardLookAt ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos, D3DXVECTOR3 *UpPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L279) **binary_expression** `*CarmeraPos - *BillboardPos`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L279) **init_declarator** `View = *CarmeraPos - *BillboardPos`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L280) **call_expression** `D3DXVec3Normalize ( &View, &View )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L282) **call_expression** `D3DXVec3Dot ( UpPos, &View )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L282) **init_declarator** `angle = D3DXVec3Dot ( UpPos, &View )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L283) **binary_expression** `*UpPos - angle*View`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L283) **binary_expression** `angle*View`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L283) **init_declarator** `Up = *UpPos - angle*View`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L284) **call_expression** `D3DXVec3Normalize ( &Up, &Up )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L287) **call_expression** `D3DXVec3Cross ( &Left, &View, &Up )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L289) **assignment_expression** `MatBillBoard._11 = Left.x`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L289) **assignment_expression** `MatBillBoard._21 = Up.x`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L289) **assignment_expression** `MatBillBoard._31 = View.x`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L290) **assignment_expression** `MatBillBoard._12 = Left.y`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L290) **assignment_expression** `MatBillBoard._22 = Up.y`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L290) **assignment_expression** `MatBillBoard._32 = View.y`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L291) **assignment_expression** `MatBillBoard._13 = Left.z`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L291) **assignment_expression** `MatBillBoard._23 = Up.z`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L291) **assignment_expression** `MatBillBoard._33 = View.z`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L293) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L294) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L295) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L297) **return_statement** `return MatBillBoard;`


### DxBillboardLookAtHeight — [L300–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L300-L316)

`D3DXMATRIX& DxBillboardLookAtHeight ( D3DXVECTOR3 *BillboardPos, D3DXMATRIX &matView )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L302) **assignment_expression** `MATBILLBOARD._11 = matView._11`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L302) **assignment_expression** `MATBILLBOARD._21 = 0.f`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L302) **assignment_expression** `MATBILLBOARD._31 = matView._31`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L303) **assignment_expression** `MATBILLBOARD._12 = 0.f`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L303) **assignment_expression** `MATBILLBOARD._22 = 1.f`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L303) **assignment_expression** `MATBILLBOARD._32 = 0.f`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L304) **assignment_expression** `MATBILLBOARD._13 = matView._13`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L304) **assignment_expression** `MATBILLBOARD._23 = 0.f`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L304) **assignment_expression** `MATBILLBOARD._33 = matView._33`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L306) **call_expression** `D3DXMatrixInverse ( &MATBILLBOARD, NULL, &MATBILLBOARD )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L308) **assignment_expression** `MATBILLBOARD._14 = MATBILLBOARD._24 = MATBILLBOARD._34 = 0.f`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L308) **assignment_expression** `MATBILLBOARD._24 = MATBILLBOARD._34 = 0.f`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L308) **assignment_expression** `MATBILLBOARD._34 = 0.f`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L309) **assignment_expression** `MATBILLBOARD._44 = 1.f`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L311) **assignment_expression** `MATBILLBOARD._41 = BillboardPos->x`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L312) **assignment_expression** `MATBILLBOARD._42 = BillboardPos->y`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L313) **assignment_expression** `MATBILLBOARD._43 = BillboardPos->z`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L315) **return_statement** `return MATBILLBOARD;`


### DxBillboardLookAtGround — [L318–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L318-L343)

`D3DMATRIX& DxBillboardLookAtGround ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L320) **binary_expression** `*CarmeraPos - *BillboardPos`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L320) **init_declarator** `View = *CarmeraPos - *BillboardPos`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L321) **call_expression** `D3DXVec3Normalize ( &View, &View )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L322) **assignment_expression** `View.y = 100.f`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L323) **call_expression** `D3DXVec3Normalize ( &View, &View )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L325) **call_expression** `D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L325) **init_declarator** `WorldUp = D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L327) **call_expression** `D3DXVec3Dot ( &WorldUp, &View )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L327) **init_declarator** `angle = D3DXVec3Dot ( &WorldUp, &View )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L328) **binary_expression** `WorldUp - angle*View`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L328) **binary_expression** `angle*View`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L328) **init_declarator** `Up = WorldUp - angle*View`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L329) **call_expression** `D3DXVec3Normalize ( &Up, &Up )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L332) **call_expression** `D3DXVec3Cross ( &Left, &View, &Up )`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L334) **assignment_expression** `MatBillBoard._11 = Left.x`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L334) **assignment_expression** `MatBillBoard._21 = Up.x`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L334) **assignment_expression** `MatBillBoard._31 = View.x`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L335) **assignment_expression** `MatBillBoard._12 = Left.y`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L335) **assignment_expression** `MatBillBoard._22 = Up.y`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L335) **assignment_expression** `MatBillBoard._32 = View.y`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L336) **assignment_expression** `MatBillBoard._13 = Left.z`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L336) **assignment_expression** `MatBillBoard._23 = Up.z`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L336) **assignment_expression** `MatBillBoard._33 = View.z`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L338) **assignment_expression** `MatBillBoard._41 = (*BillboardPos).x`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L339) **assignment_expression** `MatBillBoard._42 = (*BillboardPos).y`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L340) **assignment_expression** `MatBillBoard._43 = (*BillboardPos).z`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L342) **return_statement** `return MatBillBoard;`


### DxBillboardLookAtDir — [L345–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L345-L388)

`D3DMATRIX& DxBillboardLookAtDir ( D3DXVECTOR3 *BillboardPos, D3DXVECTOR3 *CarmeraPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L347) **binary_expression** `*BillboardPos - *CarmeraPos`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L347) **init_declarator** `View = *BillboardPos - *CarmeraPos`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L348) **call_expression** `D3DXVec3Normalize ( &View, &View )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L350) **binary_expression** `(View.x==0.f) && (View.z==0.f)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L350) **binary_expression** `View.x==0.f`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L350) **binary_expression** `View.z==0.f`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L350) **if_statement** `if ( (View.x==0.f) && (View.z==0.f) )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L352) **binary_expression** `(View.y==1.f) \|\| (View.y==0.f)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L352) **binary_expression** `View.y==0.f`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L352) **binary_expression** `View.y==1.f`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L352) **if_statement** `if ( (View.y==1.f) \|\| (View.y==0.f) )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L354) **assignment_expression** `MatBillBoard._11 = 1.f`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L354) **assignment_expression** `MatBillBoard._21 = 0.f`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L354) **assignment_expression** `MatBillBoard._31 = 0.f`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L355) **assignment_expression** `MatBillBoard._12 = 0.f`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L355) **assignment_expression** `MatBillBoard._22 = 1.f`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L355) **assignment_expression** `MatBillBoard._32 = 0.f`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L356) **assignment_expression** `MatBillBoard._13 = 0.f`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L356) **assignment_expression** `MatBillBoard._23 = 0.f`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L356) **assignment_expression** `MatBillBoard._33 = 1.f`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L357) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L357) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L357) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L358) **return_statement** `return MatBillBoard;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L360) **binary_expression** `View.y==-1.f`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L360) **if_statement** `if ( View.y==-1.f )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L362) **assignment_expression** `MatBillBoard._11 = -1.f`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L362) **assignment_expression** `MatBillBoard._21 = 0.f`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L362) **assignment_expression** `MatBillBoard._31 = 0.f`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L363) **assignment_expression** `MatBillBoard._12 = 0.f`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L363) **assignment_expression** `MatBillBoard._22 = -1.f`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L363) **assignment_expression** `MatBillBoard._32 = 0.f`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L364) **assignment_expression** `MatBillBoard._13 = 0.f`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L364) **assignment_expression** `MatBillBoard._23 = 0.f`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L364) **assignment_expression** `MatBillBoard._33 = -1.f`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L365) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L365) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L365) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L366) **return_statement** `return MatBillBoard;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L370) **call_expression** `D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L370) **init_declarator** `WorldUp = D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L372) **call_expression** `D3DXVec3Dot ( &WorldUp, &View )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L372) **init_declarator** `angle = D3DXVec3Dot ( &WorldUp, &View )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L373) **binary_expression** `WorldUp - angle*View`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L373) **binary_expression** `angle*View`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L373) **init_declarator** `Up = WorldUp - angle*View`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L374) **call_expression** `D3DXVec3Normalize ( &Up, &Up )`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L377) **call_expression** `D3DXVec3Cross ( &Left, &View, &Up )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L379) **assignment_expression** `MatBillBoard._11 = Left.x`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L379) **assignment_expression** `MatBillBoard._21 = View.x`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L379) **assignment_expression** `MatBillBoard._31 = Up.x`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L380) **assignment_expression** `MatBillBoard._12 = Left.y`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L380) **assignment_expression** `MatBillBoard._22 = View.y`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L380) **assignment_expression** `MatBillBoard._32 = Up.y`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L381) **assignment_expression** `MatBillBoard._13 = Left.z`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L381) **assignment_expression** `MatBillBoard._23 = View.z`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L381) **assignment_expression** `MatBillBoard._33 = Up.z`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L383) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L384) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L385) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L387) **return_statement** `return MatBillBoard;`


### DxBillboardLookAtDir — [L390–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L390-L433)

`D3DMATRIX& DxBillboardLookAtDir ( const D3DXVECTOR3 *Dir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L393) **call_expression** `D3DXVec3Normalize ( &vDir, Dir )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L395) **binary_expression** `(vDir.x==0.f) && (vDir.z==0.f)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L395) **binary_expression** `vDir.x==0.f`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L395) **binary_expression** `vDir.z==0.f`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L395) **if_statement** `if ( (vDir.x==0.f) && (vDir.z==0.f) )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L397) **binary_expression** `(vDir.y==1.f) \|\| (vDir.y==0.f)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L397) **binary_expression** `vDir.y==0.f`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L397) **binary_expression** `vDir.y==1.f`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L397) **if_statement** `if ( (vDir.y==1.f) \|\| (vDir.y==0.f) )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L399) **assignment_expression** `MatBillBoard._11 = 1.f`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L399) **assignment_expression** `MatBillBoard._21 = 0.f`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L399) **assignment_expression** `MatBillBoard._31 = 0.f`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L400) **assignment_expression** `MatBillBoard._12 = 0.f`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L400) **assignment_expression** `MatBillBoard._22 = 1.f`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L400) **assignment_expression** `MatBillBoard._32 = 0.f`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L401) **assignment_expression** `MatBillBoard._13 = 0.f`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L401) **assignment_expression** `MatBillBoard._23 = 0.f`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L401) **assignment_expression** `MatBillBoard._33 = 1.f`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L402) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L402) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L402) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L403) **return_statement** `return MatBillBoard;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L405) **binary_expression** `vDir.y==-1.f`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L405) **if_statement** `if ( vDir.y==-1.f )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L407) **assignment_expression** `MatBillBoard._11 = -1.f`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L407) **assignment_expression** `MatBillBoard._21 = 0.f`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L407) **assignment_expression** `MatBillBoard._31 = 0.f`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L408) **assignment_expression** `MatBillBoard._12 = 0.f`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L408) **assignment_expression** `MatBillBoard._22 = -1.f`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L408) **assignment_expression** `MatBillBoard._32 = 0.f`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L409) **assignment_expression** `MatBillBoard._13 = 0.f`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L409) **assignment_expression** `MatBillBoard._23 = 0.f`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L409) **assignment_expression** `MatBillBoard._33 = -1.f`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L410) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L410) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L410) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L411) **return_statement** `return MatBillBoard;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L415) **call_expression** `D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L415) **init_declarator** `WorldUp = D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L417) **call_expression** `D3DXVec3Dot ( &WorldUp, &vDir )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L417) **init_declarator** `angle = D3DXVec3Dot ( &WorldUp, &vDir )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L418) **binary_expression** `WorldUp - (angle*vDir)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L418) **binary_expression** `angle*vDir`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L418) **init_declarator** `Up = WorldUp - (angle*vDir)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L419) **call_expression** `D3DXVec3Normalize ( &Up, &Up )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L422) **call_expression** `D3DXVec3Cross ( &Left, &vDir, &Up )`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L424) **assignment_expression** `MatBillBoard._11 = Left.x`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L424) **assignment_expression** `MatBillBoard._21 = vDir.x`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L424) **assignment_expression** `MatBillBoard._31 = Up.x`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L425) **assignment_expression** `MatBillBoard._12 = Left.y`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L425) **assignment_expression** `MatBillBoard._22 = vDir.y`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L425) **assignment_expression** `MatBillBoard._32 = Up.y`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L426) **assignment_expression** `MatBillBoard._13 = Left.z`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L426) **assignment_expression** `MatBillBoard._23 = vDir.z`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L426) **assignment_expression** `MatBillBoard._33 = Up.z`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L428) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L429) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L430) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L432) **return_statement** `return MatBillBoard;`


### DxBillboardLookAtDirXZ — [L435–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L435-L457)

`D3DMATRIX& DxBillboardLookAtDirXZ ( D3DXVECTOR3 *Dir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L437) **call_expression** `D3DXVec3Normalize ( Dir, Dir )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L439) **call_expression** `D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L439) **init_declarator** `WorldUp = D3DXVECTOR3 ( 0.0f, 1.0f, 0.0f )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L441) **call_expression** `D3DXVec3Dot ( &WorldUp, Dir )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L441) **init_declarator** `angle = D3DXVec3Dot ( &WorldUp, Dir )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L442) **binary_expression** `WorldUp - angle*(*Dir)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L442) **binary_expression** `angle*(*Dir)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L442) **init_declarator** `Up = WorldUp - angle*(*Dir)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L443) **call_expression** `D3DXVec3Normalize ( &Up, &Up )`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L446) **call_expression** `D3DXVec3Cross ( &Left, Dir, &Up )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L448) **assignment_expression** `MatBillBoard._11 = Dir->x`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L448) **assignment_expression** `MatBillBoard._21 = Up.x`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L448) **assignment_expression** `MatBillBoard._31 = Left.x`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L449) **assignment_expression** `MatBillBoard._12 = Dir->y`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L449) **assignment_expression** `MatBillBoard._22 = Up.y`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L449) **assignment_expression** `MatBillBoard._32 = Left.y`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L450) **assignment_expression** `MatBillBoard._13 = Dir->z`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L450) **assignment_expression** `MatBillBoard._23 = Up.z`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L450) **assignment_expression** `MatBillBoard._33 = Left.z`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L452) **assignment_expression** `MatBillBoard._41 = 0.f`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L453) **assignment_expression** `MatBillBoard._42 = 0.f`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L454) **assignment_expression** `MatBillBoard._43 = 0.f`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L456) **return_statement** `return MatBillBoard;`


### DxSplit — [L459–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L459-L472)

`D3DXVECTOR3 DxSplit ( D3DXPLANE *vPlane, D3DXVECTOR3 *vPos1, D3DXVECTOR3 *vPos2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L462) **assignment_expression** `vPlaneNormal = D3DXVECTOR3 ( vPlane->a, vPlane->b, vPlane->c )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L462) **call_expression** `D3DXVECTOR3 ( vPlane->a, vPlane->b, vPlane->c )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L464) **call_expression** `D3DXVec3Dot ( &(*vPos1), &(vPlaneNormal) )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L464) **init_declarator** `aDot = D3DXVec3Dot ( &(*vPos1), &(vPlaneNormal) )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L465) **call_expression** `D3DXVec3Dot ( &(*vPos2), &(vPlaneNormal) )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L465) **init_declarator** `bDot = D3DXVec3Dot ( &(*vPos2), &(vPlaneNormal) )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L467) **binary_expression** `( - vPlane->d - aDot ) / ( bDot - aDot )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L467) **binary_expression** `- vPlane->d - aDot`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L467) **binary_expression** `bDot - aDot`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L467) **init_declarator** `scale = ( - vPlane->d - aDot ) / ( bDot - aDot )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L467) **unary_expression** `- vPlane->d`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L469) **binary_expression** `*vPos1 + ( scale * ( *vPos2 - *vPos1 ) )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L469) **binary_expression** `*vPos2 - *vPos1`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L469) **binary_expression** `scale * ( *vPos2 - *vPos1 )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L469) **init_declarator** `vChangePos = *vPos1 + ( scale * ( *vPos2 - *vPos1 ) )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L471) **return_statement** `return vChangePos;`


### DxBezier — [L474–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L474-L489)

`D3DXVECTOR3 DxBezier ( D3DXVECTOR3 vParent, D3DXVECTOR3 vPrevPos, D3DXVECTOR3 vPrevPos2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L479) **assignment_expression** `vMiddle = ( vParent + vPrevPos ) *0.5f`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L479) **binary_expression** `( vParent + vPrevPos ) *0.5f`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L479) **binary_expression** `vParent + vPrevPos`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L480) **assignment_expression** `vAdd = ( vPrevPos - vPrevPos2)*0.15f`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L480) **binary_expression** `( vPrevPos - vPrevPos2)*0.15f`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L480) **binary_expression** `vPrevPos - vPrevPos2`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L482) **assignment_expression** `vLenth = vParent - vPrevPos`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L482) **binary_expression** `vParent - vPrevPos`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L483) **assignment_expression** `fLength = D3DXVec3Length ( &vLenth )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L483) **call_expression** `D3DXVec3Length ( &vLenth )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L485) **call_expression** `D3DXVec3Normalize ( &vAdd, &vAdd )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L486) **assignment_expression** `vAdd = vAdd * fLength * 0.15f`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L486) **binary_expression** `vAdd * fLength`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L486) **binary_expression** `vAdd * fLength * 0.15f`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L488) **binary_expression** `vMiddle + vAdd`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L488) **return_statement** `return (vMiddle + vAdd);`


### VectortoRGBA — [L496–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L496-L504)

`DWORD VectortoRGBA( D3DXVECTOR3* v, FLOAT fHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L498) **binary_expression** `127.0f * v->x`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L498) **binary_expression** `127.0f * v->x + 128.0f`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L498) **call_expression** `(DWORD)( 127.0f * v->x + 128.0f )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L498) **init_declarator** `r = (DWORD)( 127.0f * v->x + 128.0f )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L499) **binary_expression** `127.0f * v->y`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L499) **binary_expression** `127.0f * v->y + 128.0f`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L499) **call_expression** `(DWORD)( 127.0f * v->y + 128.0f )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L499) **init_declarator** `g = (DWORD)( 127.0f * v->y + 128.0f )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L500) **binary_expression** `127.0f * v->z`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L500) **binary_expression** `127.0f * v->z + 128.0f`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L500) **call_expression** `(DWORD)( 127.0f * v->z + 128.0f )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L500) **init_declarator** `b = (DWORD)( 127.0f * v->z + 128.0f )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L501) **binary_expression** `255.0f * fHeight`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L501) **call_expression** `(DWORD)( 255.0f * fHeight )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L501) **init_declarator** `a = (DWORD)( 255.0f * fHeight )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `(a<<24L) + (r<<16L)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `(a<<24L) + (r<<16L) + (g<<8L)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `(a<<24L) + (r<<16L) + (g<<8L) + (b<<0L)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `a<<24L`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `b<<0L`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `g<<8L`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **binary_expression** `r<<16L`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L503) **return_statement** `return( (a<<24L) + (r<<16L) + (g<<8L) + (b<<0L) );`


### DxPosToTexUV — [L506–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L506-L538)

`D3DXVECTOR2 DxPosToTexUV( D3DXVECTOR3 vPos, const D3DXMATRIX& matVP, const DWORD dwWidth, const DWORD dwheight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L514) **call_expression** `D3DXMatrixIdentity(&texMat)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L518) **binary_expression** `0.5f + (0.5f / (float)dwWidth)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L518) **binary_expression** `0.5f / (float)dwWidth`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L518) **cast_expression** `(float)dwWidth`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L518) **init_declarator** `fOffsetX = 0.5f + (0.5f / (float)dwWidth)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L519) **binary_expression** `0.5f + (0.5f / (float)dwheight)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L519) **binary_expression** `0.5f / (float)dwheight`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L519) **cast_expression** `(float)dwheight`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L519) **init_declarator** `fOffsetY = 0.5f + (0.5f / (float)dwheight)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L521) **assignment_expression** `range = 0xFFFFFFFF >> (32 - 16)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L521) **binary_expression** `0xFFFFFFFF >> (32 - 16)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L521) **binary_expression** `32 - 16`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L523) **binary_expression** `-0.001f * (float)range`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L523) **cast_expression** `(float)range`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L523) **init_declarator** `fBias = -0.001f * (float)range`
- [L524–527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L524-L527) **init_declarator** `texScaleBiasMat( 0.5f, 0.0f, 0.0f, 0.0f, 0.0f, -0.5f, 0.0f, 0.0f, 0.0f, 0.0f, (float)range, 0.0f, fOffsetX, fOffsetY, fBias, 1.0f )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L526) **cast_expression** `(float)range`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L529) **call_expression** `D3DXMatrixMultiply(&texMat, &matVP, &texScaleBiasMat)`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **assignment_expression** `pD.x = texMat._11*vPos.x + texMat._21*vPos.y + texMat._31*vPos.z + texMat._41`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **binary_expression** `texMat._11*vPos.x`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **binary_expression** `texMat._11*vPos.x + texMat._21*vPos.y`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **binary_expression** `texMat._11*vPos.x + texMat._21*vPos.y + texMat._31*vPos.z`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **binary_expression** `texMat._11*vPos.x + texMat._21*vPos.y + texMat._31*vPos.z + texMat._41`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **binary_expression** `texMat._21*vPos.y`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L531) **binary_expression** `texMat._31*vPos.z`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **assignment_expression** `pD.y = texMat._12*vPos.x + texMat._22*vPos.y + texMat._32*vPos.z + texMat._42`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **binary_expression** `texMat._12*vPos.x`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **binary_expression** `texMat._12*vPos.x + texMat._22*vPos.y`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **binary_expression** `texMat._12*vPos.x + texMat._22*vPos.y + texMat._32*vPos.z`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **binary_expression** `texMat._12*vPos.x + texMat._22*vPos.y + texMat._32*vPos.z + texMat._42`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **binary_expression** `texMat._22*vPos.y`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L532) **binary_expression** `texMat._32*vPos.z`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **assignment_expression** `pD.z = texMat._14*vPos.x + texMat._24*vPos.y + texMat._34*vPos.z + texMat._44`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **binary_expression** `texMat._14*vPos.x`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **binary_expression** `texMat._14*vPos.x + texMat._24*vPos.y`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **binary_expression** `texMat._14*vPos.x + texMat._24*vPos.y + texMat._34*vPos.z`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **binary_expression** `texMat._14*vPos.x + texMat._24*vPos.y + texMat._34*vPos.z + texMat._44`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **binary_expression** `texMat._24*vPos.y`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L533) **binary_expression** `texMat._34*vPos.z`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L535) **assignment_expression** `vTex = D3DXVECTOR2 ( (pD.x)/pD.z, (pD.y)/pD.z )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L535) **binary_expression** `(pD.x)/pD.z`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L535) **binary_expression** `(pD.y)/pD.z`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L535) **call_expression** `D3DXVECTOR2 ( (pD.x)/pD.z, (pD.y)/pD.z )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L537) **return_statement** `return vTex;`


### DxSetTextureMatrix — [L540–576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L540-L576)

`void DxSetTextureMatrix ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage, const D3DXMATRIX& matVP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L545) **call_expression** `pd3dDevice->GetTransform ( D3DTS_VIEW, &matView )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L546) **call_expression** `D3DXMatrixInverse ( &InvV, NULL, &matView )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L559) **call_expression** `SecureZeroMemory( &matTexScale, sizeof( D3DMATRIX ) )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L559) **sizeof_expression** `sizeof( D3DMATRIX )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L560) **assignment_expression** `matTexScale._11 = 0.5f`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L561) **assignment_expression** `matTexScale._22 = -0.5f`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L562) **assignment_expression** `matTexScale._33 = 0.0f`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L563) **assignment_expression** `matTexScale._41 = 0.5f`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L564) **assignment_expression** `matTexScale._42 = 0.5f`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L565) **assignment_expression** `matTexScale._43 = 1.0f`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L566) **assignment_expression** `matTexScale._44 = 1.0f`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L569) **call_expression** `D3DXMatrixMultiply( &mat2, &matVP, &matTexScale )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L570) **call_expression** `D3DXMatrixMultiply ( &matTex, &InvV, &mat2)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L572) **binary_expression** `dwStage == 0`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L572) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE0, &matTex )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L572) **if_statement** `if ( dwStage == 0 )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L573) **binary_expression** `dwStage == 1`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L573) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE1, &matTex )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L573) **if_statement** `if ( dwStage == 1 )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L574) **binary_expression** `dwStage == 2`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L574) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE2, &matTex )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L574) **if_statement** `if ( dwStage == 2 )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L575) **binary_expression** `dwStage == 3`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L575) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE3, &matTex )`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L575) **if_statement** `if ( dwStage == 3 )`


### DxSetTextureMatrix — [L578–612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L578-L612)

`void DxSetTextureMatrix( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage, const D3DXVECTOR3& vDir )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L583) **call_expression** `pd3dDevice->GetTransform ( D3DTS_VIEW, &matView )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L584) **assignment_expression** `matView._41 = 0.f`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L585) **assignment_expression** `matView._42 = 0.f`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L586) **assignment_expression** `matView._43 = 0.f`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L587) **call_expression** `D3DXMatrixInverse ( &InvV, NULL, &matView )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L595) **call_expression** `memset( &matLightDir, 0, sizeof(D3DXMATRIX) )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L595) **sizeof_expression** `sizeof(D3DXMATRIX)`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L596) **assignment_expression** `matLightDir._11 = -0.5f*vDir.x`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L596) **binary_expression** `-0.5f*vDir.x`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L597) **assignment_expression** `matLightDir._21 = -0.5f*vDir.y`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L597) **binary_expression** `-0.5f*vDir.y`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L598) **assignment_expression** `matLightDir._31 = -0.5f*vDir.z`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L598) **binary_expression** `-0.5f*vDir.z`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L602) **assignment_expression** `matLightDir._41 = 0.5f`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L604) **assignment_expression** `matLightDir._44 = 1.00f`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L606) **call_expression** `D3DXMatrixMultiply( &matTex, &InvV, &matLightDir )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L608) **binary_expression** `dwStage == 0`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L608) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE0, &matTex )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L608) **if_statement** `if ( dwStage == 0 )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L609) **binary_expression** `dwStage == 1`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L609) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE1, &matTex )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L609) **if_statement** `if ( dwStage == 1 )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L610) **binary_expression** `dwStage == 2`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L610) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE2, &matTex )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L610) **if_statement** `if ( dwStage == 2 )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L611) **binary_expression** `dwStage == 3`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L611) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE3, &matTex )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L611) **if_statement** `if ( dwStage == 3 )`


### DxResetTextureMatrix — [L614–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L614-L624)

`void DxResetTextureMatrix ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwStage )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L618) **call_expression** `D3DXMatrixIdentity ( &matIdentity )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L620) **binary_expression** `dwStage == 0`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L620) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE0, &matIdentity )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L620) **if_statement** `if ( dwStage == 0 )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L621) **binary_expression** `dwStage == 1`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L621) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE1, &matIdentity )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L621) **if_statement** `if ( dwStage == 1 )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L622) **binary_expression** `dwStage == 2`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L622) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE2, &matIdentity )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L622) **if_statement** `if ( dwStage == 2 )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L623) **binary_expression** `dwStage == 3`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L623) **call_expression** `pd3dDevice->SetTransform( D3DTS_TEXTURE3, &matIdentity )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L623) **if_statement** `if ( dwStage == 3 )`


### D3DXImageBlur — [L637–723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L637-L723)

`void D3DXImageBlur( const LPDIRECT3DDEVICEQ pd3dDevice, const LPDIRECT3DTEXTUREQ pSrcTex, const float fTexWidth, const float fTexHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L639) **binary_expression** `1.f/fTexWidth`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L639) **init_declarator** `fMicroWidth = 1.f/fTexWidth`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L640) **binary_expression** `1.f/fTexHeight`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L640) **init_declarator** `fMicroHeight = 1.f/fTexHeight`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L642) **assignment_expression** `g_sShadowVert[0].vPos = D3DXVECTOR4 ( 0.f, 0.f, 1.f, 1.f )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L642) **call_expression** `D3DXVECTOR4 ( 0.f, 0.f, 1.f, 1.f )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L643) **assignment_expression** `g_sShadowVert[1].vPos = D3DXVECTOR4 ( fTexWidth, 0.f, 1.f, 1.f )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L643) **call_expression** `D3DXVECTOR4 ( fTexWidth, 0.f, 1.f, 1.f )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L644) **assignment_expression** `g_sShadowVert[2].vPos = D3DXVECTOR4 ( 0.f, fTexHeight, 1.f, 1.f )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L644) **call_expression** `D3DXVECTOR4 ( 0.f, fTexHeight, 1.f, 1.f )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L645) **assignment_expression** `g_sShadowVert[3].vPos = D3DXVECTOR4 ( fTexWidth, fTexHeight, 1.f, 1.f )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L645) **call_expression** `D3DXVECTOR4 ( fTexWidth, fTexHeight, 1.f, 1.f )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L647) **assignment_expression** `g_sShadowVert[0].vTex1 = D3DXVECTOR2 ( 0.f-fMicroWidth, 0.f )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L647) **binary_expression** `0.f-fMicroWidth`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L647) **call_expression** `D3DXVECTOR2 ( 0.f-fMicroWidth, 0.f )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L648) **assignment_expression** `g_sShadowVert[1].vTex1 = D3DXVECTOR2 ( 1.f-fMicroWidth, 0.f )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L648) **binary_expression** `1.f-fMicroWidth`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L648) **call_expression** `D3DXVECTOR2 ( 1.f-fMicroWidth, 0.f )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L649) **assignment_expression** `g_sShadowVert[2].vTex1 = D3DXVECTOR2 ( 0.f-fMicroWidth, 1.f )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L649) **binary_expression** `0.f-fMicroWidth`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L649) **call_expression** `D3DXVECTOR2 ( 0.f-fMicroWidth, 1.f )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L650) **assignment_expression** `g_sShadowVert[3].vTex1 = D3DXVECTOR2 ( 1.f-fMicroWidth, 1.f )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L650) **binary_expression** `1.f-fMicroWidth`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L650) **call_expression** `D3DXVECTOR2 ( 1.f-fMicroWidth, 1.f )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L652) **assignment_expression** `g_sShadowVert[0].vTex2 = D3DXVECTOR2 ( 0.f+fMicroWidth, 0.f )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L652) **binary_expression** `0.f+fMicroWidth`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L652) **call_expression** `D3DXVECTOR2 ( 0.f+fMicroWidth, 0.f )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L653) **assignment_expression** `g_sShadowVert[1].vTex2 = D3DXVECTOR2 ( 1.f+fMicroWidth, 0.f )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L653) **binary_expression** `1.f+fMicroWidth`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L653) **call_expression** `D3DXVECTOR2 ( 1.f+fMicroWidth, 0.f )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L654) **assignment_expression** `g_sShadowVert[2].vTex2 = D3DXVECTOR2 ( 0.f+fMicroWidth, 1.f )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L654) **binary_expression** `0.f+fMicroWidth`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L654) **call_expression** `D3DXVECTOR2 ( 0.f+fMicroWidth, 1.f )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L655) **assignment_expression** `g_sShadowVert[3].vTex2 = D3DXVECTOR2 ( 1.f+fMicroWidth, 1.f )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L655) **binary_expression** `1.f+fMicroWidth`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L655) **call_expression** `D3DXVECTOR2 ( 1.f+fMicroWidth, 1.f )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L657) **call_expression** `pd3dDevice->SetTexture ( 0, pSrcTex )`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L658) **call_expression** `pd3dDevice->SetTexture ( 1, pSrcTex )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L664) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_ZENABLE, &dwZEnable )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L665) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_ZWRITEENABLE, &dwZWriteEnable )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L666) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_FOGENABLE, &dwFogEnable )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L667) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_LIGHTING, &dwLighting )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L668) **call_expression** `pd3dDevice->GetRenderState ( D3DRS_ALPHABLENDENABLE, &dwAlphaBlendEnable )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L670) **call_expression** `pd3dDevice->GetTextureStageState ( 0, D3DTSS_COLOROP, &dwColorOP )`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L671) **call_expression** `pd3dDevice->GetTextureStageState ( 1, D3DTSS_COLOROP, &dwColorOP_1 )`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L673) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZENABLE, FALSE )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L674) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_ZWRITEENABLE, FALSE )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L675) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_FOGENABLE, FALSE )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L676) **call_expression** `pd3dDevice->SetRenderState ( D3DRS_LIGHTING, FALSE )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L678) **call_expression** `pd3dDevice->SetTextureStageState ( 0, D3DTSS_COLOROP, D3DTOP_SELECTARG1 )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L679) **call_expression** `pd3dDevice->SetTextureStageState ( 1, D3DTSS_COLOROP, D3DTOP_ADD )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L684) **call_expression** `memset(&cMaterial, 0, sizeof(D3DMATERIALQ))`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L684) **sizeof_expression** `sizeof(D3DMATERIALQ)`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L685) **assignment_expression** `cMaterial.Diffuse.r = 1.0f`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L686) **assignment_expression** `cMaterial.Diffuse.g = 1.0f`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L687) **assignment_expression** `cMaterial.Diffuse.b = 1.0f`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L688) **assignment_expression** `cMaterial.Ambient = cMaterial.Specular = cMaterial.Diffuse`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L688) **assignment_expression** `cMaterial.Specular = cMaterial.Diffuse`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L690) **call_expression** `pd3dDevice->SetMaterial ( &cMaterial )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L692) **call_expression** `pd3dDevice->SetFVF ( SHADOWTEX2::FVF )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L693) **call_expression** `pd3dDevice->DrawPrimitiveUP ( D3DPT_TRIANGLESTRIP, 2, g_sShadowVert, sizeof(SHADOWTEX2) )`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L693) **sizeof_expression** `sizeof(SHADOWTEX2)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L696) **assignment_expression** `g_sShadowVert[0].vTex1 = D3DXVECTOR2 ( 0.f, 0.f-fMicroHeight )`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L696) **binary_expression** `0.f-fMicroHeight`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxMethods.cpp#L696) **call_expression** `D3DXVECTOR2 ( 0.f, 0.f-fMicroHeight )`
