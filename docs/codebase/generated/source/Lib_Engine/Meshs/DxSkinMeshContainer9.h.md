# RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h

Source: [RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h)

- Encoding: `cp949`; lines: 198
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L9) `DxSMeshDATA.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxSMeshDATA.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSMeshDATA.h)

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L3) **class_specifier** `CSerialFile`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L4) **class_specifier** `basestream`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L6) **struct_specifier** `DxSkinVB_ATT`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L7) **struct_specifier** `SMATERIAL_PIECE`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L8) **struct_specifier** `DXMATERIAL_CHAR_EFF`
- [L12–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L12-L32) **struct_specifier** `DXMATERIALEX`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L16) **enumerator** `FLAG_ALPHA_HARD = 0x0001`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L17) **enumerator** `FLAG_ALPHA_SOFT = 0x0002`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L20) **field_declaration** `DWORD dwFlags;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L21) **field_declaration** `DWORD m_dwTexID;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L22) **field_declaration** `LPDIRECT3DTEXTUREQ pTexture;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L31) **field_declaration** `void RELEASE ( LPD3DXMATERIAL pMaterials );`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L72-L73) **preproc_def** `#define COL_ERR (-1)`
- [L75–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L75-L93) **struct_specifier** `SVERTEXINFLU`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L77) **enumerator** `MAX_BONE = 6`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L78) **field_declaration** `const static DWORD VERSION;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L80) **field_declaration** `DWORD m_dwIndex;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L81) **field_declaration** `D3DXVECTOR3 m_vVector;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L82) **field_declaration** `D3DXVECTOR3 m_vNormal;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L84) **field_declaration** `DWORD m_dwNumBone;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L85) **field_declaration** `DWORD m_pBone[MAX_BONE];`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L86) **field_declaration** `float m_pWeights[MAX_BONE];`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L88) **field_declaration** `BOOL SaveFile ( CSerialFile &SFile );`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L89) **field_declaration** `BOOL LoadFile ( basestream &SFile );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L91) **declaration** `SVERTEXINFLU ();`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L92) **field_declaration** `void SetBoneNum ( DWORD _dwBone );`
- [L95–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L95-L104) **struct_specifier** `SBoneInfluence`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L97) **enumerator** `MAX_BONE = 6`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L98) **field_declaration** `DWORD dwInfue;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L99) **field_declaration** `DWORD pVertices[MAX_BONE];`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L100) **field_declaration** `float pWeights[MAX_BONE];`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L102) **declaration** `SBoneInfluence ();`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L103) **field_declaration** `void SetInfue ( DWORD _dwInfue );`
- [L111–193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L111-L193) **struct_specifier** `SMeshContainer`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L113) **field_declaration** `static DWORD VERSION;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L115) **field_declaration** `DXMATERIALEX* pMaterialEx;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L118) **field_declaration** `LPD3DXMESH pOrigMesh;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L119) **field_declaration** `LPD3DXATTRIBUTERANGE pAttributeTable;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L121) **field_declaration** `DWORD NumAttributeGroups;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L122) **field_declaration** `DWORD NumInfl;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L123) **field_declaration** `LPD3DXBUFFER pBoneCombinationBuf;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L124) **field_declaration** `char* szBoneName;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L125) **field_declaration** `DWORD dwNumBoneMatrix;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L126) **field_declaration** `D3DXMATRIX** ppBoneMatrixPtrs;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L127) **field_declaration** `D3DXMATRIX* pBoneOffsetMatrices;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L128) **field_declaration** `DWORD NumPaletteEntries;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L129) **field_declaration** `bool UseSoftwareVP;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L130) **field_declaration** `DWORD iAttributeSW;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L133) **field_declaration** `BYTE* m_pVB_DATA;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L134) **field_declaration** `DWORD m_dwFVF;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L135) **field_declaration** `DWORD m_dwVertexNUM;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L137) **field_declaration** `DxSkinVB_ATT* m_pSlimMesh;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L139) **field_declaration** `SMeshContainer *pGlobalNext;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L153) **declaration** `~SMeshContainer();`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L156) **field_declaration** `HRESULT GenerateSkinnedMesh ( IDirect3DDevice9 *pd3dDevice, bool &bUseSoftwareVP );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L157) **field_declaration** `BOOL IsCartoon_CreateMesh( LPDIRECT3DDEVICEQ pd3dDevice, float fThickness, float fSizeADD );`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L160) **field_declaration** `LPDIRECT3DTEXTUREQ SetMaterial ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD nIndex, BOOL& bZBiasChange, SMATERIAL_PIECE *pmtrlPiece=NULL, DXMATERIAL_CHAR_EFF* pmtrlSpecular=NULL );`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L161) **field_declaration** `HRESULT ReSetMaterial ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L164) **field_declaration** `BOOL IsAlphaTex_HARD ( DWORD nMtIndex );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L165) **field_declaration** `BOOL IsAlphaTex_SOFT ( DWORD nMtIndex );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L168) **field_declaration** `BOOL IsCollision ( const D3DXVECTOR3 &vPoint1, const D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vDetectPos, DWORD &dwDetectFace );`
- [L169–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L169-L170) **field_declaration** `BOOL GetClosedPoint ( const D3DXVECTOR3 &vPoint1, const D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vDetectPos, DWORD &dwDetectIndex, D3DXVECTOR3& vCLOSED_POINT, D3DXVECTOR3& vCLOSED_NORMAL );`
- [L171–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L171-L172) **field_declaration** `BOOL GetClosedPoint2 ( const D3DXVECTOR3 &vPoint1, const D3DXVECTOR3 &vPoint2, D3DXVECTOR3 &vDetectPos, DWORD &dwDetectIndex, D3DXVECTOR3& vCLOSED_POINT, D3DXVECTOR3& vCLOSED_NORMAL );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L173) **field_declaration** `HRESULT GetVertexInfluences ( const DWORD dwIndex, SVERTEXINFLU *pVertInflu );`
- [L174–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L174-L175) **field_declaration** `HRESULT CalculateVertexInfluences( SVERTEXINFLU *pVertInflu, D3DXVECTOR3 &vVecOutput, D3DXVECTOR3 &vNorOutput, LPD3DXMATRIX pBoneMatrice, BOOL bIdentity );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L176) **field_declaration** `HRESULT CalculateBoundingBox ( LPDIRECT3DDEVICEQ pd3dDevice, LPD3DXMATRIX pBoneMatrices, D3DXVECTOR3 &vMax, D3DXVECTOR3 &vMin );`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L182) **field_declaration** `HRESULT UpdateSkinnedMesh( PBYTE pbData, DWORD dwFVF, LPD3DXMATRIX pBoneMatrices );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L185) **field_declaration** `void GenerateSkinnedMeshNON( IDirect3DDevice9 *pd3dDevice );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L188) **field_declaration** `void CreateLOD_SMeshNON( IDirect3DDevice9* pd3dDevice, LPD3DXMESH pMesh, DWORD* pAdjacencySRC, LPD3DXMESH& pLOD_HIGH, LPD3DXMESH& pLOD_LOW );`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L191) **field_declaration** `void SaveNORMAL( CSerialFile& SFile );`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L192) **field_declaration** `void LoadNORMAL( LPDIRECT3DDEVICEQ pd3dDevice, CSerialFile& SFile );`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L195) **type_definition** `typedef SMeshContainer* PSMESHCONTAINER;`

