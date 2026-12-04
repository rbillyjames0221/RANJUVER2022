# RanSource/Lib_Engine/G-Logic/GLQuadTree.h

Source: [RanSource/Lib_Engine/G-Logic/GLQuadTree.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h)

- Encoding: `cp949`; lines: 412
- Parsed function definitions: 29; syntax errors: 1
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L2) `GLList.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLList.h)

## Types, fields, declarations, enumerators and macros
- [L5–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L5-L20) **enum_specifier** `EMDIVISION`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L8) **enumerator** `QUAD_DIV_01 = 2`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L9) **enumerator** `QUAD_DIV_02 = 4`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L10) **enumerator** `QUAD_DIV_03 = 8`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L11) **enumerator** `QUAD_DIV_04 = 16`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L12) **enumerator** `QUAD_DIV_05 = 32`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L13) **enumerator** `QUAD_DIV_06 = 64`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L14) **enumerator** `QUAD_DIV_07 = 128`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L15) **enumerator** `QUAD_DIV_08 = 256`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L16) **enumerator** `QUAD_DIV_09 = 512`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L17) **enumerator** `QUAD_DIV_10 = 1024`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L19) **enumerator** `QUAD_DEFAULT_DIV =QUAD_DIV_04`
- [L22–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L22-L25) **enum_specifier** `SQUADNODEFLAG`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L24) **enumerator** `QUAD_LEAF = 0x0001`
- [L53–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L53-L101) **struct_specifier** `SQUADNODE`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L55) **field_declaration** `DWORD dwFlag;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L56) **field_declaration** `int nMaxX, nMaxZ;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L57) **field_declaration** `int nMinX, nMinZ;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L59) **field_declaration** `DWORD dwCID;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L60) **field_declaration** `TYPE* pData;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L62) **field_declaration** `SQUADNODE* pParent;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L64) **field_declaration** `SQUADNODE* pNode11;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L65) **field_declaration** `SQUADNODE* pNode12;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L66) **field_declaration** `SQUADNODE* pNode21;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L67) **field_declaration** `SQUADNODE* pNode22;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L69) **field_declaration** `SQUADNODE* pFindNext;`
- [L103–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L103-L130) **struct_specifier** `BOUDRECT`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L105) **field_declaration** `int nMaxX;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L106) **field_declaration** `int nMaxZ;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L107) **field_declaration** `int nMinX;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L108) **field_declaration** `int nMinZ;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L131) **type_definition** `typedef BOUDRECT* PBOUDRECT;`
- [L134–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L134-L206) **class_specifier** `GLQuadTree`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L137) **field_declaration** `float m_fsrcMaxX, m_fsrcMaxZ;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L138) **field_declaration** `float m_fsrcMinX, m_fsrcMinZ;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L141) **field_declaration** `int m_nMaxX;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L142) **field_declaration** `int m_nMaxZ;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L143) **field_declaration** `int m_nMinX;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L144) **field_declaration** `int m_nMinZ;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L146) **field_declaration** `int m_nDivSizeX;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L147) **field_declaration** `int m_nDivSizeZ;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L149) **field_declaration** `int m_nAxisX;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L150) **field_declaration** `int m_nAxisZ;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L152) **field_declaration** `EMDIVISION m_emDivision;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L153) **field_declaration** `SQUADNODE<TYPE>* m_pRootNode;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L155) **field_declaration** `DWORD m_dwCellCount;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L156) **field_declaration** `SQUADNODE<TYPE>** m_pNodeArray;`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L159-L160) **field_declaration** `HRESULT MakeTree ( int nMaxX, int nMaxZ, int nMinX, int nMinZ, int nDivNum, SQUADNODE<TYPE>** ppNode );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L162) **field_declaration** `HRESULT SetState ( float fMaxX, float fMaxZ, float fMinX, float fMinZ, EMDIVISION emDiv );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L181) **field_declaration** `HRESULT MakeTree ();`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L186) **field_declaration** `void FindNodes ( BOUDRECT &Rect, SQUADNODE<TYPE>* pNode, SQUADNODE<TYPE>** pFindList );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L188) **field_declaration** `SQUADNODE<TYPE>* FindNode ( int nX, int nZ, SQUADNODE<TYPE>* pNode );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L204) **declaration** `GLQuadTree(void);`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L205) **declaration** `~GLQuadTree(void);`

