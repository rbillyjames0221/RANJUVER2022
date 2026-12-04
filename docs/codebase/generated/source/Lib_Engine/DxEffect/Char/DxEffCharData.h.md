# RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h

Source: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)

- Encoding: `utf-8-sig`; lines: 179
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L2) `list` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L4) `map` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L5) `string` — external/unresolved
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L6) `bytestream.h` — basename-candidate: [RanSource/Lib_Engine/Common/ByteStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/ByteStream.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L8) `SerialFile.h` — basename-candidate: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L9) `DxEffChar.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Char/DxEffChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffChar.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L10) `DxSkinChar.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinChar.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L11) `DxAttBone.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxAttBone.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBone.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L14) `DxAttBoneData.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxAttBoneData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneData.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L15) `DxAttBoneRender.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxAttBoneRender.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAttBoneRender.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L16) `DxVehicle.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxVehicle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicle.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L19) `DxVehicleData.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxVehicleData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxVehicleData.h)

## Types, fields, declarations, enumerators and macros
- [L21–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L21-L65) **class_specifier** `DxEffCharData`
- [L24–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L24-L31) **struct_specifier** `SEFFDATA`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L26) **field_declaration** `CByteStream m_byteStream;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L34) **type_definition** `typedef std::list<SEFFDATA*> EFFDATALIST;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L35) **type_definition** `typedef std::list<SEFFDATA*>::iterator EFFDATALIST_ITER;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L38) **field_declaration** `std::string m_strFileName;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L39) **field_declaration** `EMPIECECHAR m_emPieceType;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L40) **field_declaration** `EFFDATALIST m_listEffData;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L47) **field_declaration** `BOOL SetPart ( DxCharPart *pCharPart, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L48) **field_declaration** `BOOL SetPiece ( DxSkinPiece *pSkinPiece, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L51) **field_declaration** `void ConvertTPoint( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L52) **field_declaration** `BOOL Import ( EMPIECECHAR _emType, GLEFFCHAR_VEC &vecEFFECT );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L53) **field_declaration** `void CleanUp ();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L56) **field_declaration** `BOOL LoadFile ( basestream &SFile );`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L57) **field_declaration** `BOOL SaveFile ( CSerialFile &SFile );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L59) **field_declaration** `BOOL LoadFile ( const char* szFile );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L60) **field_declaration** `BOOL SaveFile ( const char* szFile );`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L63) **declaration** `DxEffCharData(void);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L64) **declaration** `~DxEffCharData(void);`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L66) **type_definition** `typedef DxEffCharData* PEFFCHARDATA;`
- [L73–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L73-L112) **class_specifier** `DxEffCharDataArray`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L76) **field_declaration** `std::string m_strFileName;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L77) **field_declaration** `PEFFCHARDATA m_pEffCharDataArray[PIECE_SIZE];`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L80) **field_declaration** `BOOL SetSkinPart ( PDXCHARPART pCharPart, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L81) **field_declaration** `BOOL SetSkinChar ( DxSkinChar *pSkinChar, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L82) **field_declaration** `BOOL SetSkinCharData ( DxSkinCharData *pSkinCharData, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L85) **field_declaration** `BOOL SetAttBone( DxAttBone *pAttBone, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L86) **field_declaration** `BOOL SetAttBone( DxAttBoneRender *pAttBone, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L87) **field_declaration** `BOOL SetAttBoneData ( DxAttBoneData *pAttBoneData, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L90) **field_declaration** `BOOL SetVehicle( DxVehicle *pVehicle, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L91) **field_declaration** `BOOL SetVehicleData ( DxVehicleData *pVehicleData, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L94) **field_declaration** `void ConvertTPoint( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L95) **field_declaration** `BOOL Import ( DxSkinCharData *pSkinCharData );`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L96) **field_declaration** `void CleanUp ();`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L99) **field_declaration** `BOOL LoadFile ( const char* szFile );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L100) **field_declaration** `BOOL SaveFile ( const char* szFile );`
- [L118–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L118-L177) **class_specifier** `DxEffcharDataMan`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L121) **field_declaration** `std::string m_strPath;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L122) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L129) **type_definition** `typedef std::map<std::string,DxEffCharData*> EFFDATA_MAP;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L130) **type_definition** `typedef std::map<std::string,DxEffCharData*>::iterator EFFDATA_MAP_ITER;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L132) **type_definition** `typedef std::map<std::string,DxEffCharDataArray*> EFFDATA_ARRAYMAP;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L133) **type_definition** `typedef std::map<std::string,DxEffCharDataArray*>::iterator EFFDATA_ARRAYMAP_ITER;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L136) **field_declaration** `EFFDATA_MAP m_mapEffData;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L137) **field_declaration** `EFFDATA_ARRAYMAP m_mapEffDataArray;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L140) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L143) **field_declaration** `BOOL PutEffect ( DxCharPart *pCharPart, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L144) **field_declaration** `BOOL PutEffect ( DxSkinChar *pSkinChar, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L145) **field_declaration** `BOOL PutPassiveEffect ( DxSkinChar *pSkinChar, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L146) **field_declaration** `void OutEffect ( DxSkinChar *pSkinChar, std::string strEffFile );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L149) **field_declaration** `BOOL PutEffect ( DxAttBone *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L150) **field_declaration** `BOOL PutPassiveEffect ( DxAttBone *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L151) **field_declaration** `void OutEffect ( DxAttBone *pAttBone, std::string strEffFile );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L153) **field_declaration** `BOOL PutEffect ( DxAttBoneRender *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L154) **field_declaration** `BOOL PutPassiveEffect ( DxAttBoneRender *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L155) **field_declaration** `void OutEffect ( DxAttBoneRender *pAttBone, std::string strEffFile );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L158) **field_declaration** `BOOL PutEffect ( DxVehicle *pVehicle, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L159) **field_declaration** `BOOL PutPassiveEffect ( DxVehicle *pVehicle, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L160) **field_declaration** `void OutEffect ( DxVehicle *pVehicle, std::string strEffFile );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L162) **field_declaration** `void CleanUp ();`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L176) **field_declaration** `static DxEffcharDataMan& GetInstance();`

