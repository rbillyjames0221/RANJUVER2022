# RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h

Source: [RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h)

- Encoding: `cp949`; lines: 275
- Parsed function definitions: 25; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L7) `list` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L3) **struct_specifier** `SKINEFFDATA`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L4) **class_specifier** `DxEffKeep`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L5) **class_specifier** `basestream`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L6) **class_specifier** `CSerialFile`
- [L10–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L10-L15) **enum_specifier** `EFFKEEP_TYPES`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L12) **enumerator** `EFFKT_CT_EDGE = 0`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L13) **enumerator** `EFFKT_CT_SHADE = 1`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L14) **enumerator** `EFFKT_CT_COLOR = 2`
- [L17–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L17-L21) **struct_specifier** `KEEP_COLORARGB`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L19) **field_declaration** `DWORD dwColor;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L20) **field_declaration** `WORD wA, wR, wG, wB;`
- [L23–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L23-L25) **struct_specifier** `EFFKEEP_PROPERTY`
- [L33–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L33-L88) **class_specifier** `DxEffKeepData`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L36) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L39) **field_declaration** `virtual DWORD GetTypeID () = 0;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L40) **field_declaration** `virtual DWORD GetFlag () = 0;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L41) **field_declaration** `virtual const char* GetName () = 0;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L47) **field_declaration** `virtual void SetProperty ( EFFKEEP_PROPERTY *pProperty ) = 0;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L48) **field_declaration** `virtual EFFKEEP_PROPERTY* GetProperty () = 0;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L49) **field_declaration** `virtual void SetEffAniData ( DxEffKeepData* pData );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L52) **field_declaration** `virtual DxEffKeep* NEWOBJ() = 0;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L53) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice ) = 0;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L54) **field_declaration** `virtual HRESULT SaveFile ( CSerialFile &SFile ) = 0;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L57) **field_declaration** `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L61) **field_declaration** `virtual HRESULT DeleteDeviceObjects ();`
- [L93–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L93-L123) **class_specifier** `DxEffKeepDataMain`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L96) **field_declaration** `static DWORD VERSION;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L99) **field_declaration** `std::string m_strFileName;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L102) **type_definition** `typedef std::list<DxEffKeepData*> LIST_EFFKEEPDATA;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L103) **type_definition** `typedef LIST_EFFKEEPDATA::iterator LIST_EFFKEEPDATA_ITER;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L105) **field_declaration** `LIST_EFFKEEPDATA m_listEffKeepData;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L107) **field_declaration** `void Insert( DxEffKeepData* pEff );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L108) **field_declaration** `void Delete( DxEffKeepData* pEff );`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L109) **field_declaration** `void CleanUp();`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L113) **field_declaration** `void Save( const TCHAR* pName );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L114) **field_declaration** `void Load( const TCHAR* pName, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L117) **field_declaration** `void Save( CSerialFile &SFile );`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L118) **field_declaration** `void Load( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L121) **declaration** `DxEffKeepDataMain();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L122) **declaration** `~DxEffKeepDataMain();`
- [L128–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L128-L189) **class_specifier** `DxEffKeep`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L133) **enumerator** `RF_DIE = 0x0010`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L137) **field_declaration** `DWORD m_dwRunFlag;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L138) **field_declaration** `DWORD m_dwFlag;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L139) **field_declaration** `std::string m_strFileName;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L141) **field_declaration** `float m_fAge;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L160) **field_declaration** `virtual HRESULT FrameMove( float fElapsedTime, SKINEFFDATA& sSKINEFFDATA ) = 0;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L161) **field_declaration** `virtual HRESULT Render( const LPDIRECT3DDEVICEQ pd3dDevice ) = 0;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L187) **declaration** `DxEffKeep(void);`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L188) **declaration** `virtual ~DxEffKeep(void);`
- [L194–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L194-L213) **class_specifier** `DxEffKeepMain`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L197) **field_declaration** `std::string m_strFileName;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L200) **type_definition** `typedef std::list<DxEffKeep*> LIST_EFFKEEP;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L201) **type_definition** `typedef LIST_EFFKEEP::iterator LIST_EFFKEEP_ITER;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L203) **field_declaration** `LIST_EFFKEEP m_listEffKeep;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L205) **field_declaration** `void FrameMove( float fElapsedTime, SKINEFFDATA& sSKINEFFDATA );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L206) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L208) **field_declaration** `void Convert( DxEffKeepDataMain* pEff );`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L211) **declaration** `DxEffKeepMain(void);`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L212) **declaration** `~DxEffKeepMain(void);`
- [L218–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L218-L236) **struct_specifier** `DxEffKeepType`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L220) **field_declaration** `DWORD TYPEID;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L221) **field_declaration** `char NAME[MAX_PATH];`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L223) **field_declaration** `DxEffKeepType *pNext;`
- [L241–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L241-L275) **class_specifier** `DxEffKeepMan`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L244) **field_declaration** `void RegistType ( const DWORD TypeID, const char *Name );`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L247) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L250) **field_declaration** `DxEffKeepType* m_pEffectTypeList;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L256) **field_declaration** `DxEffKeepData* CreateEffInstance ( DWORD TypeID );`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L257) **field_declaration** `DxEffKeepData* CreateEffect ( DWORD TypeID, EFFKEEP_PROPERTY* pProp );`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L262) **field_declaration** `HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L263) **field_declaration** `HRESULT RestoreDeviceObjects ();`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L264) **field_declaration** `HRESULT InvalidateDeviceObjects ();`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L265) **field_declaration** `HRESULT DeleteDeviceObjects();`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L268) **declaration** `DxEffKeepMan ();`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L271) **declaration** `~DxEffKeepMan ();`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L274) **field_declaration** `static DxEffKeepMan& GetInstance();`