## Function list
- [L27–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L27-L37) `inline int TOOVERNUMBER ( float fValue )` → [`TOOVERNUMBER`](../../../symbols/73.md#sym-73b4ef10f78e005c2b75f15400afaf8cf617624c)
- [L39–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L39-L49) `inline int TODOWNNUMBER ( float fValue )` → [`TODOWNNUMBER`](../../../symbols/91.md#sym-913b26bab68f610a8694a71c9682df8c5f293f3e)
- [L71–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L71-L86) `SQUADNODE () : dwFlag(NULL), nMaxX(0), nMaxZ(0), nMinX(0), nMinZ(0), dwCID(-1), pData(0), pParent(NULL), pNode11(NULL), pNode12(NULL), pNode21(NULL), pNode22(NULL), pFindNext(NULL)` → [`SQUADNODE`](../../../symbols/dd.md#sym-ddd654eb911444dd4caf15ec44120689d0ceb590)
- [L87–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L87-L95) `~SQUADNODE ()` → [`~SQUADNODE`](../../../symbols/24.md#sym-24b2ba646f392216bc019f3549512da1e10b79c6)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L97-L100) `BOOL IsWithInThisNode ( int nX, int nZ )` → [`IsWithInThisNode`](../../../symbols/c1.md#sym-c18b776beb0783b373a52cafd8301bfd901328df)
- [L110–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L110-L116) `BOUDRECT () : nMaxX(0), nMaxZ(0), nMinX(0), nMinZ(0)` → [`BOUDRECT`](../../../symbols/59.md#sym-59794593d924f57897473ae6c6e1f6651e62ea57)
- [L118–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L118-L124) `BOUDRECT ( int MaX, int MaZ, int MiX, int MiZ )` → [`BOUDRECT`](../../../symbols/59.md#sym-59794593d924f57897473ae6c6e1f6651e62ea57)
- [L126–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L126-L129) `BOOL IsWithIn ( int nX, int nZ )` → [`IsWithIn`](../../../symbols/15.md#sym-159bb34d67d2089c363b9b93e8996a40e3305008)
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L164) `int GetMaxX ()` → [`GetMaxX`](../../../symbols/6f.md#sym-6fb8fcdd45120abb83c28e5c2a502909865e7201)
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L165) `int GetMaxZ ()` → [`GetMaxZ`](../../../symbols/f6.md#sym-f62b13ca44f3cbb7048510b01c3ea1489cd0e3d9)
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L166) `int GetMinX ()` → [`GetMinX`](../../../symbols/d6.md#sym-d6afaaf6773a802b8d8258e1de0a215a2b7bed15)
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L167) `int GetMinZ ()` → [`GetMinZ`](../../../symbols/6c.md#sym-6c06f767989191b1b67995fefdf4c4c02ab1231b)
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L169) `int GetSizeX ()` → [`GetSizeX`](../../../symbols/8f.md#sym-8f0fe47d15580dca3265bafd4a7a6ac2544909de)
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L170) `int GetSizeZ ()` → [`GetSizeZ`](../../../symbols/6d.md#sym-6dadd874ae8970aead8ec1566ee05b586eb078a0)
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L172) `int GetDivSizeX ()` → [`GetDivSizeX`](../../../symbols/31.md#sym-31042ebd18deb50c63bb339fff806fb190f822d4)
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L173) `int GetDivSizeZ ()` → [`GetDivSizeZ`](../../../symbols/f2.md#sym-f261c56185336c1852782d7129a60488cb5c7992)
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L175) `int GetAxisX ()` → [`GetAxisX`](../../../symbols/2e.md#sym-2eac6385cef44d2c00cc9aa7f162e081d2ae818a)
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L176) `int GetAxisZ ()` → [`GetAxisZ`](../../../symbols/1e.md#sym-1e9a54ae9e50016ab5c56b6c2dff33de09307ffb)
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L178) `DWORD GetCellNum ()` → [`GetCellNum`](../../../symbols/b7.md#sym-b7b4cd50cb1af9f4ba2e8ecd6e74a1ca582bc689)
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L187) `SQUADNODE<TYPE>* FindNode ( int nX, int nZ )` → [`FindNode`](../../../symbols/43.md#sym-4398766896fa92e6e9df13d2e40a759a4cef192c)
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L189) `SQUADNODE<TYPE>* GetRootNode ()` → [`GetRootNode`](../../../symbols/26.md#sym-26977c33eada706ead5b114a37a6167a7c7fe20d)
- [L191–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L191-L201) `SQUADNODE<TYPE>* GetNode ( int nIndex )` → [`GetNode`](../../../symbols/f3.md#sym-f3d2d440789b7ae879aa0d8b744a0d95419bf803)
- [L209–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L209-L226) `GLQuadTree<TYPE>::GLQuadTree(void) : m_fsrcMaxX(0.0f), m_fsrcMaxZ(0.0f), m_fsrcMinX(0.0f), m_fsrcMinZ(0.0f), m_nMaxX(0), m_nMaxZ(0), m_nMinX(0), m_nMinZ(0), m_nDivSizeX(0), m_nDivSizeZ(0), m_nAxisX(0), m_nAxisZ(0), m_pRootNode(NULL), m_pNodeArray(NULL)` → [`GLQuadTree`](../../../symbols/70.md#sym-706eba455fadc5677705f40357c5119c92ebc3f9)
- [L229–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L229-L233) `GLQuadTree<TYPE>::~GLQuadTree(void)` → [`~GLQuadTree`](../../../symbols/d6.md#sym-d67cf11ac321f962d4639e43ee34e5aa1335b22f)
- [L236–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L236-L284) `HRESULT GLQuadTree<TYPE>::SetState ( float fMaxX, float fMaxZ, float fMinX, float fMinZ, EMDIVISION emDiv )` → [`SetState`](../../../symbols/2e.md#sym-2ebcab5fdb718e6dafa47a3477b3eaa6f3fe0daa)
- [L287–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L287-L295) `HRESULT GLQuadTree<TYPE>::MakeTree ()` → [`MakeTree`](../../../symbols/39.md#sym-39466f701b7a75ca7125de2c0042d434a57ecd80)
- [L298–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L298-L358) `HRESULT GLQuadTree<TYPE>::MakeTree ( int nMaxX, int nMaxZ, int nMinX, int nMinZ, int nDivNum, SQUADNODE<TYPE>** ppNode )` → [`MakeTree`](../../../symbols/39.md#sym-39466f701b7a75ca7125de2c0042d434a57ecd80)
- [L361–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L361-L383) `SQUADNODE<TYPE>* GLQuadTree<TYPE>::FindNode ( int nX, int nZ, SQUADNODE<TYPE>* pNode )` → [`FindNode`](../../../symbols/43.md#sym-4398766896fa92e6e9df13d2e40a759a4cef192c)
- [L386–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L386-L412) `void GLQuadTree<TYPE>::FindNodes ( BOUDRECT &Rect, SQUADNODE<TYPE>* pNode, SQUADNODE<TYPE>** ppFindList )` → [`FindNodes`](../../../symbols/db.md#sym-dbfb1b6b9069275e363130b9ae81654d540d794b)

### TOOVERNUMBER — [L27–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L27-L37)

`inline int TOOVERNUMBER ( float fValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L30) **assignment_expression** `nValue = (int) fValue`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L30) **cast_expression** `(int) fValue`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L31) **binary_expression** `fValue >= 0.0f`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L31) **if_statement** `if ( fValue >= 0.0f )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L33) **assignment_expression** `nValue += +1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L33) **binary_expression** `fValue != (float)nValue`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L33) **cast_expression** `(float)nValue`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L33) **if_statement** `if ( fValue != (float)nValue )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L36) **return_statement** `return nValue;`

### TODOWNNUMBER — [L39–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L39-L49)

`inline int TODOWNNUMBER ( float fValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L42) **assignment_expression** `nValue = (int) fValue`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L42) **cast_expression** `(int) fValue`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L43) **binary_expression** `fValue < 0.0f`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L43) **if_statement** `if ( fValue < 0.0f )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L45) **assignment_expression** `nValue += -1`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L45) **binary_expression** `fValue != (float)nValue`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L45) **cast_expression** `(float)nValue`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L45) **if_statement** `if ( fValue != (float)nValue )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L48) **return_statement** `return nValue;`

### SQUADNODE — [L71–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L71-L86)

`SQUADNODE () : dwFlag(NULL), nMaxX(0), nMaxZ(0), nMinX(0), nMinZ(0), dwCID(-1), pData(0), pParent(NULL), pNode11(NULL), pNode12(NULL), pNode21(NULL), pNode22(NULL), pFindNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~SQUADNODE — [L87–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L87-L95)

`~SQUADNODE ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L89) **call_expression** `SAFE_DELETE(pData)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L91) **call_expression** `SAFE_DELETE(pNode11)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L92) **call_expression** `SAFE_DELETE(pNode12)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L93) **call_expression** `SAFE_DELETE(pNode21)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L94) **call_expression** `SAFE_DELETE(pNode22)`

### IsWithInThisNode — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L97-L100)

`BOOL IsWithInThisNode ( int nX, int nZ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nMinX<=nX`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nMinX<=nX && nX<nMaxX`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nMinX<=nX && nX<nMaxX && nMinZ<=nZ`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nMinX<=nX && nX<nMaxX && nMinZ<=nZ && nZ<nMaxZ`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nMinZ<=nZ`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nX<nMaxX`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **binary_expression** `nZ<nMaxZ`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L99) **return_statement** `return ( nMinX<=nX && nX<nMaxX && nMinZ<=nZ && nZ<nMaxZ );`

### BOUDRECT — [L110–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L110-L116)

`BOUDRECT () : nMaxX(0), nMaxZ(0), nMinX(0), nMinZ(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### BOUDRECT — [L118–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L118-L124)

`BOUDRECT ( int MaX, int MaZ, int MiX, int MiZ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L120) **assignment_expression** `nMaxX = MaX`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L121) **assignment_expression** `nMaxZ = MaZ`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L122) **assignment_expression** `nMinX = MiX`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L123) **assignment_expression** `nMinZ = MiZ`

### IsWithIn — [L126–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L126-L129)

`BOOL IsWithIn ( int nX, int nZ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nMinX<=nX`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nMinX<=nX && nX<nMaxX`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nMinX<=nX && nX<nMaxX && nMinZ<=nZ`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nMinX<=nX && nX<nMaxX && nMinZ<=nZ && nZ<nMaxZ`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nMinZ<=nZ`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nX<nMaxX`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **binary_expression** `nZ<nMaxZ`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L128) **return_statement** `return ( nMinX<=nX && nX<nMaxX && nMinZ<=nZ && nZ<nMaxZ );`

### GetMaxX — [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L164)

`int GetMaxX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L164) **return_statement** `return m_nMaxX;`

### GetMaxZ — [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L165)

`int GetMaxZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L165) **return_statement** `return m_nMaxZ;`

### GetMinX — [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L166)

`int GetMinX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L166) **return_statement** `return m_nMinX;`

### GetMinZ — [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L167)

`int GetMinZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L167) **return_statement** `return m_nMinZ;`

### GetSizeX — [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L169)

`int GetSizeX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L169) **binary_expression** `m_nMaxX-m_nMinX`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L169) **return_statement** `return m_nMaxX-m_nMinX;`