## Conditional compilation and directives
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L72) `#define COL_ERR (-1)`

## Function list
- [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L24-L29) `DXMATERIALEX () : dwFlags(NULL), m_dwTexID(0), pTexture(NULL)` → [`DXMATERIALEX`](../../../symbols/f4.md#sym-f49ba53d24895ef743f25bfcc64bb9a9d9af80c6)
- [L142–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L142-L151) `SMeshContainer () : szBoneName(NULL), dwNumBoneMatrix(0), pGlobalNext(NULL), m_pVB_DATA(NULL), m_dwFVF(0L), m_dwVertexNUM(0), m_pSlimMesh(NULL)` → [`SMeshContainer`](../../../symbols/ee.md#sym-eebf96aa1705b348b490fdb2f4f0360ff7f9626c)
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L179) `DWORD GetNumMaterials ()` → [`GetNumMaterials`](../../../symbols/7c.md#sym-7c7d35488c8b4feb0abc99f9a14d7b6b8be92cb9)

### DXMATERIALEX — [L24–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L24-L29)

`DXMATERIALEX () : dwFlags(NULL), m_dwTexID(0), pTexture(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### SMeshContainer — [L142–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L142-L151)

`SMeshContainer () : szBoneName(NULL), dwNumBoneMatrix(0), pGlobalNext(NULL), m_pVB_DATA(NULL), m_dwFVF(0L), m_dwVertexNUM(0), m_pSlimMesh(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetNumMaterials — [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L179)

`DWORD GetNumMaterials ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L179) **return_statement** `return NumMaterials;`

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L16) `FLAG_ALPHA_HARD = 0x0001,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L17) `FLAG_ALPHA_SOFT = 0x0002,`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L77) `enum { MAX_BONE = 6, };`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L97) `enum { MAX_BONE = 6, };`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L115) `DXMATERIALEX* pMaterialEx;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L124) `char* szBoneName;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L126) `D3DXMATRIX** ppBoneMatrixPtrs;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L127) `D3DXMATRIX* pBoneOffsetMatrices;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L133) `BYTE* m_pVB_DATA;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L137) `DxSkinVB_ATT* m_pSlimMesh;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L139) `SMeshContainer *pGlobalNext;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L156) `HRESULT GenerateSkinnedMesh ( IDirect3DDevice9 *pd3dDevice, bool &bUseSoftwareVP );`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L160) `LPDIRECT3DTEXTUREQ SetMaterial ( LPDIRECT3DDEVICEQ pd3dDevice, DWORD nIndex, BOOL& bZBiasChange, SMATERIAL_PIECE *pmtrlPiece=NULL, DXMATERIAL_CHAR_EFF* pmtrlSpecular=NULL );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L173) `HRESULT GetVertexInfluences ( const DWORD dwIndex, SVERTEXINFLU *pVertInflu );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L174) `HRESULT CalculateVertexInfluences( SVERTEXINFLU *pVertInflu, D3DXVECTOR3 &vVecOutput, D3DXVECTOR3 &vNorOutput, LPD3DXMATRIX pBoneMatrice,`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L185) `void GenerateSkinnedMeshNON( IDirect3DDevice9 *pd3dDevice );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L188) `void CreateLOD_SMeshNON( IDirect3DDevice9* pd3dDevice, LPD3DXMESH pMesh, DWORD* pAdjacencySRC, LPD3DXMESH& pLOD_HIGH, LPD3DXMESH& pLOD_LOW );`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinMeshContainer9.h#L195) `typedef SMeshContainer* PSMESHCONTAINER;`
