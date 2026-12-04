# RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp

Source: [RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp)

- Encoding: `cp949`; lines: 476
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L2) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L4) `DxSMeshDATA.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSMeshDATA.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h)

## Types, fields, declarations, enumerators and macros
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L8-L9) **preproc_def** `#define new DEBUG_NEW`
- [L108–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L108-L112) **struct_specifier** `VERTEX_WEIGHT`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L110) **field_declaration** `int nBoneIdx;`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L111) **field_declaration** `float fWeight;`
- [L114–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L114-L121) **struct_specifier** `VERTEX_POSBONEWEIGHT`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L116) **field_declaration** `D3DXVECTOR3 vPos;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L117) **field_declaration** `D3DXVECTOR3 vNor;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L118) **field_declaration** `DWORD dwCount;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L119) **field_declaration** `VERTEX_WEIGHT sBoneWeight;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L120) **field_declaration** `D3DXVECTOR2 vTex;`
- [L123–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L123-L129) **struct_specifier** `_VERTEX`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L125) **field_declaration** `D3DXVECTOR3 vPos;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L126) **field_declaration** `DWORD dwIndex;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L127) **field_declaration** `D3DXVECTOR3 vNor;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L128) **field_declaration** `D3DXVECTOR2 vTex;`
- [L153–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L153-L157) **struct_specifier** `VERTEX_WEIGHT`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L155) **field_declaration** `int nBoneIdx;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L156) **field_declaration** `float fWeight;`
- [L159–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L159-L166) **struct_specifier** `VERTEX_POSBONEWEIGHT`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L161) **field_declaration** `D3DXVECTOR3 vPos;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L162) **field_declaration** `D3DXVECTOR3 vNor;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L163) **field_declaration** `DWORD dwCount;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L164) **field_declaration** `VERTEX_WEIGHT sBoneWeight[2];`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L165) **field_declaration** `D3DXVECTOR2 vTex;`
- [L168–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L168-L175) **struct_specifier** `_VERTEX`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L170) **field_declaration** `D3DXVECTOR3 vPos;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L171) **field_declaration** `float fWeight1;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L172) **field_declaration** `DWORD dwIndex;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L173) **field_declaration** `D3DXVECTOR3 vNor;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L174) **field_declaration** `D3DXVECTOR2 vTex;`
- [L207–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L207-L211) **struct_specifier** `VERTEX_WEIGHT`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L209) **field_declaration** `int nBoneIdx;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L210) **field_declaration** `float fWeight;`
- [L213–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L213-L220) **struct_specifier** `VERTEX_POSBONEWEIGHT`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L215) **field_declaration** `D3DXVECTOR3 vPos;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L216) **field_declaration** `D3DXVECTOR3 vNor;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L217) **field_declaration** `DWORD dwCount;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L218) **field_declaration** `VERTEX_WEIGHT sBoneWeight[3];`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L219) **field_declaration** `D3DXVECTOR2 vTex;`
- [L222–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L222-L230) **struct_specifier** `_VERTEX`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L224) **field_declaration** `D3DXVECTOR3 vPos;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L225) **field_declaration** `float fWeight1;`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L226) **field_declaration** `float fWeight2;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L227) **field_declaration** `DWORD dwIndex;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L228) **field_declaration** `D3DXVECTOR3 vNor;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L229) **field_declaration** `D3DXVECTOR2 vTex;`
- [L267–271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L267-L271) **struct_specifier** `VERTEX_WEIGHT`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L269) **field_declaration** `int nBoneIdx;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L270) **field_declaration** `float fWeight;`
- [L273–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L273-L280) **struct_specifier** `VERTEX_POSBONEWEIGHT`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L275) **field_declaration** `D3DXVECTOR3 vPos;`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L276) **field_declaration** `D3DXVECTOR3 vNor;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L277) **field_declaration** `DWORD dwCount;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L278) **field_declaration** `VERTEX_WEIGHT sBoneWeight[4];`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L279) **field_declaration** `D3DXVECTOR2 vTex;`
- [L282–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L282-L291) **struct_specifier** `_VERTEX`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L284) **field_declaration** `D3DXVECTOR3 vPos;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L285) **field_declaration** `float fWeight1;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L286) **field_declaration** `float fWeight2;`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L287) **field_declaration** `float fWeight3;`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L288) **field_declaration** `DWORD dwIndex;`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L289) **field_declaration** `D3DXVECTOR3 vNor;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L290) **field_declaration** `D3DXVECTOR2 vTex;`
- [L333–337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L333-L337) **struct_specifier** `VERTEX_WEIGHT`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L335) **field_declaration** `int nBoneIdx;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L336) **field_declaration** `float fWeight;`
- [L339–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L339-L346) **struct_specifier** `VERTEX_POSBONEWEIGHT`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L341) **field_declaration** `D3DXVECTOR3 vPos;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L342) **field_declaration** `D3DXVECTOR3 vNor;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L343) **field_declaration** `DWORD dwCount;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L344) **field_declaration** `VERTEX_WEIGHT sBoneWeight[4];`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L345) **field_declaration** `D3DXVECTOR2 vTex;`
- [L348–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L348-L358) **struct_specifier** `_VERTEX`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L350) **field_declaration** `D3DXVECTOR3 vPos;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L351) **field_declaration** `float fWeight1;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L352) **field_declaration** `float fWeight2;`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L353) **field_declaration** `float fWeight3;`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L354) **field_declaration** `float fWeight4;`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L355) **field_declaration** `DWORD dwIndex;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L356) **field_declaration** `D3DXVECTOR3 vNor;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L357) **field_declaration** `D3DXVECTOR2 vTex;`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L7) `#ifdef _DEBUG`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L8) `#define new DEBUG_NEW`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L9) `#endif`