### GetSizeZ — [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L170)

`int GetSizeZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L170) **binary_expression** `m_nMaxZ-m_nMinZ`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L170) **return_statement** `return m_nMaxZ-m_nMinZ;`

### GetDivSizeX — [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L172)

`int GetDivSizeX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L172) **return_statement** `return m_nDivSizeX;`

### GetDivSizeZ — [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L173)

`int GetDivSizeZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L173) **return_statement** `return m_nDivSizeZ;`

### GetAxisX — [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L175)

`int GetAxisX ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L175) **return_statement** `return m_nAxisX;`

### GetAxisZ — [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L176)

`int GetAxisZ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L176) **return_statement** `return m_nAxisZ;`

### GetCellNum — [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L178)

`DWORD GetCellNum ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L178) **return_statement** `return m_dwCellCount;`

### FindNode — [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L187)

`SQUADNODE<TYPE>* FindNode ( int nX, int nZ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L187) **call_expression** `FindNode ( nX, nZ, m_pRootNode )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L187) **return_statement** `return FindNode ( nX, nZ, m_pRootNode );`

### GetRootNode — [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L189)

`SQUADNODE<TYPE>* GetRootNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L189) **return_statement** `return m_pRootNode;`

### GetNode — [L191–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L191-L201)

`SQUADNODE<TYPE>* GetNode ( int nIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L194) **binary_expression** `m_dwCellCount <= (DWORD)nIndex`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L194) **binary_expression** `nIndex < 0`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L194) **binary_expression** `nIndex < 0 \|\| m_dwCellCount <= (DWORD)nIndex`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L194) **cast_expression** `(DWORD)nIndex`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L194) **if_statement** `if ( nIndex < 0 \|\| m_dwCellCount <= (DWORD)nIndex )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L196) **call_expression** `CDebugSet::ToLogFile( "<string>" )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L197) **return_statement** `return NULL;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L200) **return_statement** `return m_pNodeArray[nIndex];`

### GLQuadTree<TYPE>::GLQuadTree — [L209–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L209-L226)

`GLQuadTree<TYPE>::GLQuadTree(void) : m_fsrcMaxX(0.0f), m_fsrcMaxZ(0.0f), m_fsrcMinX(0.0f), m_fsrcMinZ(0.0f), m_nMaxX(0), m_nMaxZ(0), m_nMinX(0), m_nMinZ(0), m_nDivSizeX(0), m_nDivSizeZ(0), m_nAxisX(0), m_nAxisZ(0), m_pRootNode(NULL), m_pNodeArray(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GLQuadTree<TYPE>::~GLQuadTree — [L229–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L229-L233)

`GLQuadTree<TYPE>::~GLQuadTree(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L231) **call_expression** `SAFE_DELETE(m_pRootNode)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L232) **call_expression** `SAFE_DELETE_ARRAY(m_pNodeArray)`

