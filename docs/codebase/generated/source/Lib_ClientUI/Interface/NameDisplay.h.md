# RanSource/Lib_ClientUI/Interface/NameDisplay.h

Source: [RanSource/Lib_ClientUI/Interface/NameDisplay.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h)

- Encoding: `cp949`; lines: 95
- Parsed function definitions: 15; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L2) `../Lib_Engine/GUInterface/UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L4) `glcrowrenlist.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowRenList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowRenList.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L5) `GLPVPCaptureTheFlagDefine.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLPVPCaptureTheFlagDefine.h)

## Types, fields, declarations, enumerators and macros
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L8) **class_specifier** `CBasicTextBox`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L9) **class_specifier** `CBasicLineBoxEx`
- [L11–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L11-L95) **class_specifier** `CNameDisplay`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L16) **enumerator** `nSCHOOLMARK = 3`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L17) **enumerator** `nPARTYMARK = 5`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L21) **declaration** `CNameDisplay ();`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L22) **declaration** `virtual ~CNameDisplay ();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L25) **field_declaration** `void CreateSubControl ();`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L33-L34) **field_declaration** `void SetName ( const CString& strName, const CString& strBadge, const D3DCOLOR& dwColor, WORD wSchoolMark = NODATA, DISP_PARTY emPartyMark = NODATA, WORD wCaptureTheFlagTeam = CAPTURE_THE_FLAG_TEAM_SIZE );`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L35) **field_declaration** `void SetClubName ( const CString& strName, const D3DCOLOR& dwColor );`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L36) **field_declaration** `void SetPetOwnerName( const CString& strName, const D3DCOLOR& dwColor );`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L41) **field_declaration** `void INITIALIZE();`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L44) **field_declaration** `CUIControl* CreateControl ( const char* szControl, WORD wAlignFlag );`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L47) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L50) **field_declaration** `CBasicTextBox* m_pNameBox;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L52) **field_declaration** `CBasicLineBoxEx* m_pNameLineBox;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L53) **field_declaration** `CBasicLineBoxEx* m_pNameLineBoxCD;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L54) **field_declaration** `UIRECT m_rcNameBox;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L57) **field_declaration** `CUIControl* m_pSchoolMark[nSCHOOLMARK];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L58) **field_declaration** `CUIControl* m_pPartyMark[nPARTYMARK];`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L59) **field_declaration** `CUIControl* m_pClubMark;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L61) **field_declaration** `UIRECT m_rcSchoolMark[nSCHOOLMARK];`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L62) **field_declaration** `UIRECT m_rcPartyMark[nPARTYMARK];`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L65) **field_declaration** `CUIControl* m_pCaptureTheFlagTeamMark[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L66) **field_declaration** `UIRECT m_rcCaptureTheFlagTeamMark[CAPTURE_THE_FLAG_TEAM_SIZE];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L68) **field_declaration** `bool m_bDISP;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L69) **field_declaration** `CROWREN m_sDISP_INFO;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L70) **field_declaration** `bool m_bUsedMemPool;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L71) **field_declaration** `bool m_bClub;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L74) **field_declaration** `bool DIFFERENT ( const CROWREN &sINFO );`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L75) **field_declaration** `void UPDATE ( DWORD _dwCOUNT, D3DXVECTOR3 vPOS );`

## Function list
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L38) `bool IsMemPool()` → [`IsMemPool`](../../../symbols/b9.md#sym-b94bfb6147ac23c4340734b70ab171c2549eb112)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L39) `void SetMemPool()` → [`SetMemPool`](../../../symbols/a4.md#sym-a4ae5387347f52a056c5b9e29ba5f09695a77a7f)
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L76) `void SET_INFO ( CROWREN &sINFO )` → [`SET_INFO`](../../../symbols/03.md#sym-03f3cc7c2d74109e02be75b77de64769c38bf534)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L77) `void SET_DISP ( bool bDISP )` → [`SET_DISP`](../../../symbols/6d.md#sym-6de2be69c140e9512562c7a86ccb5b76c833393a)
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L80) `DWORD GETCOUNT ()` → [`GETCOUNT`](../../../symbols/4e.md#sym-4ea70d4c846efd6552b146656ade07529cce2e38)
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L81) `bool GET_DISP ()` → [`GET_DISP`](../../../symbols/ca.md#sym-ca9f8e0fdf5d3bb2b56ce9af2049c0cc3013dcce)
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L82) `EMCROW GETCROW ()` → [`GETCROW`](../../../symbols/85.md#sym-85025ac0c6cf40f857c0b6226a5aef046746af4b)
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L83) `DWORD GETCTRLID()` → [`GETCTRLID`](../../../symbols/5e.md#sym-5e9050d50c19b688119c9c2c5ff463a71f4fc719)
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L84) `const CROWREN* GET_INFO ()` → [`GET_INFO`](../../../symbols/1d.md#sym-1d0ff782b4e43e0a7fcbc8a055deac8f7d315602)
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L87) `bool GET_HIDENAME()` → [`GET_HIDENAME`](../../../symbols/0f.md#sym-0fe651c3de732a0e4491217d5d4c697191451090)
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L90) `BOOL IsRELAY ()` → [`IsRELAY`](../../../symbols/e3.md#sym-e39a6ee3eb74ff202d2cbd134081f7b0bda959b5)
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L91) `BOOL IsTARGET ()` → [`IsTARGET`](../../../symbols/d7.md#sym-d7d94f12eda9bf65cebb1a40f45e31dd63a34a43)
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L92) `BOOL IsClubTARGET ()` → [`IsClubTARGET`](../../../symbols/bf.md#sym-bf89ddd2438d85ee8ecf3089bcbeaf7db5e80f3c)
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L93) `BOOL IsPMARKET ()` → [`IsPMARKET`](../../../symbols/17.md#sym-17642809cdf2491a6e2bceae2cae81d936447e4d)
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L94) `BOOL IsCDCERTIFY ()` → [`IsCDCERTIFY`](../../../symbols/6f.md#sym-6fc9d69cbb22d6ddc400c4b7ab033968d9a679e8)

### IsMemPool — [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L38)

`bool IsMemPool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L38) **return_statement** `return m_bUsedMemPool;`

### SetMemPool — [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L39)

`void SetMemPool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L39) **assignment_expression** `m_bUsedMemPool = true`