## Function list
- [L11–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L11-L21) `DxSMeshDATA::DxSMeshDATA() : m_dwVertices(0L), m_dwFaces(0L), m_dwFVF(0L), m_dwSizeFVF(0L), m_dwAttrib(0L), m_pVertices(NULL), m_pIB(NULL), m_pAttribTable(NULL)` → [`DxSMeshDATA`](../../../symbols/56.md#sym-567de26dfc2f9b23c7f7675bb7ab55fe139efe5a)
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L23-L26) `DxSMeshDATA::~DxSMeshDATA()` → [`~DxSMeshDATA`](../../../symbols/e1.md#sym-e1f141cb286d54d45cab456f8723172bcb52a9b1)
- [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L28-L33) `void DxSMeshDATA::CleanUp()` → [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L35–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L35-L85) `void DxSMeshDATA::Convert( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh )` → [`Convert`](../../../symbols/3f.md#sym-3f15ce79532d7a88716daffe2b5fa5245abe9c20)
- [L87–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L87-L104) `DWORD DxSMeshDATA::GetBoneNUM( float fWeight1, float fWeight2, float fWeight3, float fWeight4 )` → [`GetBoneNUM`](../../../symbols/e0.md#sym-e0880dd42cf4bcc760b7ff6d6af753403a052fbf)
- [L106–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L106-L149) `void DxSMeshDATA::ConvertSkinnedMesh_0( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )` → [`ConvertSkinnedMesh_0`](../../../symbols/84.md#sym-8485d944d586e8070b1b17a85bc1a729fa800a99)
- [L151–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L151-L203) `void DxSMeshDATA::ConvertSkinnedMesh_1( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )` → [`ConvertSkinnedMesh_1`](../../../symbols/bf.md#sym-bf6ee83462f3924390eea878ba587ae9a7349e20)
- [L205–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L205-L263) `void DxSMeshDATA::ConvertSkinnedMesh_2( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )` → [`ConvertSkinnedMesh_2`](../../../symbols/f5.md#sym-f5c496615ed6982541a6eaaad1a0813b74a878e0)
- [L265–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L265-L329) `void DxSMeshDATA::ConvertSkinnedMesh_3( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )` → [`ConvertSkinnedMesh_3`](../../../symbols/a3.md#sym-a39af23e893850ff1f3fcf3a6398d45f5c7ddac6)
- [L331–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L331-L395) `void DxSMeshDATA::ConvertSkinnedMesh_4( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )` → [`ConvertSkinnedMesh_4`](../../../symbols/24.md#sym-249ceb06fab1aca2d39ed719e8d37d7a38175b31)
- [L397–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L397-L438) `void DxSMeshDATA::Save( CSerialFile& SFile )` → [`Save`](../../../symbols/ef.md#sym-efc007a393f66cdb14d57d385822a3d9e36ef873)
- [L440–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L440-L474) `void DxSMeshDATA::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )` → [`Load`](../../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa)

### DxSMeshDATA::DxSMeshDATA — [L11–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L11-L21)

`DxSMeshDATA::DxSMeshDATA() : m_dwVertices(0L), m_dwFaces(0L), m_dwFVF(0L), m_dwSizeFVF(0L), m_dwAttrib(0L), m_pVertices(NULL), m_pIB(NULL), m_pAttribTable(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### DxSMeshDATA::~DxSMeshDATA — [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L23-L26)

`DxSMeshDATA::~DxSMeshDATA()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L25) **call_expression** `CleanUp()`

### DxSMeshDATA::CleanUp — [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L28-L33)

`void DxSMeshDATA::CleanUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L30) **call_expression** `SAFE_RELEASE( m_pIB )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L31) **call_expression** `SAFE_DELETE_ARRAY( m_pVertices )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L32) **call_expression** `SAFE_DELETE_ARRAY( m_pAttribTable )`

### DxSMeshDATA::Convert — [L35–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L35-L85)

`void DxSMeshDATA::Convert( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L37) **call_expression** `CleanUp()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L39) **assignment_expression** `m_dwFaces = pMesh->GetNumFaces()`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L39) **call_expression** `pMesh->GetNumFaces()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L40) **assignment_expression** `m_dwVertices = pMesh->GetNumVertices()`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L40) **call_expression** `pMesh->GetNumVertices()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L41) **assignment_expression** `m_dwFVF = pMesh->GetFVF()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L41) **call_expression** `pMesh->GetFVF()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L42) **assignment_expression** `m_dwSizeFVF = D3DXGetFVFVertexSize( m_dwFVF )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L42) **call_expression** `D3DXGetFVFVertexSize( m_dwFVF )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L44) **call_expression** `pMesh->GetAttributeTable( NULL, &m_dwAttrib )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L45) **assignment_expression** `m_pAttribTable = new D3DXATTRIBUTERANGE[ m_dwAttrib ]`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L45) **new_expression** `new D3DXATTRIBUTERANGE[ m_dwAttrib ]`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L46) **call_expression** `pMesh->GetAttributeTable( m_pAttribTable, &m_dwAttrib )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L55) **call_expression** `pMesh->LockVertexBuffer( 0L, (VOID**)&pSrc )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L55) **cast_expression** `(VOID**)&pSrc`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L57) **switch_statement** `switch( m_dwFVF )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L59) **case_statement** `case 0x1116`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L60) **call_expression** `ConvertSkinnedMesh_0( m_pVertices, pSrc, m_dwVertices )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L61) **break_statement** `break;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L62) **case_statement** `case 0x1118`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L63) **call_expression** `ConvertSkinnedMesh_1( m_pVertices, pSrc, m_dwVertices )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L64) **break_statement** `break;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L65) **case_statement** `case 0x111a`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L66) **call_expression** `ConvertSkinnedMesh_2( m_pVertices, pSrc, m_dwVertices )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L67) **break_statement** `break;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L68) **case_statement** `case 0x111c`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L69) **call_expression** `ConvertSkinnedMesh_3( m_pVertices, pSrc, m_dwVertices )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L70) **break_statement** `break;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L71) **case_statement** `case 0x111e`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L72) **call_expression** `ConvertSkinnedMesh_4( m_pVertices, pSrc, m_dwVertices )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L73) **break_statement** `break;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L76) **call_expression** `pMesh->UnlockVertexBuffer()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L78) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L78) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L78) **call_expression** `pd3dDevice->CreateIndexBuffer( sizeof(WORD)*m_dwFaces*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L78) **sizeof_expression** `sizeof(WORD)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L80) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pIndicesDEST, 0L )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L80) **cast_expression** `(VOID**)&pIndicesDEST`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L81) **call_expression** `pMesh->LockIndexBuffer( 0L, (VOID**)&pIndicesSRC )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L81) **cast_expression** `(VOID**)&pIndicesSRC`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L82) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L82) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L82) **call_expression** `memcpy( pIndicesDEST, pIndicesSRC, sizeof(WORD)*m_dwFaces*3 )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L82) **sizeof_expression** `sizeof(WORD)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L83) **call_expression** `pMesh->UnlockIndexBuffer()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L84) **call_expression** `m_pIB->Unlock()`