### GLQuadTree<TYPE>::SetState — [L236–284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L236-L284)

`HRESULT GLQuadTree<TYPE>::SetState ( float fMaxX, float fMaxZ, float fMinX, float fMinZ, EMDIVISION emDiv )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L238) **binary_expression** `fMaxX <= fMinX`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L238) **binary_expression** `fMaxX <= fMinX \|\| fMaxZ <= fMinZ`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L238) **binary_expression** `fMaxZ <= fMinZ`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L238) **if_statement** `if ( fMaxX <= fMinX \|\| fMaxZ <= fMinZ )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L238) **return_statement** `return E_FAIL;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L240) **assignment_expression** `m_fsrcMaxX = fMaxX`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L241) **assignment_expression** `m_fsrcMaxZ = fMaxZ`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L242) **assignment_expression** `m_fsrcMinX = fMinX`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L243) **assignment_expression** `m_fsrcMinZ = fMinZ`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L245) **assignment_expression** `m_nMaxX = TOOVERNUMBER ( fMaxX )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L245) **call_expression** `TOOVERNUMBER ( fMaxX )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L246) **assignment_expression** `m_nMaxZ = TOOVERNUMBER ( fMaxZ )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L246) **call_expression** `TOOVERNUMBER ( fMaxZ )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L248) **assignment_expression** `m_nMinX = TODOWNNUMBER ( fMinX )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L248) **call_expression** `TODOWNNUMBER ( fMinX )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L249) **assignment_expression** `m_nMinZ = TODOWNNUMBER ( fMinZ )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L249) **call_expression** `TODOWNNUMBER ( fMinZ )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L251) **assignment_expression** `m_emDivision = emDiv`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L253) **assignment_expression** `m_nAxisX = ( m_nMaxX - m_nMinX ) / 2 + m_nMinX`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L253) **binary_expression** `( m_nMaxX - m_nMinX ) / 2`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L253) **binary_expression** `( m_nMaxX - m_nMinX ) / 2 + m_nMinX`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L253) **binary_expression** `m_nMaxX - m_nMinX`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L254) **assignment_expression** `m_nAxisZ = ( m_nMaxZ - m_nMinZ ) / 2 + m_nMinZ`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L254) **binary_expression** `( m_nMaxZ - m_nMinZ ) / 2`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L254) **binary_expression** `( m_nMaxZ - m_nMinZ ) / 2 + m_nMinZ`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L254) **binary_expression** `m_nMaxZ - m_nMinZ`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L256) **binary_expression** `m_nMaxX - m_nMinX`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L256) **call_expression** `float ( m_nMaxX - m_nMinX )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L256) **init_declarator** `fSizeX = float ( m_nMaxX - m_nMinX )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L257) **binary_expression** `m_nMaxZ - m_nMinZ`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L257) **call_expression** `float ( m_nMaxZ - m_nMinZ )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L257) **init_declarator** `fSizeZ = float ( m_nMaxZ - m_nMinZ )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L259) **binary_expression** `fSizeX / float(emDiv)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L259) **call_expression** `float(emDiv)`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L259) **init_declarator** `fDivSizeX = fSizeX / float(emDiv)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L260) **binary_expression** `fSizeZ / float(emDiv)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L260) **call_expression** `float(emDiv)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L260) **init_declarator** `fDivSizeZ = fSizeZ / float(emDiv)`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L262) **assignment_expression** `fDivSizeZ = fDivSizeX`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L262) **binary_expression** `fDivSizeX > fDivSizeZ`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L262) **if_statement** `if ( fDivSizeX > fDivSizeZ )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L263) **assignment_expression** `fDivSizeX = fDivSizeZ`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L265) **assignment_expression** `m_nDivSizeX = TOOVERNUMBER ( fDivSizeX )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L265) **call_expression** `TOOVERNUMBER ( fDivSizeX )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L266) **assignment_expression** `m_nDivSizeZ = TOOVERNUMBER ( fDivSizeZ )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L266) **call_expression** `TOOVERNUMBER ( fDivSizeZ )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L268) **binary_expression** `m_nDivSizeX * emDiv`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L268) **init_declarator** `nSizeX = m_nDivSizeX * emDiv`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L269) **binary_expression** `m_nDivSizeZ * emDiv`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L269) **init_declarator** `nSizeZ = m_nDivSizeZ * emDiv`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L271) **assignment_expression** `m_nMaxX = m_nAxisX + m_nDivSizeX * emDiv/2`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L271) **binary_expression** `m_nAxisX + m_nDivSizeX * emDiv/2`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L271) **binary_expression** `m_nDivSizeX * emDiv`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L271) **binary_expression** `m_nDivSizeX * emDiv/2`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L272) **assignment_expression** `m_nMaxZ = m_nAxisZ + m_nDivSizeZ * emDiv/2`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L272) **binary_expression** `m_nAxisZ + m_nDivSizeZ * emDiv/2`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L272) **binary_expression** `m_nDivSizeZ * emDiv`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L272) **binary_expression** `m_nDivSizeZ * emDiv/2`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L274) **assignment_expression** `m_nMinX = m_nAxisX - m_nDivSizeX * emDiv/2`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L274) **binary_expression** `m_nAxisX - m_nDivSizeX * emDiv/2`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L274) **binary_expression** `m_nDivSizeX * emDiv`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L274) **binary_expression** `m_nDivSizeX * emDiv/2`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L275) **assignment_expression** `m_nMinZ = m_nAxisZ - m_nDivSizeZ * emDiv/2`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L275) **binary_expression** `m_nAxisZ - m_nDivSizeZ * emDiv/2`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L275) **binary_expression** `m_nDivSizeZ * emDiv`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L275) **binary_expression** `m_nDivSizeZ * emDiv/2`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L277) **assignment_expression** `m_nAxisX = ( m_nMaxX - m_nMinX ) / 2 + m_nMinX`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L277) **binary_expression** `( m_nMaxX - m_nMinX ) / 2`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L277) **binary_expression** `( m_nMaxX - m_nMinX ) / 2 + m_nMinX`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L277) **binary_expression** `m_nMaxX - m_nMinX`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L278) **assignment_expression** `m_nAxisZ = ( m_nMaxZ - m_nMinZ ) / 2 + m_nMinZ`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L278) **binary_expression** `( m_nMaxZ - m_nMinZ ) / 2`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L278) **binary_expression** `( m_nMaxZ - m_nMinZ ) / 2 + m_nMinZ`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L278) **binary_expression** `m_nMaxZ - m_nMinZ`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L280) **call_expression** `SAFE_DELETE_ARRAY(m_pNodeArray)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L281) **assignment_expression** `m_pNodeArray = new SQUADNODE<TYPE>`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L281) **new_expression** `new SQUADNODE<TYPE>`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L283) **return_statement** `return S_OK;`

### GLQuadTree<TYPE>::MakeTree — [L287–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L287-L295)

`HRESULT GLQuadTree<TYPE>::MakeTree ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L289) **call_expression** `SAFE_DELETE(m_pRootNode)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L291) **assignment_expression** `m_dwCellCount = 0`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L292) **call_expression** `MakeTree ( m_nMaxX, m_nMaxZ, m_nMinX, m_nMinZ, (int)m_emDivision, &m_pRootNode )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L292) **cast_expression** `(int)m_emDivision`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L294) **return_statement** `return S_OK;`

