# RanSource/Lib_Engine/DxEffect/DxMapBlend.h

Source: [RanSource/Lib_Engine/DxEffect/DxMapBlend.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h)

- Encoding: `cp949`; lines: 153
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L2) `algorithm` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L4) `map` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L5) `list` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L7-L8) **preproc_def** `#define USE_LENGTH 0x0001`
- [L9–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L9-L23) **enum_specifier** `DEFAULT_MAP_SETTING`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L11) **enumerator** `EM_TEXSIZE = 128`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L12) **enumerator** `EM_TEXSIZE_2 = EM_TEXSIZE-2`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L13) **enumerator** `EM_TEXSIZE_4 = EM_TEXSIZE-4`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L14) **enumerator** `EM_TEXSIZE_4_A = EM_TEXSIZE_4+EM_TEXSIZE_4`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L15) **enumerator** `EM_TEXSIZE_EDIT = EM_TEXSIZE+EM_TEXSIZE-2`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L16) **enumerator** `EM_GRID = 31`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L17) **enumerator** `EM_QURD = EM_GRID*EM_GRID`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L18) **enumerator** `EM_FACE = EM_QURD*2`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L19) **enumerator** `EM_VERTEX_PART = 32`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L20) **enumerator** `EM_VERTEX_ALL = EM_VERTEX_PART*EM_VERTEX_PART`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L21) **enumerator** `EM_VERTEX_EDIT = EM_VERTEX_PART+EM_VERTEX_PART-1`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L22) **enumerator** `EM_QURD_VERTEX = EM_QURD*4`
- [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L25-L28) **struct_specifier** `TILE_TEX`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L27) **field_declaration** `std::string szTexture;`
- [L30–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L30-L36) **struct_specifier** `VERTEX_XT2`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L32) **field_declaration** `D3DXVECTOR3 vPos;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L33) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L34) **field_declaration** `D3DXVECTOR2 vTex2;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L35) **field_declaration** `const static DWORD FVF;`
- [L38–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L38-L45) **struct_specifier** `VERTEX_XNT2`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L40) **field_declaration** `D3DXVECTOR3 vPos;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L41) **field_declaration** `D3DXVECTOR3 vNor;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L42) **field_declaration** `D3DXVECTOR2 vTex1;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L43) **field_declaration** `D3DXVECTOR2 vTex2;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L44) **field_declaration** `const static DWORD FVF;`
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L47-L50) **struct_specifier** `TILE`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L49) **field_declaration** `VERTEX_XNT2 sVertex[4];`
- [L52–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L52-L100) **class_specifier** `DxBlendData`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L55) **field_declaration** `BOOL m_bEnable;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L58) **field_declaration** `DWORD m_dwGrid;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L59) **field_declaration** `DWORD m_dwFaces;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L60) **field_declaration** `DWORD m_dwVertices;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L61) **field_declaration** `LPDIRECT3DVERTEXBUFFERQ m_pVB;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L62) **field_declaration** `LPDIRECT3DINDEXBUFFERQ m_pIB;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L63) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTex;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L64) **field_declaration** `LPDIRECT3DTEXTUREQ m_pAlphaTex;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L65) **field_declaration** `BOOL* m_pTileUSE;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L66) **field_declaration** `BOOL* m_pAlphaUSE;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L68) **field_declaration** `std::string m_szBaseTex;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L74) **field_declaration** `void InitData ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L75) **field_declaration** `void InitData ( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName );`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L77) **field_declaration** `void ModifyAlphaTex ( int _X, int _Y, BOOL bUSE );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L79) **field_declaration** `BOOL CheckTileUSE ();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L80) **field_declaration** `void ModifyVB ( LPDIRECT3DDEVICEQ pd3dDevice,TILE* pTile );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L81) **field_declaration** `void ModifyIB ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L83) **field_declaration** `void Modify_Height_PART ( TILE* pTile );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L85) **field_declaration** `void Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L88) **field_declaration** `void InitAlphaTex ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwColor );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L89) **field_declaration** `BOOL IsTileGrid ( int initX, int initZ );`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L92) **field_declaration** `void SaveFile_Edit ( CSerialFile &SFile );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L93) **field_declaration** `void LoadFile_Edit ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile, const char* pName );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L94) **field_declaration** `void SaveFile_Game ( CSerialFile &SFile );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L95) **field_declaration** `void LoadFile_Game ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile, const char* pName );`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L98) **declaration** `DxBlendData ();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L99) **declaration** `~DxBlendData ();`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L102) **type_definition** `typedef std::map<std::string,DxBlendData*> BLENDMAP;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L103) **type_definition** `typedef BLENDMAP::iterator BLENDMAP_ITER;`
- [L105–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L105-L127) **class_specifier** `DxBlend`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L108) **field_declaration** `BLENDMAP m_mapBlend;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L109) **field_declaration** `TILE_TEX* m_pTileTex;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L112) **field_declaration** `BOOL IsEnable();`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L113) **field_declaration** `void Create ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L114) **field_declaration** `void Modify ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L115) **field_declaration** `void ModifyTex ( LPDIRECT3DDEVICEQ pd3dDevice, const char* strName, int nTempX, int nTempY );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L116) **field_declaration** `void Modify_Height ( TILE* pTile );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L117) **field_declaration** `void Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L119) **field_declaration** `void SaveFile_Edit ( CSerialFile &SFile );`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L120) **field_declaration** `void LoadFile_Edit ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L121) **field_declaration** `void SaveFile_Game ( CSerialFile &SFile );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L122) **field_declaration** `void LoadFile_Game ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile );`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L125) **declaration** `DxBlend ();`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L126) **declaration** `~DxBlend ();`
- [L129–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L129-L153) **class_specifier** `DxColor`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L132) **field_declaration** `BOOL m_bEnable;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L135) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTex;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L136) **field_declaration** `D3DXCOLOR* m_pColor;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L140) **field_declaration** `void Create ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L141) **field_declaration** `void ColorChange ( D3DXCOLOR _cColor, int _X, int _Y );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L145) **field_declaration** `void SaveFile_Edit ( CSerialFile &SFile );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L146) **field_declaration** `void LoadFile_Edit ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile );`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L147) **field_declaration** `void SaveFile_Game ( CSerialFile &SFile );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L148) **field_declaration** `void LoadFile_Game ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L151) **declaration** `DxColor ();`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L152) **declaration** `~DxColor ();`

## Conditional compilation and directives
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L7) `#define USE_LENGTH 0x0001`