## Function list
- [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L28-L30) `SEFFDATA ()` → [`SEFFDATA`](../../../../symbols/92.md#sym-92fae842a5b3464070e3b050f8db7fe7c7dde971)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L43) `EMPIECECHAR GetPieceType ()` → [`GetPieceType`](../../../../symbols/c3.md#sym-c38991539fc7def076ba5995ee5b53c7b72d07ba)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L44) `void SetFileName ( std::string strFileName )` → [`SetFileName`](../../../../symbols/d4.md#sym-d420243f2d858cb0cad98d43d71bf0bee50ba63c)
- [L103–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L103-L106) `DxEffCharDataArray(void)` → [`DxEffCharDataArray`](../../../../symbols/67.md#sym-6714bcb37041da30c5c068e5e421b21043004477)
- [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L108-L111) `~DxEffCharDataArray(void)` → [`~DxEffCharDataArray`](../../../../symbols/62.md#sym-62d6e79428409e1716908b207663d59a403f9c8f)
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L125) `void SetPath ( char *szPath )` → [`SetPath`](../../../../symbols/d2.md#sym-d20669fa98c1461938f67711d64837d1b2f025d8)
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L126) `const char* GetPath ()` → [`GetPath`](../../../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040)
- [L165–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L165-L167) `DxEffcharDataMan ()` → [`DxEffcharDataMan`](../../../../symbols/25.md#sym-2529bf29fa05a3854a1b1875d493147dfefeaf6c)
- [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L170-L173) `~DxEffcharDataMan ()` → [`~DxEffcharDataMan`](../../../../symbols/8c.md#sym-8c953401a209843e6fd2d7152d9a3130d4933e8d)

### SEFFDATA — [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L28-L30)

`SEFFDATA ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### GetPieceType — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L43)

`EMPIECECHAR GetPieceType ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L43) **return_statement** `return m_emPieceType;`

### SetFileName — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L44)

`void SetFileName ( std::string strFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L44) **assignment_expression** `m_strFileName = strFileName`

### DxEffCharDataArray — [L103–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L103-L106)

`DxEffCharDataArray(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L105) **binary_expression** `sizeof(PEFFCHARDATA)*PIECE_SIZE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L105) **call_expression** `memset ( m_pEffCharDataArray, 0x00, sizeof(PEFFCHARDATA)*PIECE_SIZE )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L105) **sizeof_expression** `sizeof(PEFFCHARDATA)`

### ~DxEffCharDataArray — [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L108-L111)

`~DxEffCharDataArray(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L110) **call_expression** `CleanUp ()`

### SetPath — [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L125)

`void SetPath ( char *szPath )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L125) **assignment_expression** `m_strPath = szPath`

### GetPath — [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L126)

`const char* GetPath ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L126) **call_expression** `m_strPath.c_str()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L126) **return_statement** `return m_strPath.c_str();`