### GLQuadTree<TYPE>::MakeTree — [L298–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L298-L358)

`HRESULT GLQuadTree<TYPE>::MakeTree ( int nMaxX, int nMaxZ, int nMinX, int nMinZ, int nDivNum, SQUADNODE<TYPE>** ppNode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L301) **init_declarator** `hr = S_OK`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L303) **assignment_expression** `*ppNode = new SQUADNODE<TYPE>`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L303) **new_expression** `new SQUADNODE<TYPE>`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L304) **assignment_expression** `(*ppNode)->nMaxX = nMaxX`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L305) **assignment_expression** `(*ppNode)->nMaxZ = nMaxZ`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L306) **assignment_expression** `(*ppNode)->nMinX = nMinX`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L307) **assignment_expression** `(*ppNode)->nMinZ = nMinZ`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L309) **binary_expression** `nDivNum == 1`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L309) **if_statement** `if ( nDivNum == 1 )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L311) **assignment_expression** `(*ppNode)->dwFlag \|= QUAD_LEAF`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L312) **assignment_expression** `(*ppNode)->pData = new TYPE`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L312) **new_expression** `new TYPE`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L313) **assignment_expression** `(*ppNode)->dwCID = m_dwCellCount`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L315) **assignment_expression** `m_pNodeArray[m_dwCellCount] = (*ppNode)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L316) **update_expression** `m_dwCellCount++`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L318) **return_statement** `return S_OK;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L321) **assignment_expression** `nDivNum /= 2`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L323) **binary_expression** `(nMaxX-nMinX) / 2`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L323) **binary_expression** `nMaxX-nMinX`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L323) **init_declarator** `nDivSX = (nMaxX-nMinX) / 2`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L324) **binary_expression** `(nMaxZ-nMinZ) / 2`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L324) **binary_expression** `nMaxZ-nMinZ`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L324) **init_declarator** `nDivSZ = (nMaxZ-nMinZ) / 2`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L326) **binary_expression** `nMinX + nDivSX`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L326) **init_declarator** `nMidX = nMinX + nDivSX`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L327) **binary_expression** `nMinZ + nDivSZ`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L327) **init_declarator** `nMidZ = nMinZ + nDivSZ`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L345) **call_expression** `MakeTree ( nMaxX, nMaxZ, nMidX, nMidZ, nDivNum, &(*ppNode)->pNode11 )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L346) **assignment_expression** `(*ppNode)->pNode11->pParent = (*ppNode)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L348) **call_expression** `MakeTree ( nMidX, nMaxZ, nMinX, nMidZ, nDivNum, &(*ppNode)->pNode12 )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L349) **assignment_expression** `(*ppNode)->pNode12->pParent = (*ppNode)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L351) **call_expression** `MakeTree ( nMaxX, nMidZ, nMidX, nMinZ, nDivNum, &(*ppNode)->pNode21 )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L352) **assignment_expression** `(*ppNode)->pNode21->pParent = (*ppNode)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L354) **call_expression** `MakeTree ( nMidX, nMidZ, nMinX, nMinZ, nDivNum, &(*ppNode)->pNode22 )`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L355) **assignment_expression** `(*ppNode)->pNode22->pParent = (*ppNode)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L357) **return_statement** `return S_OK;`

### GLQuadTree<TYPE>::FindNode — [L361–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L361-L383)

`SQUADNODE<TYPE>* GLQuadTree<TYPE>::FindNode ( int nX, int nZ, SQUADNODE<TYPE>* pNode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L363) **binary_expression** `nX < pNode->nMaxX`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L363) **binary_expression** `pNode->nMinX <= nX`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L363) **binary_expression** `pNode->nMinX <= nX && nX < pNode->nMaxX`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L363) **if_statement** `if ( pNode->nMinX <= nX && nX < pNode->nMaxX && pNode->nMinZ <= nZ && nZ < pNode->nMaxZ )`
- [L363–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L363-L364) **binary_expression** `pNode->nMinX <= nX && nX < pNode->nMaxX && pNode->nMinZ <= nZ`
- [L363–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L363-L364) **binary_expression** `pNode->nMinX <= nX && nX < pNode->nMaxX && pNode->nMinZ <= nZ && nZ < pNode->nMaxZ`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L364) **binary_expression** `nZ < pNode->nMaxZ`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L364) **binary_expression** `pNode->nMinZ <= nZ`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L366) **binary_expression** `pNode->dwFlag&QUAD_LEAF`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L366) **if_statement** `if ( pNode->dwFlag&QUAD_LEAF )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L366) **return_statement** `return pNode;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L368) **init_declarator** `* pFinded = NULL`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L369) **assignment_expression** `pFinded = FindNode ( nX, nZ, pNode->pNode11 )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L369) **call_expression** `FindNode ( nX, nZ, pNode->pNode11 )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L370) **if_statement** `if ( pFinded )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L370) **return_statement** `return pFinded;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L372) **assignment_expression** `pFinded = FindNode ( nX, nZ, pNode->pNode12 )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L372) **call_expression** `FindNode ( nX, nZ, pNode->pNode12 )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L373) **if_statement** `if ( pFinded )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L373) **return_statement** `return pFinded;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L375) **assignment_expression** `pFinded = FindNode ( nX, nZ, pNode->pNode21 )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L375) **call_expression** `FindNode ( nX, nZ, pNode->pNode21 )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L376) **if_statement** `if ( pFinded )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L376) **return_statement** `return pFinded;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L378) **assignment_expression** `pFinded = FindNode ( nX, nZ, pNode->pNode22 )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L378) **call_expression** `FindNode ( nX, nZ, pNode->pNode22 )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L379) **if_statement** `if ( pFinded )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L379) **return_statement** `return pFinded;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L382) **return_statement** `return NULL;`

