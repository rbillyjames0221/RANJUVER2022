# RanSource/Lib_Client/G-Logic/GLVEHICLE.h

Source: [RanSource/Lib_Client/G-Logic/GLVEHICLE.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h)

- Encoding: `cp949`; lines: 165
- Parsed function definitions: 14; syntax errors: 2
- Project membership: [RanSource/Lib_Client/Lib_Client.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/Lib_Client.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L7) `./GLItem.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L9) `../../Lib_Engine/G-Logic/GLDefine.h` — relative-exact: [RanSource/Lib_Engine/G-Logic/GLDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLDefine.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L2-L3) **preproc_def** `#define GLCEHICLE_H_`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L11) **class_specifier** `GLChar`
- [L14–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L14-L23) **struct_specifier** `SVEHICLE_COLOR_EDIT`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L16) **field_declaration** `WORD m_wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L25–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L25-L46) **struct_specifier** `SVEHICLEITEMINFO`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L27) **field_declaration** `VEHICLE_TYPE m_emTYPE;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L28) **field_declaration** `int m_nFull;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L29) **field_declaration** `SITEMCUSTOM m_PutOnItems[VEHICLE_ACCETYPE_SIZE];`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L30) **field_declaration** `bool m_bBooster;`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L31) **field_declaration** `WORD m_wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L44) **field_declaration** `SVEHICLEITEMINFO& operator= ( const SVEHICLEITEMINFO& rvalue );`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L48) **type_definition** `typedef std::map<DWORD,SVEHICLEITEMINFO> VEHICLEITEMINFO_MAP;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L49) **type_definition** `typedef VEHICLEITEMINFO_MAP::iterator VEHICLEITEMINFO_MAP_ITER;`
- [L51–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L51-L70) **struct_specifier** `CLIENT_VEHICLE`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L53) **field_declaration** `VEHICLE_TYPE m_emTYPE;`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L54) **field_declaration** `DWORD m_dwGUID;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L55) **field_declaration** `SNATIVEID m_sVehicleID;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L56) **field_declaration** `SITEMCLIENT m_PutOnItems[VEHICLE_ACCETYPE_SIZE];`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L57) **field_declaration** `WORD m_wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L59) **field_declaration** `DWORD m_dwDriverID;`
- [L73–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L73-L150) **struct_specifier** `GLVEHICLE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L77) **enumerator** `COLOR_VERSION = 0x0001`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L80) **field_declaration** `VEHICLE_TYPE m_emTYPE;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L81) **field_declaration** `DWORD m_dwGUID;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L82) **field_declaration** `DWORD m_dwOwner;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L83) **field_declaration** `SNATIVEID m_sVehicleID;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L84) **field_declaration** `int m_nFull;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L85) **field_declaration** `SITEMCUSTOM m_PutOnItems[VEHICLE_ACCETYPE_SIZE];`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L86) **field_declaration** `float m_fSpeedRate;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L87) **field_declaration** `float m_fSpeedVol;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L88) **field_declaration** `SNATIVEID m_sSkinID;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L89) **field_declaration** `bool m_bActiveValue;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L90) **field_declaration** `bool m_bBooster;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L91) **field_declaration** `WORD m_wColor[BIKE_COLOR_SLOT_PART_SIZE];`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L92) **field_declaration** `DWORD m_dwDriverID;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L113) **field_declaration** `GLVEHICLE& operator= ( const GLVEHICLE& rvalue );`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L115) **field_declaration** `BOOL GETPUTONITEMS_BYBUF ( CByteStream &ByteStream ) const;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L118) **field_declaration** `BOOL GETCOLORS_BYBUF ( CByteStream &ByteStream ) const;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L119) **field_declaration** `BOOL SETCOLORS_BYBUF ( CByteStream &ByteStream );`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L121) **field_declaration** `void ASSIGN ( const GLVEHICLE& sVehicleData );`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L122) **field_declaration** `void RESET ();`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L123) **field_declaration** `bool IncreaseFull ( const WORD volume, const BOOL bRatio = TRUE );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L132) **field_declaration** `SITEMCUSTOM GetSlotitembySuittype ( EMSUIT emSuit );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L133) **field_declaration** `void SetSlotItem ( EMSUIT emType, SITEMCUSTOM sCustomItem);`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L134) **field_declaration** `void ReSetSlotItem ( EMSUIT emType);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L135) **field_declaration** `BOOL CheckSlotItem ( SNATIVEID sNativeID, EMSUIT emSUIT );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L139) **field_declaration** `BOOL LoadFile ( const char* szFileName, VEHICLE_TYPE emType );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L141) **field_declaration** `void UpdateTimeLmtItem ( GLChar* pChar );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L142) **field_declaration** `void ITEM_UPDATE();`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L152) **type_definition** `typedef GLVEHICLE* PGLVEHICLE;`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L156) **declaration** `extern std::string VEHICLE_TYPE[VEHICLE_TYPE_SIZE];`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L157) **declaration** `extern std::string VEHICLE_SUBTYPE_HOVER[VEHICLE_SUBTYPE_SIZE];`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L158) **declaration** `extern std::string VEHICLE_SUBTYPE_BIKE[VEHICLE_SUBTYPE_SIZE];`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L161) **declaration** `extern std::string VEHICLE_SUBTYPE_CAR[VEHICLE_SUBTYPE_SIZE];`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L162) **declaration** `extern std::string VEHICLE_SUBTYPE_CART[VEHICLE_SUBTYPE_SIZE];`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L1) `#ifndef GLVEHICLE_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L2) `#define GLCEHICLE_H_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L6) `#endif`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L165) `#endif`