### DxEffcharDataMan — [L165–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L165-L167)

`DxEffcharDataMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DxEffcharDataMan — [L170–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L170-L173)

`~DxEffcharDataMan ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L172) **call_expression** `CleanUp ()`

## Call-name cross-reference candidates
- [`CleanUp`](../../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L110), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L172)
- [`c_str`](../../../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L126)
- [`memset`](../../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L105)

## Lexical fallback (review macro or parser coverage)
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L34) `typedef std::list<SEFFDATA*> EFFDATALIST;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L35) `typedef std::list<SEFFDATA*>::iterator EFFDATALIST_ITER;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L47) `BOOL SetPart ( DxCharPart *pCharPart, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L48) `BOOL SetPiece ( DxSkinPiece *pSkinPiece, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L59) `BOOL LoadFile ( const char* szFile );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L60) `BOOL SaveFile ( const char* szFile );`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L66) `typedef DxEffCharData* PEFFCHARDATA;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L80) `BOOL SetSkinPart ( PDXCHARPART pCharPart, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L81) `BOOL SetSkinChar ( DxSkinChar *pSkinChar, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L82) `BOOL SetSkinCharData ( DxSkinCharData *pSkinCharData, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L85) `BOOL SetAttBone( DxAttBone *pAttBone, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L86) `BOOL SetAttBone( DxAttBoneRender *pAttBone, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L87) `BOOL SetAttBoneData ( DxAttBoneData *pAttBoneData, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L90) `BOOL SetVehicle( DxVehicle *pVehicle, LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 *pDir=NULL, float fTarDir=0.0f );`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L91) `BOOL SetVehicleData ( DxVehicleData *pVehicleData, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L95) `BOOL Import ( DxSkinCharData *pSkinCharData );`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L99) `BOOL LoadFile ( const char* szFile );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L100) `BOOL SaveFile ( const char* szFile );`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L129) `typedef std::map<std::string,DxEffCharData*> EFFDATA_MAP;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L130) `typedef std::map<std::string,DxEffCharData*>::iterator EFFDATA_MAP_ITER;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L132) `typedef std::map<std::string,DxEffCharDataArray*> EFFDATA_ARRAYMAP;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L133) `typedef std::map<std::string,DxEffCharDataArray*>::iterator EFFDATA_ARRAYMAP_ITER;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L143) `BOOL PutEffect ( DxCharPart *pCharPart, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L144) `BOOL PutEffect ( DxSkinChar *pSkinChar, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L145) `BOOL PutPassiveEffect ( DxSkinChar *pSkinChar, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L146) `void OutEffect ( DxSkinChar *pSkinChar, std::string strEffFile );`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L149) `BOOL PutEffect ( DxAttBone *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L150) `BOOL PutPassiveEffect ( DxAttBone *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L151) `void OutEffect ( DxAttBone *pAttBone, std::string strEffFile );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L153) `BOOL PutEffect ( DxAttBoneRender *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L154) `BOOL PutPassiveEffect ( DxAttBoneRender *pAttBone, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L155) `void OutEffect ( DxAttBoneRender *pAttBone, std::string strEffFile );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L158) `BOOL PutEffect ( DxVehicle *pVehicle, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L159) `BOOL PutPassiveEffect ( DxVehicle *pVehicle, const char* szEffFile, D3DXVECTOR3 *pDir, float fTarDir=0.0f );`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h#L160) `void OutEffect ( DxVehicle *pVehicle, std::string strEffFile );`