### GLQuadTree<TYPE>::FindNodes — [L386–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L386-L412)

`void GLQuadTree<TYPE>::FindNodes ( BOUDRECT &Rect, SQUADNODE<TYPE>* pNode, SQUADNODE<TYPE>** ppFindList )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L388) **binary_expression** `pNode->nMaxX<Rect.nMinX`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L388) **binary_expression** `pNode->nMaxX<Rect.nMinX && pNode->nMinX<Rect.nMinX`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L388) **binary_expression** `pNode->nMinX<Rect.nMinX`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L388) **if_statement** `if ( pNode->nMaxX<Rect.nMinX && pNode->nMinX<Rect.nMinX )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L389) **return_statement** `return;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L391) **binary_expression** `pNode->nMaxX>Rect.nMaxX`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L391) **binary_expression** `pNode->nMaxX>Rect.nMaxX && pNode->nMinX>Rect.nMaxX`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L391) **binary_expression** `pNode->nMinX>Rect.nMaxX`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L391) **if_statement** `if ( pNode->nMaxX>Rect.nMaxX && pNode->nMinX>Rect.nMaxX )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L392) **return_statement** `return;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L394) **binary_expression** `pNode->nMaxZ<Rect.nMinZ`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L394) **binary_expression** `pNode->nMaxZ<Rect.nMinZ && pNode->nMinZ<Rect.nMinZ`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L394) **binary_expression** `pNode->nMinZ<Rect.nMinZ`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L394) **if_statement** `if ( pNode->nMaxZ<Rect.nMinZ && pNode->nMinZ<Rect.nMinZ )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L395) **return_statement** `return;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L397) **binary_expression** `pNode->nMaxZ>Rect.nMaxZ`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L397) **binary_expression** `pNode->nMaxZ>Rect.nMaxZ && pNode->nMinZ>Rect.nMaxZ`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L397) **binary_expression** `pNode->nMinZ>Rect.nMaxZ`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L397) **if_statement** `if ( pNode->nMaxZ>Rect.nMaxZ && pNode->nMinZ>Rect.nMaxZ )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L398) **return_statement** `return;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L400) **binary_expression** `pNode->dwFlag&QUAD_LEAF`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L400) **if_statement** `if ( pNode->dwFlag&QUAD_LEAF )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L402) **assignment_expression** `pNode->pFindNext = (*ppFindList)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L403) **assignment_expression** `(*ppFindList) = pNode`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L405) **return_statement** `return;`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L408) **call_expression** `FindNodes ( Rect, pNode->pNode11, &(*ppFindList) )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L409) **call_expression** `FindNodes ( Rect, pNode->pNode12, &(*ppFindList) )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L410) **call_expression** `FindNodes ( Rect, pNode->pNode21, &(*ppFindList) )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L411) **call_expression** `FindNodes ( Rect, pNode->pNode22, &(*ppFindList) )`