### DxSMeshDATA::GetBoneNUM — [L87–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L87-L104)

`DWORD DxSMeshDATA::GetBoneNUM( float fWeight1, float fWeight2, float fWeight3, float fWeight4 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L89) **init_declarator** `fWeight(0.f)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L91) **assignment_expression** `fWeight += fWeight1`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L92) **binary_expression** `fWeight >= 0.9999f`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L92) **if_statement** `if( fWeight >= 0.9999f )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L92) **return_statement** `return 1;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L94) **assignment_expression** `fWeight += fWeight2`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L95) **binary_expression** `fWeight >= 0.9999f`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L95) **if_statement** `if( fWeight >= 0.9999f )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L95) **return_statement** `return 2;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L97) **assignment_expression** `fWeight += fWeight3`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L98) **binary_expression** `fWeight >= 0.9999f`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L98) **if_statement** `if( fWeight >= 0.9999f )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L98) **return_statement** `return 3;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L100) **assignment_expression** `fWeight += fWeight4`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L101) **binary_expression** `fWeight >= 0.9999f`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L101) **if_statement** `if( fWeight >= 0.9999f )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L101) **return_statement** `return 4;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L103) **return_statement** `return 4;`

### DxSMeshDATA::ConvertSkinnedMesh_0 — [L106–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L106-L149)