## Function list
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L44) `virtual BOOL CheckEff( DWORD dwCurKeyTime, int nPrevFrame )` → [`CheckEff`](../../../../symbols/19.md#sym-19c8eaf1816c4077b21aa99619c0d057418bafff)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L58) `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L60) `virtual HRESULT InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L64–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L64-L69) `virtual HRESULT Create(LPDIRECT3DDEVICEQ pd3dDevice)` → [`Create`](../../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L71–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L71-L76) `virtual HRESULT CleanUp ()` → [`CleanUp`](../../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L79-L82) `DxEffKeepData() : m_pd3dDevice (NULL)` → [`DxEffKeepData`](../../../../symbols/ab.md#sym-abc845d385dfc5f0a9841e68628754000da9f3dd)
- [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L84-L87) `~DxEffKeepData()` → [`~DxEffKeepData`](../../../../symbols/04.md#sym-04ec0605b4a413b1ebae6f46b5c44b27d5a0ca5a)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L144) `void SetEnd ()` → [`SetEnd`](../../../../symbols/1a.md#sym-1abfbdf876cc67cd22ea43dde46408ed4f9b0370)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L145) `void SetFileName ( std::string strFileName )` → [`SetFileName`](../../../../symbols/d4.md#sym-d420243f2d858cb0cad98d43d71bf0bee50ba63c)
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L146) `std::string GetFileName ()` → [`GetFileName`](../../../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f)
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L149) `BOOL IsEnd ()` → [`IsEnd`](../../../../symbols/69.md#sym-69448dc528c65c2fbbaef0f433b3d921299605ab)
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L152) `virtual HRESULT OneTimeSceneInit ()` → [`OneTimeSceneInit`](../../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb)
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L153) `virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`InitDeviceObjects`](../../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757)
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L154) `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreDeviceObjects`](../../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48)
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L155) `virtual HRESULT InvalidateDeviceObjects ()` → [`InvalidateDeviceObjects`](../../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb)
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L156) `virtual HRESULT DeleteDeviceObjects ()` → [`DeleteDeviceObjects`](../../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3)
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L157) `virtual HRESULT FinalCleanup ()` → [`FinalCleanup`](../../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003)
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L164) `virtual HRESULT SettingState ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`SettingState`](../../../../symbols/d9.md#sym-d9f450dd4b26a1b20d17d3f148835d4ace6c88f5)
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L165) `virtual HRESULT RestoreState ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`RestoreState`](../../../../symbols/8d.md#sym-8dd840f8b668f818100c27f8c7659fbf6701ff15)
- [L168–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L168-L175) `HRESULT Create ( LPDIRECT3DDEVICEQ pd3dDevice )` → [`Create`](../../../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L177–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L177-L184) `HRESULT CleanUp ()` → [`CleanUp`](../../../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059)
- [L225–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L225-L230) `DxEffKeepType() : TYPEID(0xffffffff), pNext(NULL)` → [`DxEffKeepType`](../../../../symbols/3e.md#sym-3e450a3240b169cb96af8e23e6c22c849aa2e1c8)
- [L232–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L232-L235) `~DxEffKeepType ()` → [`~DxEffKeepType`](../../../../symbols/24.md#sym-242728e62ba93db3e208d853169622338721d591)
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L253) `DxEffKeepType* GetEffectList ()` → [`GetEffectList`](../../../../symbols/ca.md#sym-ca56b849520e6b534bbab2e5b49b326c95e45545)
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L259) `LPDIRECT3DDEVICEQ GetDirect3DDevice ()` → [`GetDirect3DDevice`](../../../../symbols/42.md#sym-42fe91414400b095afc89c075fdea8bef68bf4e5)

### CheckEff — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L44)

`virtual BOOL CheckEff( DWORD dwCurKeyTime, int nPrevFrame )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L44) **return_statement** `return FALSE;`