## Call-name cross-reference candidates
- [`FindNode`](../../../symbols/43.md#sym-4398766896fa92e6e9df13d2e40a759a4cef192c): [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L187), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L369), [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L372), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L375), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L378)
- [`FindNodes`](../../../symbols/db.md#sym-dbfb1b6b9069275e363130b9ae81654d540d794b): [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L408), [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L409), [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L410), [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L411)
- [`MakeTree`](../../../symbols/39.md#sym-39466f701b7a75ca7125de2c0042d434a57ecd80): [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L292), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L345), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L348), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L351), [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L354)
- [`SAFE_DELETE`](../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L89), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L93), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L94), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L231), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L289)
- [`SAFE_DELETE_ARRAY`](../../../symbols/28.md#sym-286ad9bf6f23a6016914363c7f6478364ab875e9): [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L232), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L280)
- [`TODOWNNUMBER`](../../../symbols/91.md#sym-913b26bab68f610a8694a71c9682df8c5f293f3e): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L248), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L249)
- [`TOOVERNUMBER`](../../../symbols/73.md#sym-73b4ef10f78e005c2b75f15400afaf8cf617624c): [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L245), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L246), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L265), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L266)
- [`ToLogFile`](../../../symbols/d6.md#sym-d619bc04f4eb61ab12a650c79390c4fad340411a): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L196)
- [`float`](../../../symbols/68.md#sym-685e80366130387cb75c055248326976d16fdf8d): [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L256), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L257), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L259), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L260)

## Lexical fallback (review macro or parser coverage)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L8) `QUAD_DIV_01 = 2,`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L9) `QUAD_DIV_02 = 4,`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L10) `QUAD_DIV_03 = 8,`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L11) `QUAD_DIV_04 = 16,`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L12) `QUAD_DIV_05 = 32,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L13) `QUAD_DIV_06 = 64,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L14) `QUAD_DIV_07 = 128,`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L15) `QUAD_DIV_08 = 256,`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L16) `QUAD_DIV_09 = 512,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L17) `QUAD_DIV_10 = 1024,`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L19) `QUAD_DEFAULT_DIV =QUAD_DIV_04,`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L24) `QUAD_LEAF = 0x0001,`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L60) `TYPE* pData;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L62) `SQUADNODE* pParent;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L64) `SQUADNODE* pNode11;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L65) `SQUADNODE* pNode12;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L66) `SQUADNODE* pNode21;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L67) `SQUADNODE* pNode22;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L69) `SQUADNODE* pFindNext;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L77) `dwCID(-1),`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L131) `typedef BOUDRECT* PBOUDRECT;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L153) `SQUADNODE<TYPE>* m_pRootNode;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L156) `SQUADNODE<TYPE>** m_pNodeArray;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L160) `int nDivNum, SQUADNODE<TYPE>** ppNode );`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L186) `void FindNodes ( BOUDRECT &Rect, SQUADNODE<TYPE>* pNode, SQUADNODE<TYPE>** pFindList );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L188) `SQUADNODE<TYPE>* FindNode ( int nX, int nZ, SQUADNODE<TYPE>* pNode );`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L191) `SQUADNODE<TYPE>* GetNode ( int nIndex )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L299) `int nDivNum, SQUADNODE<TYPE>** ppNode )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L361) `SQUADNODE<TYPE>* GLQuadTree<TYPE>::FindNode ( int nX, int nZ, SQUADNODE<TYPE>* pNode )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L386) `void GLQuadTree<TYPE>::FindNodes ( BOUDRECT &Rect, SQUADNODE<TYPE>* pNode, SQUADNODE<TYPE>** ppFindList )`

## Parser issue locations
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLQuadTree.h#L281) ERROR