### SET_INFO — [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L76)

`void SET_INFO ( CROWREN &sINFO )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L76) **assignment_expression** `m_sDISP_INFO = sINFO`

### SET_DISP — [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L77)

`void SET_DISP ( bool bDISP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L77) **assignment_expression** `m_bDISP = bDISP`

### GETCOUNT — [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L80)

`DWORD GETCOUNT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L80) **return_statement** `return m_sDISP_INFO.m_dwCOUNT;`

### GET_DISP — [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L81)

`bool GET_DISP ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L81) **return_statement** `return m_bDISP;`

### GETCROW — [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L82)

`EMCROW GETCROW ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L82) **return_statement** `return m_sDISP_INFO.m_emCROW;`

### GETCTRLID — [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L83)

`DWORD GETCTRLID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L83) **return_statement** `return m_sDISP_INFO.m_dwID;`

### GET_INFO — [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L84)

`const CROWREN* GET_INFO ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L84) **return_statement** `return &m_sDISP_INFO;`

### GET_HIDENAME — [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L87)

`bool GET_HIDENAME()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L87) **return_statement** `return m_sDISP_INFO.m_bHideName;`

### IsRELAY — [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L90)

`BOOL IsRELAY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L90) **binary_expression** `NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_TARGET\|TYPE_OURS))`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L90) **binary_expression** `TYPE_TARGET\|TYPE_OURS`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L90) **binary_expression** `m_sDISP_INFO.m_dwTYPE&(TYPE_TARGET\|TYPE_OURS)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L90) **return_statement** `return NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_TARGET\|TYPE_OURS));`

### IsTARGET — [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L91)

`BOOL IsTARGET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L91) **binary_expression** `NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_TARGET))`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L91) **binary_expression** `m_sDISP_INFO.m_dwTYPE&(TYPE_TARGET)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L91) **return_statement** `return NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_TARGET));`

### IsClubTARGET — [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L92)

`BOOL IsClubTARGET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L92) **binary_expression** `NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_CLUBBATTLE))`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L92) **binary_expression** `m_sDISP_INFO.m_dwTYPE&(TYPE_CLUBBATTLE)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L92) **return_statement** `return NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_CLUBBATTLE));`

### IsPMARKET — [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L93)

`BOOL IsPMARKET ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L93) **return_statement** `return m_sDISP_INFO.m_bPMARKET;`

### IsCDCERTIFY — [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L94)

`BOOL IsCDCERTIFY ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L94) **binary_expression** `NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_CLUBCD))`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L94) **binary_expression** `m_sDISP_INFO.m_dwTYPE&(TYPE_CLUBCD)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L94) **return_statement** `return NULL != (m_sDISP_INFO.m_dwTYPE&(TYPE_CLUBCD));`

## Lexical fallback (review macro or parser coverage)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L16) `nSCHOOLMARK = 3,`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L17) `nPARTYMARK = 5`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L33) `void SetName ( const CString& strName, const CString& strBadge, const D3DCOLOR& dwColor, WORD wSchoolMark = NODATA, DISP_PARTY emPartyMark = NODATA,`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L34) `WORD wCaptureTheFlagTeam = CAPTURE_THE_FLAG_TEAM_SIZE );`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L44) `CUIControl* CreateControl ( const char* szControl, WORD wAlignFlag );`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L50) `CBasicTextBox* m_pNameBox;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L52) `CBasicLineBoxEx* m_pNameLineBox;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L53) `CBasicLineBoxEx* m_pNameLineBoxCD;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L57) `CUIControl* m_pSchoolMark[nSCHOOLMARK];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L58) `CUIControl* m_pPartyMark[nPARTYMARK];`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L59) `CUIControl* m_pClubMark;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/NameDisplay.h#L65) `CUIControl* m_pCaptureTheFlagTeamMark[CAPTURE_THE_FLAG_TEAM_SIZE];`