### RestoreDeviceObjects — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L58)

`virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L58) **return_statement** `return S_OK;`

### InvalidateDeviceObjects — [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L60)

`virtual HRESULT InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L60) **return_statement** `return S_OK;`

### Create — [L64–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L64-L69)

`virtual HRESULT Create(LPDIRECT3DDEVICEQ pd3dDevice)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L66) **call_expression** `FAILED(InitDeviceObjects(pd3dDevice))`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L66) **call_expression** `InitDeviceObjects(pd3dDevice)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L66) **if_statement** `if ( FAILED(InitDeviceObjects(pd3dDevice)) )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L66) **return_statement** `return E_FAIL;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L67) **call_expression** `FAILED(RestoreDeviceObjects(pd3dDevice))`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L67) **call_expression** `RestoreDeviceObjects(pd3dDevice)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L67) **if_statement** `if ( FAILED(RestoreDeviceObjects(pd3dDevice)) )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L67) **return_statement** `return E_FAIL;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L68) **return_statement** `return S_OK;`

### CleanUp — [L71–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L71-L76)

`virtual HRESULT CleanUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L73) **call_expression** `InvalidateDeviceObjects()`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L74) **call_expression** `DeleteDeviceObjects()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L75) **return_statement** `return S_OK;`

### DxEffKeepData — [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L79-L82)

`DxEffKeepData() : m_pd3dDevice (NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### ~DxEffKeepData — [L84–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L84-L87)

`~DxEffKeepData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L86) **assignment_expression** `m_pd3dDevice = NULL`

### SetEnd — [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L144)

`void SetEnd ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L144) **assignment_expression** `m_dwRunFlag \|= RF_DIE`

### SetFileName — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L145)

`void SetFileName ( std::string strFileName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L145) **assignment_expression** `m_strFileName = strFileName`

### GetFileName — [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L146)

`std::string GetFileName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L146) **return_statement** `return m_strFileName;`

### IsEnd — [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L149)

`BOOL IsEnd ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L149) **binary_expression** `m_dwRunFlag&RF_DIE`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L149) **return_statement** `return (m_dwRunFlag&RF_DIE);`

### OneTimeSceneInit — [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L152)

`virtual HRESULT OneTimeSceneInit ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L152) **return_statement** `return S_OK;`

### InitDeviceObjects — [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L153)

`virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L153) **return_statement** `return S_OK;`

### RestoreDeviceObjects — [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L154)

`virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L154) **return_statement** `return S_OK;`

### InvalidateDeviceObjects — [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L155)

`virtual HRESULT InvalidateDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L155) **return_statement** `return S_OK;`

### DeleteDeviceObjects — [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L156)

`virtual HRESULT DeleteDeviceObjects ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L156) **return_statement** `return S_OK;`

### FinalCleanup — [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L157)

`virtual HRESULT FinalCleanup ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L157) **return_statement** `return S_OK;`

### SettingState — [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L164)

`virtual HRESULT SettingState ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L164) **return_statement** `return S_OK;`

### RestoreState — [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L165)

`virtual HRESULT RestoreState ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L165) **return_statement** `return S_OK;`

### Create — [L168–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L168-L175)

`HRESULT Create ( LPDIRECT3DDEVICEQ pd3dDevice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L170) **call_expression** `FAILED(OneTimeSceneInit())`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L170) **call_expression** `OneTimeSceneInit()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L170) **if_statement** `if ( FAILED(OneTimeSceneInit()) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L170) **return_statement** `return E_FAIL;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L171) **call_expression** `FAILED(InitDeviceObjects(pd3dDevice))`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L171) **call_expression** `InitDeviceObjects(pd3dDevice)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L171) **if_statement** `if ( FAILED(InitDeviceObjects(pd3dDevice)) )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L171) **return_statement** `return E_FAIL;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L172) **call_expression** `FAILED(RestoreDeviceObjects(pd3dDevice))`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L172) **call_expression** `RestoreDeviceObjects(pd3dDevice)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L172) **if_statement** `if ( FAILED(RestoreDeviceObjects(pd3dDevice)) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L172) **return_statement** `return E_FAIL;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L174) **return_statement** `return S_OK;`

### CleanUp — [L177–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L177-L184)

`HRESULT CleanUp ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L179) **call_expression** `InvalidateDeviceObjects()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L180) **call_expression** `DeleteDeviceObjects()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L181) **call_expression** `FinalCleanup()`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L183) **return_statement** `return S_OK;`