## Function list
- [L18–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L18-L22) `SVEHICLE_COLOR_EDIT()` → [`SVEHICLE_COLOR_EDIT`](../../../symbols/6b.md#sym-6bc215aad6212b6c25cdf9cf6cbc1cc627369dd7)
- [L33–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L33-L41) `SVEHICLEITEMINFO () : m_emTYPE(VEHICLE_TYPE_NONE), m_nFull(0), m_bBooster(false) /*vehicle booster system, Juver, 2017/08/10 */` → [`SVEHICLEITEMINFO`](../../../symbols/5f.md#sym-5f73af063611121de6550ec857d9a9d08d052c63)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L43) `SVEHICLEITEMINFO ( const SVEHICLEITEMINFO& value )` → [`SVEHICLEITEMINFO`](../../../symbols/5f.md#sym-5f73af063611121de6550ec857d9a9d08d052c63)
- [L60–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L60-L69) `CLIENT_VEHICLE() : m_emTYPE ( VEHICLE_TYPE_NONE ) , m_dwGUID ( 0 ) , m_sVehicleID ( NATIVEID_NULL() ) , m_dwDriverID( 0 )` → [`CLIENT_VEHICLE`](../../../symbols/83.md#sym-8343d8e5fdd74e8277ff9b8fc969c127ccaa535c)
- [L94–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L94-L110) `GLVEHICLE () : m_emTYPE(VEHICLE_TYPE_NONE), m_dwGUID(UINT_MAX), m_dwOwner(0), m_nFull(0), m_sVehicleID(NATIVEID_NULL()), m_fSpeedRate( 0.0f ), m_fSpeedVol( 0.0f ), m_sSkinID ( NATIVEID_NULL() ), m_bActiveValue ( false ), m_dwDriverID(0), m_bBooster(false) /*vehicle booster system, Juver, 2017/08/10 */` → [`GLVEHICLE`](../../../symbols/71.md#sym-71a7eddc720a4e4b556ac4f4ff07ab42a364d675)
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L112) `GLVEHICLE ( const GLVEHICLE& value )` → [`GLVEHICLE`](../../../symbols/71.md#sym-71a7eddc720a4e4b556ac4f4ff07ab42a364d675)
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L125) `BOOL IsNotEnoughFull ()` → [`IsNotEnoughFull`](../../../symbols/d2.md#sym-d2d741cbb458f979f617ac810c128f93b46dd4db)
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L127) `BOOL IsActiveValue()` → [`IsActiveValue`](../../../symbols/c8.md#sym-c823b14b23f33919c17629199a49487542dce4d5)
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L128) `VOID SetActiveValue( bool bActiveValue )` → [`SetActiveValue`](../../../symbols/02.md#sym-02e260cd5e6bfa04e2fec915b4aa535948b35812)
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L129) `SNATIVEID GetSkinID()` → [`GetSkinID`](../../../symbols/56.md#sym-56e8dc61c7099f637b0b5f6b87b07dd2607b3bc9)
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L144) `float GetSpeedRate()` → [`GetSpeedRate`](../../../symbols/41.md#sym-4160775a6c56bc36d2a3ea9ffc74056872e6225a)
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L145) `float GetSpeedVol()` → [`GetSpeedVol`](../../../symbols/1f.md#sym-1fe7144d081b723efd1c104c021b862365f1fdbb)
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L148) `void SetBooster( bool bEnable )` → [`SetBooster`](../../../symbols/ec.md#sym-ecfab717391ad2de2d9da01d9f9b48f61515384b)
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L149) `bool IsBooster()` → [`IsBooster`](../../../symbols/ce.md#sym-ce00f92c3ac90ff532e3dfc99ab47c614feb29e6)

### SVEHICLE_COLOR_EDIT — [L18–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L18-L22)

`SVEHICLE_COLOR_EDIT()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L20) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L20) **for_statement** `for( int i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L20) **init_declarator** `i=0`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L20) **update_expression** `++i`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L21) **assignment_expression** `m_wColor[i] = 0`

### SVEHICLEITEMINFO — [L33–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L33-L41)

`SVEHICLEITEMINFO () : m_emTYPE(VEHICLE_TYPE_NONE), m_nFull(0), m_bBooster(false) /*vehicle booster system, Juver, 2017/08/10 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L39) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L39) **for_statement** `for( int i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L39) **init_declarator** `i=0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L39) **update_expression** `++i`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L40) **assignment_expression** `m_wColor[i] = 0`

### SVEHICLEITEMINFO — [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L43)

`SVEHICLEITEMINFO ( const SVEHICLEITEMINFO& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CLIENT_VEHICLE — [L60–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L60-L69)

`CLIENT_VEHICLE() : m_emTYPE ( VEHICLE_TYPE_NONE ) , m_dwGUID ( 0 ) , m_sVehicleID ( NATIVEID_NULL() ) , m_dwDriverID( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L63) **call_expression** `NATIVEID_NULL()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L67) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L67) **for_statement** `for( int i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L67) **init_declarator** `i=0`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L67) **update_expression** `++i`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L68) **assignment_expression** `m_wColor[i] = 0`

### GLVEHICLE — [L94–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L94-L110)

`GLVEHICLE () : m_emTYPE(VEHICLE_TYPE_NONE), m_dwGUID(UINT_MAX), m_dwOwner(0), m_nFull(0), m_sVehicleID(NATIVEID_NULL()), m_fSpeedRate( 0.0f ), m_fSpeedVol( 0.0f ), m_sSkinID ( NATIVEID_NULL() ), m_bActiveValue ( false ), m_dwDriverID(0), m_bBooster(false) /*vehicle booster system, Juver, 2017/08/10 */`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L99) **call_expression** `NATIVEID_NULL()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L102) **call_expression** `NATIVEID_NULL()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L108) **binary_expression** `i<BIKE_COLOR_SLOT_PART_SIZE`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L108) **for_statement** `for( int i=0; i<BIKE_COLOR_SLOT_PART_SIZE; ++i )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L108) **init_declarator** `i=0`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L108) **update_expression** `++i`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L109) **assignment_expression** `m_wColor[i] = 0`