`void DxSMeshDATA::ConvertSkinnedMesh_0( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L131) **assignment_expression** `_pDest = new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L131) **binary_expression** `dwVertices*sizeof(VERTEX_POSBONEWEIGHT)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L131) **new_expression** `new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L131) **sizeof_expression** `sizeof(VERTEX_POSBONEWEIGHT)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L133) **cast_expression** `(_VERTEX*)_pSrc`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L133) **init_declarator** `* pSrc = (_VERTEX*)_pSrc`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L134) **cast_expression** `(VERTEX_POSBONEWEIGHT*)_pDest`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L134) **init_declarator** `* pDest = (VERTEX_POSBONEWEIGHT*)_pDest`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L136) **binary_expression** `i<dwVertices`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L136) **for_statement** `for( DWORD i=0; i<dwVertices; ++i )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L136) **init_declarator** `i=0`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L136) **update_expression** `++i`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L138) **assignment_expression** `pDest[i].vPos = pSrc[i].vPos`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L139) **assignment_expression** `pDest[i].vNor = pSrc[i].vNor`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L140) **assignment_expression** `pDest[i].vTex = pSrc[i].vTex`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L143) **assignment_expression** `pDest[i].dwCount = 1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L146) **assignment_expression** `pDest[i].sBoneWeight.fWeight = 1.f`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L147) **assignment_expression** `pDest[i].sBoneWeight.nBoneIdx = pSrc[i].dwIndex&0xff`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L147) **binary_expression** `pSrc[i].dwIndex&0xff`

### DxSMeshDATA::ConvertSkinnedMesh_1 — [L151–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L151-L203)

`void DxSMeshDATA::ConvertSkinnedMesh_1( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L177) **assignment_expression** `_pDest = new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L177) **binary_expression** `dwVertices*sizeof(VERTEX_POSBONEWEIGHT)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L177) **new_expression** `new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L177) **sizeof_expression** `sizeof(VERTEX_POSBONEWEIGHT)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L179) **cast_expression** `(_VERTEX*)_pSrc`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L179) **init_declarator** `* pSrc = (_VERTEX*)_pSrc`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L180) **cast_expression** `(VERTEX_POSBONEWEIGHT*)_pDest`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L180) **init_declarator** `* pDest = (VERTEX_POSBONEWEIGHT*)_pDest`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L182) **init_declarator** `fWeightLAST(0.f)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L183) **binary_expression** `i<dwVertices`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L183) **for_statement** `for( DWORD i=0; i<dwVertices; ++i )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L183) **init_declarator** `i=0`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L183) **update_expression** `++i`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L185) **assignment_expression** `pDest[i].vPos = pSrc[i].vPos`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L186) **assignment_expression** `pDest[i].vNor = pSrc[i].vNor`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L187) **assignment_expression** `pDest[i].vTex = pSrc[i].vTex`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L190) **assignment_expression** `fWeightLAST = 1.f - pSrc[i].fWeight1`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L190) **binary_expression** `1.f - pSrc[i].fWeight1`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L191) **assignment_expression** `pDest[i].dwCount = GetBoneNUM( pSrc[i].fWeight1, fWeightLAST, 0.f, 0.f )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L191) **call_expression** `GetBoneNUM( pSrc[i].fWeight1, fWeightLAST, 0.f, 0.f )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L194) **assignment_expression** `pDest[i].sBoneWeight[0].fWeight = pSrc[i].fWeight1`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L195) **assignment_expression** `pDest[i].sBoneWeight[0].nBoneIdx = pSrc[i].dwIndex&0xff`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L195) **binary_expression** `pSrc[i].dwIndex&0xff`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L197) **binary_expression** `pDest[i].dwCount >= 2`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L197) **if_statement** `if( pDest[i].dwCount >= 2 )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L199) **assignment_expression** `pDest[i].sBoneWeight[1].fWeight = fWeightLAST`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L200) **assignment_expression** `pDest[i].sBoneWeight[1].nBoneIdx = (pSrc[i].dwIndex>>8)&0xff`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L200) **binary_expression** `(pSrc[i].dwIndex>>8)&0xff`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L200) **binary_expression** `pSrc[i].dwIndex>>8`

### DxSMeshDATA::ConvertSkinnedMesh_2 — [L205–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L205-L263)

`void DxSMeshDATA::ConvertSkinnedMesh_2( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L232) **assignment_expression** `_pDest = new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L232) **binary_expression** `dwVertices*sizeof(VERTEX_POSBONEWEIGHT)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L232) **new_expression** `new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L232) **sizeof_expression** `sizeof(VERTEX_POSBONEWEIGHT)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L234) **cast_expression** `(_VERTEX*)_pSrc`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L234) **init_declarator** `* pSrc = (_VERTEX*)_pSrc`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L235) **cast_expression** `(VERTEX_POSBONEWEIGHT*)_pDest`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L235) **init_declarator** `* pDest = (VERTEX_POSBONEWEIGHT*)_pDest`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L237) **init_declarator** `fWeightLAST(0.f)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L238) **binary_expression** `i<dwVertices`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L238) **for_statement** `for( DWORD i=0; i<dwVertices; ++i )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L238) **init_declarator** `i=0`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L238) **update_expression** `++i`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L240) **assignment_expression** `pDest[i].vPos = pSrc[i].vPos`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L241) **assignment_expression** `pDest[i].vNor = pSrc[i].vNor`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L242) **assignment_expression** `pDest[i].vTex = pSrc[i].vTex`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L245) **assignment_expression** `fWeightLAST = 1.f - pSrc[i].fWeight1 - pSrc[i].fWeight2`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L245) **binary_expression** `1.f - pSrc[i].fWeight1`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L245) **binary_expression** `1.f - pSrc[i].fWeight1 - pSrc[i].fWeight2`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L246) **assignment_expression** `pDest[i].dwCount = GetBoneNUM( pSrc[i].fWeight1, pSrc[i].fWeight2, fWeightLAST, 0.f )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L246) **call_expression** `GetBoneNUM( pSrc[i].fWeight1, pSrc[i].fWeight2, fWeightLAST, 0.f )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L249) **assignment_expression** `pDest[i].sBoneWeight[0].fWeight = pSrc[i].fWeight1`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L250) **assignment_expression** `pDest[i].sBoneWeight[0].nBoneIdx = pSrc[i].dwIndex&0xff`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L250) **binary_expression** `pSrc[i].dwIndex&0xff`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L252) **binary_expression** `pDest[i].dwCount >= 2`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L252) **if_statement** `if( pDest[i].dwCount >= 2 )`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L254) **assignment_expression** `pDest[i].sBoneWeight[1].fWeight = pSrc[i].fWeight2`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L255) **assignment_expression** `pDest[i].sBoneWeight[1].nBoneIdx = (pSrc[i].dwIndex>>8)&0xff`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L255) **binary_expression** `(pSrc[i].dwIndex>>8)&0xff`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L255) **binary_expression** `pSrc[i].dwIndex>>8`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L257) **binary_expression** `pDest[i].dwCount >= 3`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L257) **if_statement** `if( pDest[i].dwCount >= 3 )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L259) **assignment_expression** `pDest[i].sBoneWeight[2].fWeight = fWeightLAST`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L260) **assignment_expression** `pDest[i].sBoneWeight[2].nBoneIdx = (pSrc[i].dwIndex>>16)&0xff`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L260) **binary_expression** `(pSrc[i].dwIndex>>16)&0xff`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L260) **binary_expression** `pSrc[i].dwIndex>>16`

### DxSMeshDATA::ConvertSkinnedMesh_3 — [L265–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L265-L329)

`void DxSMeshDATA::ConvertSkinnedMesh_3( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L293) **assignment_expression** `_pDest = new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L293) **binary_expression** `dwVertices*sizeof(VERTEX_POSBONEWEIGHT)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L293) **new_expression** `new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L293) **sizeof_expression** `sizeof(VERTEX_POSBONEWEIGHT)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L295) **cast_expression** `(_VERTEX*)_pSrc`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L295) **init_declarator** `* pSrc = (_VERTEX*)_pSrc`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L296) **cast_expression** `(VERTEX_POSBONEWEIGHT*)_pDest`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L296) **init_declarator** `* pDest = (VERTEX_POSBONEWEIGHT*)_pDest`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L298) **init_declarator** `fWeightLAST(0.f)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L299) **binary_expression** `i<dwVertices`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L299) **for_statement** `for( DWORD i=0; i<dwVertices; ++i )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L299) **init_declarator** `i=0`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L299) **update_expression** `++i`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L301) **assignment_expression** `pDest[i].vPos = pSrc[i].vPos`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L302) **assignment_expression** `pDest[i].vNor = pSrc[i].vNor`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L303) **assignment_expression** `pDest[i].vTex = pSrc[i].vTex`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L306) **assignment_expression** `fWeightLAST = 1.f - pSrc[i].fWeight1 - pSrc[i].fWeight2 - pSrc[i].fWeight3`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L306) **binary_expression** `1.f - pSrc[i].fWeight1`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L306) **binary_expression** `1.f - pSrc[i].fWeight1 - pSrc[i].fWeight2`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L306) **binary_expression** `1.f - pSrc[i].fWeight1 - pSrc[i].fWeight2 - pSrc[i].fWeight3`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L307) **assignment_expression** `pDest[i].dwCount = GetBoneNUM( pSrc[i].fWeight1, pSrc[i].fWeight2, pSrc[i].fWeight3, fWeightLAST )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L307) **call_expression** `GetBoneNUM( pSrc[i].fWeight1, pSrc[i].fWeight2, pSrc[i].fWeight3, fWeightLAST )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L310) **assignment_expression** `pDest[i].sBoneWeight[0].fWeight = pSrc[i].fWeight1`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L311) **assignment_expression** `pDest[i].sBoneWeight[0].nBoneIdx = pSrc[i].dwIndex&0xff`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L311) **binary_expression** `pSrc[i].dwIndex&0xff`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L313) **binary_expression** `pDest[i].dwCount >= 2`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L313) **if_statement** `if( pDest[i].dwCount >= 2 )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L315) **assignment_expression** `pDest[i].sBoneWeight[1].fWeight = pSrc[i].fWeight2`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L316) **assignment_expression** `pDest[i].sBoneWeight[1].nBoneIdx = (pSrc[i].dwIndex>>8)&0xff`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L316) **binary_expression** `(pSrc[i].dwIndex>>8)&0xff`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L316) **binary_expression** `pSrc[i].dwIndex>>8`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L318) **binary_expression** `pDest[i].dwCount >= 3`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L318) **if_statement** `if( pDest[i].dwCount >= 3 )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L320) **assignment_expression** `pDest[i].sBoneWeight[2].fWeight = pSrc[i].fWeight3`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L321) **assignment_expression** `pDest[i].sBoneWeight[2].nBoneIdx = (pSrc[i].dwIndex>>16)&0xff`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L321) **binary_expression** `(pSrc[i].dwIndex>>16)&0xff`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L321) **binary_expression** `pSrc[i].dwIndex>>16`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L323) **binary_expression** `pDest[i].dwCount >= 4`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L323) **if_statement** `if( pDest[i].dwCount >= 4 )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L325) **assignment_expression** `pDest[i].sBoneWeight[3].fWeight = fWeightLAST`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L326) **assignment_expression** `pDest[i].sBoneWeight[3].nBoneIdx = (pSrc[i].dwIndex>>24)&0xff`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L326) **binary_expression** `(pSrc[i].dwIndex>>24)&0xff`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L326) **binary_expression** `pSrc[i].dwIndex>>24`

### DxSMeshDATA::ConvertSkinnedMesh_4 — [L331–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L331-L395)

`void DxSMeshDATA::ConvertSkinnedMesh_4( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L360) **assignment_expression** `_pDest = new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L360) **binary_expression** `dwVertices*sizeof(VERTEX_POSBONEWEIGHT)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L360) **new_expression** `new BYTE[dwVertices*sizeof(VERTEX_POSBONEWEIGHT)]`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L360) **sizeof_expression** `sizeof(VERTEX_POSBONEWEIGHT)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L362) **cast_expression** `(_VERTEX*)_pSrc`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L362) **init_declarator** `* pSrc = (_VERTEX*)_pSrc`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L363) **cast_expression** `(VERTEX_POSBONEWEIGHT*)_pDest`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L363) **init_declarator** `* pDest = (VERTEX_POSBONEWEIGHT*)_pDest`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L365) **init_declarator** `fWeightLAST(0.f)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L366) **binary_expression** `i<dwVertices`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L366) **for_statement** `for( DWORD i=0; i<dwVertices; ++i )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L366) **init_declarator** `i=0`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L366) **update_expression** `++i`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L368) **assignment_expression** `pDest[i].vPos = pSrc[i].vPos`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L369) **assignment_expression** `pDest[i].vNor = pSrc[i].vNor`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L370) **assignment_expression** `pDest[i].vTex = pSrc[i].vTex`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L373) **assignment_expression** `pDest[i].dwCount = GetBoneNUM( pSrc[i].fWeight1, pSrc[i].fWeight2, pSrc[i].fWeight3, pSrc[i].fWeight4 )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L373) **call_expression** `GetBoneNUM( pSrc[i].fWeight1, pSrc[i].fWeight2, pSrc[i].fWeight3, pSrc[i].fWeight4 )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L376) **assignment_expression** `pDest[i].sBoneWeight[0].fWeight = pSrc[i].fWeight1`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L377) **assignment_expression** `pDest[i].sBoneWeight[0].nBoneIdx = pSrc[i].dwIndex&0xff`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L377) **binary_expression** `pSrc[i].dwIndex&0xff`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L379) **binary_expression** `pDest[i].dwCount >= 2`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L379) **if_statement** `if( pDest[i].dwCount >= 2 )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L381) **assignment_expression** `pDest[i].sBoneWeight[1].fWeight = pSrc[i].fWeight2`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L382) **assignment_expression** `pDest[i].sBoneWeight[1].nBoneIdx = (pSrc[i].dwIndex>>8)&0xff`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L382) **binary_expression** `(pSrc[i].dwIndex>>8)&0xff`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L382) **binary_expression** `pSrc[i].dwIndex>>8`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L384) **binary_expression** `pDest[i].dwCount >= 3`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L384) **if_statement** `if( pDest[i].dwCount >= 3 )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L386) **assignment_expression** `pDest[i].sBoneWeight[2].fWeight = pSrc[i].fWeight3`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L387) **assignment_expression** `pDest[i].sBoneWeight[2].nBoneIdx = (pSrc[i].dwIndex>>16)&0xff`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L387) **binary_expression** `(pSrc[i].dwIndex>>16)&0xff`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L387) **binary_expression** `pSrc[i].dwIndex>>16`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L389) **binary_expression** `pDest[i].dwCount >= 4`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L389) **if_statement** `if( pDest[i].dwCount >= 4 )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L391) **assignment_expression** `pDest[i].sBoneWeight[3].fWeight = pSrc[i].fWeight4`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L392) **assignment_expression** `pDest[i].sBoneWeight[3].nBoneIdx = (pSrc[i].dwIndex>>24)&0xff`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L392) **binary_expression** `(pSrc[i].dwIndex>>24)&0xff`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L392) **binary_expression** `pSrc[i].dwIndex>>24`