### DxEffKeepType — [L225–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L225-L230)

`DxEffKeepType() : TYPEID(0xffffffff), pNext(NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L229) **binary_expression** `sizeof(char)*MAX_PATH`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L229) **call_expression** `memset( NAME, 0, sizeof(char)*MAX_PATH )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L229) **sizeof_expression** `sizeof(char)`

### ~DxEffKeepType — [L232–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L232-L235)

`~DxEffKeepType ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L234) **call_expression** `SAFE_DELETE(pNext)`

### GetEffectList — [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L253)

`DxEffKeepType* GetEffectList ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L253) **return_statement** `return m_pEffectTypeList;`

### GetDirect3DDevice — [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L259)

`LPDIRECT3DDEVICEQ GetDirect3DDevice ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L259) **return_statement** `return m_pd3dDevice;`

## Call-name cross-reference candidates
- [`DeleteDeviceObjects`](../../../../symbols/e9.md#sym-e94ea220dd9455ecf75a8a74c8ac5bdaf00d5db3): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L74), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L180)
- [`FAILED`](../../../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L67), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L170), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L171), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L172)
- [`FinalCleanup`](../../../../symbols/a7.md#sym-a70186f56dd80771bc3b0d935330ea616b994003): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L181)
- [`InitDeviceObjects`](../../../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L66), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L171)
- [`InvalidateDeviceObjects`](../../../../symbols/70.md#sym-704074c5f6f277fb85cf1eb17c7c7ba076a039eb): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L73), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L179)
- [`OneTimeSceneInit`](../../../../symbols/f1.md#sym-f1c926dcf91ad3760c0bd2ee90dbcf7dbc0aafbb): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L170)
- [`RestoreDeviceObjects`](../../../../symbols/0c.md#sym-0cbe0b11e58d5adc58dac616a2570e776fb03c48): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L67), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L172)
- [`SAFE_DELETE`](../../../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L234)
- [`memset`](../../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L229)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L12) `EFFKT_CT_EDGE = 0,`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L13) `EFFKT_CT_SHADE = 1,`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L14) `EFFKT_CT_COLOR = 2,`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L39) `virtual DWORD GetTypeID () = 0;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L40) `virtual DWORD GetFlag () = 0;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L41) `virtual const char* GetName () = 0;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L47) `virtual void SetProperty ( EFFKEEP_PROPERTY *pProperty ) = 0;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L48) `virtual EFFKEEP_PROPERTY* GetProperty () = 0;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L49) `virtual void SetEffAniData ( DxEffKeepData* pData );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L52) `virtual DxEffKeep* NEWOBJ() = 0;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L53) `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice ) = 0;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L54) `virtual HRESULT SaveFile ( CSerialFile &SFile ) = 0;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L102) `typedef std::list<DxEffKeepData*> LIST_EFFKEEPDATA;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L107) `void Insert( DxEffKeepData* pEff );`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L108) `void Delete( DxEffKeepData* pEff );`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L113) `void Save( const TCHAR* pName );`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L114) `void Load( const TCHAR* pName, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L133) `RF_DIE = 0x0010,`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L160) `virtual HRESULT FrameMove( float fElapsedTime, SKINEFFDATA& sSKINEFFDATA ) = 0;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L161) `virtual HRESULT Render( const LPDIRECT3DDEVICEQ pd3dDevice ) = 0;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L200) `typedef std::list<DxEffKeep*> LIST_EFFKEEP;`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L208) `void Convert( DxEffKeepDataMain* pEff );`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L223) `DxEffKeepType *pNext;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L244) `void RegistType ( const DWORD TypeID, const char *Name );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L250) `DxEffKeepType* m_pEffectTypeList;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L256) `DxEffKeepData* CreateEffInstance ( DWORD TypeID );`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/EffKeep/DxEffKeep.h#L257) `DxEffKeepData* CreateEffect ( DWORD TypeID, EFFKEEP_PROPERTY* pProp );`