### GLVEHICLE — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L112)

`GLVEHICLE ( const GLVEHICLE& value )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### IsNotEnoughFull — [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L125)

`BOOL IsNotEnoughFull ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L125) **binary_expression** `m_nFull < 10`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L125) **return_statement** `return m_nFull < 10;`

### IsActiveValue — [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L127)

`BOOL IsActiveValue()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L127) **return_statement** `return m_bActiveValue;`

### SetActiveValue — [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L128)

`VOID SetActiveValue( bool bActiveValue )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L128) **assignment_expression** `m_bActiveValue = bActiveValue`

### GetSkinID — [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L129)

`SNATIVEID GetSkinID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L129) **return_statement** `return m_sSkinID;`

### GetSpeedRate — [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L144)

`float GetSpeedRate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L144) **return_statement** `return m_fSpeedRate;`

### GetSpeedVol — [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L145)

`float GetSpeedVol()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L145) **return_statement** `return m_fSpeedVol;`

### SetBooster — [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L148)

`void SetBooster( bool bEnable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L148) **assignment_expression** `m_bBooster = bEnable`

### IsBooster — [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L149)

`bool IsBooster()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L149) **return_statement** `return m_bBooster;`

## Global, member initializer and inline expression evidence
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L4) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`NATIVEID_NULL`](../../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L63), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L99), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L102)

## Lexical fallback (review macro or parser coverage)
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L77) `COLOR_VERSION = 0x0001,`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L123) `bool IncreaseFull ( const WORD volume, const BOOL bRatio = TRUE );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L139) `BOOL LoadFile ( const char* szFileName, VEHICLE_TYPE emType );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L141) `void UpdateTimeLmtItem ( GLChar* pChar );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L152) `typedef GLVEHICLE* PGLVEHICLE;`

## Parser issue locations
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L43) ERROR
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLVEHICLE.h#L112) ERROR