### DxSMeshDATA::Save — [L397–438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L397-L438)

`void DxSMeshDATA::Save( CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L399) **binary_expression** `SFile << m_dwVertices`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L400) **binary_expression** `SFile << m_dwFaces`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L401) **binary_expression** `SFile << m_dwFVF`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L402) **binary_expression** `SFile << m_dwSizeFVF`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L403) **binary_expression** `SFile << m_dwAttrib`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L405) **binary_expression** `m_dwVertices && m_dwSizeFVF`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L405) **binary_expression** `m_dwVertices && m_dwSizeFVF && m_pVertices`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L405) **if_statement** `if( m_dwVertices && m_dwSizeFVF && m_pVertices )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L407) **binary_expression** `SFile << (BOOL)TRUE`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L407) **cast_expression** `(BOOL)TRUE`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L408) **binary_expression** `sizeof(m_dwSizeFVF)*m_dwVertices`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L408) **call_expression** `SFile.WriteBuffer( m_pVertices, sizeof(m_dwSizeFVF)*m_dwVertices )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L408) **sizeof_expression** `sizeof(m_dwSizeFVF)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L412) **binary_expression** `SFile << (BOOL)FALSE`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L412) **cast_expression** `(BOOL)FALSE`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L415) **binary_expression** `m_dwFaces && m_pIB`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L415) **if_statement** `if( m_dwFaces && m_pIB )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L417) **binary_expression** `SFile << (BOOL)TRUE`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L417) **cast_expression** `(BOOL)TRUE`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L420) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pIndicesDEST, 0L )`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L420) **cast_expression** `(VOID**)&pIndicesDEST`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L421) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L421) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L421) **call_expression** `SFile.WriteBuffer( pIndicesDEST, sizeof(WORD)*m_dwFaces*3 )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L421) **sizeof_expression** `sizeof(WORD)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L422) **call_expression** `m_pIB->Unlock()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L426) **binary_expression** `SFile << (BOOL)FALSE`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L426) **cast_expression** `(BOOL)FALSE`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L429) **binary_expression** `m_dwAttrib && m_pAttribTable`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L429) **if_statement** `if( m_dwAttrib && m_pAttribTable )`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L431) **binary_expression** `SFile << (BOOL)TRUE`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L431) **cast_expression** `(BOOL)TRUE`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L432) **binary_expression** `sizeof(D3DXATTRIBUTERANGE)*m_dwAttrib`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L432) **call_expression** `SFile.WriteBuffer( m_pAttribTable, sizeof(D3DXATTRIBUTERANGE)*m_dwAttrib )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L432) **sizeof_expression** `sizeof(D3DXATTRIBUTERANGE)`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L436) **binary_expression** `SFile << (BOOL)FALSE`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L436) **cast_expression** `(BOOL)FALSE`