## Function list
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L71) `BOOL IsEnable()` → [`IsEnable`](../../../symbols/cf.md#sym-cf4812a6acd28e433a296c8b4fde6de2293dca5e)
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L139) `BOOL IsEnable()` → [`IsEnable`](../../../symbols/cf.md#sym-cf4812a6acd28e433a296c8b4fde6de2293dca5e)
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L143) `LPDIRECT3DTEXTUREQ GetTexture()` → [`GetTexture`](../../../symbols/38.md#sym-384a329994743ba88df06334c666168473ee1391)

### IsEnable — [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L71)

`BOOL IsEnable()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L71) **return_statement** `return m_bEnable;`

### IsEnable — [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L139)

`BOOL IsEnable()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L139) **return_statement** `return m_bEnable;`

### GetTexture — [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L143)

`LPDIRECT3DTEXTUREQ GetTexture()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L143) **return_statement** `return m_pTex;`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L12) **binary_expression** `EM_TEXSIZE-2`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L13) **binary_expression** `EM_TEXSIZE-4`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L14) **binary_expression** `EM_TEXSIZE_4+EM_TEXSIZE_4`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L15) **binary_expression** `EM_TEXSIZE+EM_TEXSIZE`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L15) **binary_expression** `EM_TEXSIZE+EM_TEXSIZE-2`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L17) **binary_expression** `EM_GRID*EM_GRID`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L18) **binary_expression** `EM_QURD*2`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L20) **binary_expression** `EM_VERTEX_PART*EM_VERTEX_PART`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L21) **binary_expression** `EM_VERTEX_PART+EM_VERTEX_PART`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L21) **binary_expression** `EM_VERTEX_PART+EM_VERTEX_PART-1`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L22) **binary_expression** `EM_QURD*4`

## Lexical fallback (review macro or parser coverage)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L11) `EM_TEXSIZE = 128,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L16) `EM_GRID = 31,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L19) `EM_VERTEX_PART = 32,`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L65) `BOOL* m_pTileUSE;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L66) `BOOL* m_pAlphaUSE;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L74) `void InitData ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L75) `void InitData ( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName );`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L80) `void ModifyVB ( LPDIRECT3DDEVICEQ pd3dDevice,TILE* pTile );`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L83) `void Modify_Height_PART ( TILE* pTile );`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L93) `void LoadFile_Edit ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile, const char* pName );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L95) `void LoadFile_Game ( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile &SFile, const char* pName );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L102) `typedef std::map<std::string,DxBlendData*> BLENDMAP;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L109) `TILE_TEX* m_pTileTex;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L113) `void Create ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L114) `void Modify ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L115) `void ModifyTex ( LPDIRECT3DDEVICEQ pd3dDevice, const char* strName, int nTempX, int nTempY );`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L116) `void Modify_Height ( TILE* pTile );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.h#L136) `D3DXCOLOR* m_pColor;`
