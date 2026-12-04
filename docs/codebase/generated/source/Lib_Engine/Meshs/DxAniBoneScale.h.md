# RanSource/Lib_Engine/Meshs/DxAniBoneScale.h

Source: [RanSource/Lib_Engine/Meshs/DxAniBoneScale.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h)

- Encoding: `utf-8-sig`; lines: 60
- Parsed function definitions: 0; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L2) `map` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L4) `./DxBoneCollector.h` — relative-exact: [RanSource/Lib_Engine/Meshs/DxBoneCollector.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxBoneCollector.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L5) `../Common/SerialFile.h` — relative-exact: [RanSource/Lib_Engine/Common/SerialFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/SerialFile.h)

## Types, fields, declarations, enumerators and macros
- [L10–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L10-L27) **struct_specifier** `DxAniScaleMAIN`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L12) **type_definition** `typedef std::map<DWORD,float> MAP_ANISCALEDATA;`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L13) **type_definition** `typedef MAP_ANISCALEDATA::iterator MAP_ANISCALEDATA_ITER;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L15) **field_declaration** `MAP_ANISCALEDATA m_mapAniScaleData;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L17) **field_declaration** `void UpdateBoneScale( DxBoneTrans* pBoneTrans, float fWeight, BOOL bFirst, float fTime, float fSTime, float fETime, float UnitTime );`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L19) **field_declaration** `void InsertData( DWORD dwKey, float fScale );`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L20) **field_declaration** `void ModifyData( int nIndex, float fScale );`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L21) **field_declaration** `void DeleteData( int nIndex );`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L23) **field_declaration** `void Save( CSerialFile& SFile );`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L24) **field_declaration** `void Load( basestream& SFile );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L26) **field_declaration** `DxAniScaleMAIN& operator = ( DxAniScaleMAIN &value );`
- [L32–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L32-L60) **class_specifier** `DxAniScale`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L35) **type_definition** `typedef std::map<TSTRING,DxAniScaleMAIN*> MAP_ANISCALEMAIN;`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L36) **type_definition** `typedef MAP_ANISCALEMAIN::iterator MAP_ANISCALEMAIN_ITER;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L38) **field_declaration** `MAP_ANISCALEMAIN m_mapAniScaleMain;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L41) **field_declaration** `void UpdateBoneScale( DxSkeleton* pSkeleton, float fWeight, BOOL bFirst, float fTime, float fSTime, float fETime, float UnitTime );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L44) **field_declaration** `void InsertAniScale( const TCHAR* pName );`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L45) **field_declaration** `void DeleteAniScale( int nIndex );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L47) **field_declaration** `DxAniScaleMAIN* GetAniScaleMAIN( int nIndex );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L50) **field_declaration** `void CleanUp();`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L52) **field_declaration** `void Save( CSerialFile& SFile );`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L53) **field_declaration** `void Load( basestream& SFile );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L55) **field_declaration** `DxAniScale& operator = ( DxAniScale &value );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L58) **declaration** `DxAniScale();`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L59) **declaration** `~DxAniScale();`

## Lexical fallback (review macro or parser coverage)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L17) `void UpdateBoneScale( DxBoneTrans* pBoneTrans, float fWeight, BOOL bFirst, float fTime, float fSTime, float fETime, float UnitTime );`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L26) `DxAniScaleMAIN& operator = ( DxAniScaleMAIN &value );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L35) `typedef std::map<TSTRING,DxAniScaleMAIN*> MAP_ANISCALEMAIN;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L41) `void UpdateBoneScale( DxSkeleton* pSkeleton, float fWeight, BOOL bFirst, float fTime, float fSTime, float fETime, float UnitTime );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L44) `void InsertAniScale( const TCHAR* pName );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L47) `DxAniScaleMAIN* GetAniScaleMAIN( int nIndex );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxAniBoneScale.h#L55) `DxAniScale& operator = ( DxAniScale &value );`