### DxSMeshDATA::Load — [L440–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L440-L474)

`void DxSMeshDATA::Load( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L442) **call_expression** `CleanUp()`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L444) **binary_expression** `SFile >> m_dwVertices`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L445) **binary_expression** `SFile >> m_dwFaces`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L446) **binary_expression** `SFile >> m_dwFVF`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L447) **binary_expression** `SFile >> m_dwSizeFVF`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L448) **binary_expression** `SFile >> m_dwAttrib`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L450) **init_declarator** `bExist(FALSE)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L451) **binary_expression** `SFile >> bExist`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L452) **if_statement** `if( bExist )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L454) **assignment_expression** `m_pVertices = new BYTE[sizeof(m_dwSizeFVF)*m_dwVertices]`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L454) **binary_expression** `sizeof(m_dwSizeFVF)*m_dwVertices`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L454) **new_expression** `new BYTE[sizeof(m_dwSizeFVF)*m_dwVertices]`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L454) **sizeof_expression** `sizeof(m_dwSizeFVF)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L455) **binary_expression** `sizeof(m_dwSizeFVF)*m_dwVertices`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L455) **call_expression** `SFile.ReadBuffer( m_pVertices, sizeof(m_dwSizeFVF)*m_dwVertices )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L455) **sizeof_expression** `sizeof(m_dwSizeFVF)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L458) **binary_expression** `SFile >> bExist`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L459) **if_statement** `if( bExist )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L461) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L461) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L461) **call_expression** `pd3dDevice->CreateIndexBuffer( sizeof(WORD)*m_dwFaces*3, 0L, D3DFMT_INDEX16, D3DPOOL_MANAGED, &m_pIB, NULL )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L461) **sizeof_expression** `sizeof(WORD)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L463) **call_expression** `m_pIB->Lock( 0, 0, (VOID**)&pIndicesDEST, 0L )`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L463) **cast_expression** `(VOID**)&pIndicesDEST`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L464) **binary_expression** `sizeof(WORD)*m_dwFaces`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L464) **binary_expression** `sizeof(WORD)*m_dwFaces*3`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L464) **call_expression** `SFile.ReadBuffer( pIndicesDEST, sizeof(WORD)*m_dwFaces*3 )`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L464) **sizeof_expression** `sizeof(WORD)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L465) **call_expression** `m_pIB->Unlock()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L468) **binary_expression** `SFile >> bExist`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L469) **if_statement** `if( bExist )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L471) **assignment_expression** `m_pAttribTable = new D3DXATTRIBUTERANGE[m_dwAttrib]`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L471) **new_expression** `new D3DXATTRIBUTERANGE[m_dwAttrib]`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L472) **binary_expression** `sizeof(D3DXATTRIBUTERANGE)*m_dwAttrib`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L472) **call_expression** `SFile.ReadBuffer( m_pAttribTable, sizeof(D3DXATTRIBUTERANGE)*m_dwAttrib )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L472) **sizeof_expression** `sizeof(D3DXATTRIBUTERANGE)`

## Call-name cross-reference candidates
- [`CleanUp`](../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L25), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L37), [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L442)
- [`ConvertSkinnedMesh_0`](../../../symbols/84.md#sym-8485d944d586e8070b1b17a85bc1a729fa800a99): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L60)
- [`ConvertSkinnedMesh_1`](../../../symbols/bf.md#sym-bf6ee83462f3924390eea878ba587ae9a7349e20): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L63)
- [`ConvertSkinnedMesh_2`](../../../symbols/f5.md#sym-f5c496615ed6982541a6eaaad1a0813b74a878e0): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L66)
- [`ConvertSkinnedMesh_3`](../../../symbols/a3.md#sym-a39af23e893850ff1f3fcf3a6398d45f5c7ddac6): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L69)
- [`ConvertSkinnedMesh_4`](../../../symbols/24.md#sym-249ceb06fab1aca2d39ed719e8d37d7a38175b31): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L72)
- [`CreateIndexBuffer`](../../../symbols/f1.md#sym-f10ec244bf9fc514d0f06ee6e0de2c0a7a61e4e3): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L78), [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L461)
- [`D3DXGetFVFVertexSize`](../../../symbols/7a.md#sym-7a8a42a979403037b46cb6a34febe7cd06d8dc1e): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L42)
- [`GetAttributeTable`](../../../symbols/bb.md#sym-bbd9b206d65fdade28150c21193ddebcf88577b4): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L44), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L46)
- [`GetBoneNUM`](../../../symbols/e0.md#sym-e0880dd42cf4bcc760b7ff6d6af753403a052fbf): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L191), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L246), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L307), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L373)
- [`GetFVF`](../../../symbols/2c.md#sym-2ce6a0368d3ed6656288999be385a89ccb32fc33): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L41)
- [`GetNumFaces`](../../../symbols/00.md#sym-002570e99bb5688658669e4a5b9a5c9628f22828): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L39)
- [`GetNumVertices`](../../../symbols/54.md#sym-541fedfafc3de9e509c06ddaf52f3b59a1783072): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L40)
- [`Lock`](../../../symbols/89.md#sym-891ebccd5baa32daed16fb5a0825ca7a4464931f): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L80), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L420), [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L463)
- [`LockIndexBuffer`](../../../symbols/34.md#sym-342bb2e7c760b31ccbed5bdc13906354fd1990d2): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L81)
- [`LockVertexBuffer`](../../../symbols/6e.md#sym-6e0a0f50ae72e90f6bc2ac7676efd8a5a45be14e): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L55)
- [`ReadBuffer`](../../../symbols/f1.md#sym-f1e077638634abc3662a6f0c89d3f406f31baa23): [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L455), [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L464), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L472)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L31), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L32)
- [`SAFE_RELEASE`](../../../symbols/ff.md#sym-ff783a204496f5618ae07e8275080ee07c779df2): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L30)
- [`Unlock`](../../../symbols/15.md#sym-1526a17ee7570e6235eb76a6fef8ce4b6d9a3486): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L84), [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L422), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L465)
- [`UnlockIndexBuffer`](../../../symbols/62.md#sym-6250963e98d55da397c346b35e339196b1679ead): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L83)
- [`UnlockVertexBuffer`](../../../symbols/d5.md#sym-d5d7df9ddb43af3aa70ffe615d10b27a9d276418): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L76)
- [`WriteBuffer`](../../../symbols/09.md#sym-09c7377b67eee34defdc1dd0804c879b090650d2): [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L408), [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L421), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L432)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L82)

## Lexical fallback (review macro or parser coverage)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L35) `void DxSMeshDATA::Convert( IDirect3DDevice9 *pd3dDevice, LPD3DXMESH pMesh )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L54) `BYTE* pSrc;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L79) `BYTE *pIndicesSRC, *pIndicesDEST;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L106) `void DxSMeshDATA::ConvertSkinnedMesh_0( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L151) `void DxSMeshDATA::ConvertSkinnedMesh_1( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L205) `void DxSMeshDATA::ConvertSkinnedMesh_2( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L265) `void DxSMeshDATA::ConvertSkinnedMesh_3( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L331) `void DxSMeshDATA::ConvertSkinnedMesh_4( PBYTE& _pDest, BYTE* _pSrc, DWORD dwVertices )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L410) `else`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L419) `BYTE *pIndicesDEST;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L424) `else`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L434) `else`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.cpp#L462) `BYTE *pIndicesDEST;`
