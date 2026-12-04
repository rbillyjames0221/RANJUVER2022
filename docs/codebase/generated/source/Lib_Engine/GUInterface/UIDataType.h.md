# RanSource/Lib_Engine/GUInterface/UIDataType.h

Source: [RanSource/Lib_Engine/GUInterface/UIDataType.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h)

- Encoding: `utf-8-sig`; lines: 164
- Parsed function definitions: 17; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L3-L70) **struct_specifier** `UIVERTEX`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L5) **field_declaration** `float x, y, z;`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L6) **field_declaration** `float rhw;`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L7) **field_declaration** `D3DCOLOR diffuse;`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L8) **field_declaration** `float tu1,tv1;`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L10) **field_declaration** `static const DWORD D3DFVF_UIVERTEX = ( D3DFVF_XYZRHW \| D3DFVF_DIFFUSE \| D3DFVF_TEX1 );`
- [L72–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L72-L159) **struct_specifier** `UIRECT`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L74) **field_declaration** `float left, right, top, bottom;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L75) **field_declaration** `float sizeX, sizeY;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L161) **type_definition** `typedef int UIGUID;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L163) **declaration** `const UIGUID NO_ID = 0;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L164) **declaration** `const UIGUID FORCE_ID = 10000;`

## Function list
- [L12–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L12-L18) `UIVERTEX () : x ( 0.0f ), y ( 0.0f ), z ( 1.0f ), rhw ( 1.0f ), tu1 ( 0.0f ), tv1 ( 0.0f ), diffuse ( D3DCOLOR_ARGB(255,255,255,255) )` → [`UIVERTEX`](../../../symbols/31.md#sym-31bdf9f010a822cf41822986d5f8212dddf17b8c)
- [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L20-L26) `UIVERTEX ( float _x, float _y, float _z = 1.0f, float _rhw = 0.0f, float _tu1 = 0.0f, float _tv1 = 0.0f, D3DCOLOR _diffuse = D3DCOLOR_ARGB(255,255,255,255) ) : x ( _x ), y ( _y ), z ( _z ), rhw ( _rhw ) , tu1 ( _tu1 ), tv1( _tv1 ), diffuse ( _diffuse )` → [`UIVERTEX`](../../../symbols/31.md#sym-31bdf9f010a822cf41822986d5f8212dddf17b8c)
- [L28–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L28-L32) `void operator += ( const D3DXVECTOR2& vPos )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L33-L37) `void operator = ( const D3DXVECTOR2& vPos )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L39–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L39-L43) `void SetPos ( const D3DXVECTOR2& vPos )` → [`SetPos`](../../../symbols/f1.md#sym-f1f700cbb4241d2fef4f801e7e687f7f5159ed98)
- [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L45-L48) `D3DXVECTOR2 GetPos ()` → [`GetPos`](../../../symbols/61.md#sym-619d039126d25dda6691f70d5bbd1338b5b8bb0e)
- [L50–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L50-L54) `void SetTexturePos (float u, float v )` → [`SetTexturePos`](../../../symbols/63.md#sym-633a6ef4f05328f754b9367fa9fc86eb48b043a8)
- [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L56-L59) `D3DXVECTOR2 GetTexturePos ()` → [`GetTexturePos`](../../../symbols/fc.md#sym-fc216e479329d95ea7fbbe7c061c8d15b2c8a4a6)
- [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L61-L64) `void SetDiffuse ( const D3DCOLOR& _diffuse )` → [`SetDiffuse`](../../../symbols/b1.md#sym-b1acbd7a045e9d90857d65a10d49e1fd0ace2dd3)
- [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L66-L69) `const D3DCOLOR& GetDiffuse () const` → [`GetDiffuse`](../../../symbols/2f.md#sym-2f5e00f452b4886fc496617c8251380b44cb0108)
- [L77–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L77-L81) `UIRECT () : left ( 0.0f ), right ( 0.0f ), top ( 0.0f ), bottom ( 0.0f ), sizeX ( 0.0f ), sizeY ( 0.0f )` → [`UIRECT`](../../../symbols/e8.md#sym-e8c4f5af845d7afc199f6241cd4aa18b066e472f)
- [L83–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L83-L92) `UIRECT ( float _left, float _top, float _sizeX, float _sizeY )` → [`UIRECT`](../../../symbols/e8.md#sym-e8c4f5af845d7afc199f6241cd4aa18b066e472f)
- [L94–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L94-L108) `const UIRECT& operator= ( const UIRECT &rcPos )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L110–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L110-L122) `const UIRECT& operator= ( const D3DXVECTOR4 &vecPos )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L124–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L124-L137) `UIRECT operator+ ( const UIRECT &rcPos )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L139–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L139-L147) `BOOL operator == ( const UIRECT &rcPos )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L149–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L149-L158) `void SetPosition( float _left, float _top, float _sizeX, float _sizeY )` → [`SetPosition`](../../../symbols/b4.md#sym-b4d50563d15bbabecc5a80b480ee8fd0952e3f83)

### UIVERTEX — [L12–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L12-L18)

`UIVERTEX () : x ( 0.0f ), y ( 0.0f ), z ( 1.0f ), rhw ( 1.0f ), tu1 ( 0.0f ), tv1 ( 0.0f ), diffuse ( D3DCOLOR_ARGB(255,255,255,255) )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L16) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`

### UIVERTEX — [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L20-L26)

`UIVERTEX ( float _x, float _y, float _z = 1.0f, float _rhw = 0.0f, float _tu1 = 0.0f, float _tv1 = 0.0f, D3DCOLOR _diffuse = D3DCOLOR_ARGB(255,255,255,255) ) : x ( _x ), y ( _y ), z ( _z ), rhw ( _rhw ) , tu1 ( _tu1 ), tv1( _tv1 ), diffuse ( _diffuse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L22) **call_expression** `D3DCOLOR_ARGB(255,255,255,255)`

### operator += — [L28–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L28-L32)

`void operator += ( const D3DXVECTOR2& vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L30) **assignment_expression** `x += vPos.x`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L31) **assignment_expression** `y += vPos.y`

### operator = — [L33–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L33-L37)

`void operator = ( const D3DXVECTOR2& vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L35) **assignment_expression** `x = vPos.x`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L36) **assignment_expression** `y = vPos.y`

### SetPos — [L39–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L39-L43)

`void SetPos ( const D3DXVECTOR2& vPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L41) **assignment_expression** `x = vPos.x`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L42) **assignment_expression** `y = vPos.y`

### GetPos — [L45–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L45-L48)

`D3DXVECTOR2 GetPos ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L47) **call_expression** `D3DXVECTOR2 ( x, y )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L47) **return_statement** `return D3DXVECTOR2 ( x, y );`

### SetTexturePos — [L50–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L50-L54)

`void SetTexturePos (float u, float v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L52) **assignment_expression** `tu1 = u`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L53) **assignment_expression** `tv1 = v`

### GetTexturePos — [L56–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L56-L59)

`D3DXVECTOR2 GetTexturePos ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L58) **call_expression** `D3DXVECTOR2 ( tu1, tv1 )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L58) **return_statement** `return D3DXVECTOR2 ( tu1, tv1 );`

### SetDiffuse — [L61–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L61-L64)

`void SetDiffuse ( const D3DCOLOR& _diffuse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L63) **assignment_expression** `diffuse=_diffuse`

### GetDiffuse — [L66–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L66-L69)

`const D3DCOLOR& GetDiffuse () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L68) **return_statement** `return diffuse;`

### UIRECT — [L77–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L77-L81)

`UIRECT () : left ( 0.0f ), right ( 0.0f ), top ( 0.0f ), bottom ( 0.0f ), sizeX ( 0.0f ), sizeY ( 0.0f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### UIRECT — [L83–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L83-L92)

`UIRECT ( float _left, float _top, float _sizeX, float _sizeY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L85) **assignment_expression** `left = _left`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L86) **assignment_expression** `top = _top`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L87) **assignment_expression** `sizeX = _sizeX`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L88) **assignment_expression** `sizeY = _sizeY`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L90) **assignment_expression** `right = left + sizeX`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L90) **binary_expression** `left + sizeX`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L91) **assignment_expression** `bottom = top + sizeY`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L91) **binary_expression** `top + sizeY`

### operator= — [L94–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L94-L108)

`const UIRECT& operator= ( const UIRECT &rcPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L96) **binary_expression** `this == &rcPos`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L96) **if_statement** `if( this == &rcPos )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L97) **return_statement** `return *this;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L99) **assignment_expression** `left = rcPos.left`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L100) **assignment_expression** `top = rcPos.top`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L101) **assignment_expression** `sizeX = rcPos.sizeX`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L102) **assignment_expression** `sizeY = rcPos.sizeY`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L104) **assignment_expression** `right = left + sizeX`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L104) **binary_expression** `left + sizeX`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L105) **assignment_expression** `bottom = top + sizeY`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L105) **binary_expression** `top + sizeY`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L107) **return_statement** `return *this;`

### operator= — [L110–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L110-L122)

`const UIRECT& operator= ( const D3DXVECTOR4 &vecPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L112) **assignment_expression** `left = vecPos.x`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L113) **assignment_expression** `top = vecPos.y`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L114) **assignment_expression** `sizeX = vecPos.z`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L115) **assignment_expression** `sizeY = vecPos.w`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L118) **assignment_expression** `right = left + sizeX`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L118) **binary_expression** `left + sizeX`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L119) **assignment_expression** `bottom = top + sizeY`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L119) **binary_expression** `top + sizeY`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L121) **return_statement** `return *this;`

### operator+ — [L124–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L124-L137)

`UIRECT operator+ ( const UIRECT &rcPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L127) **assignment_expression** `rcTemp.left = left + rcPos.left`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L127) **binary_expression** `left + rcPos.left`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L128) **assignment_expression** `rcTemp.top = top + rcPos.top`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L128) **binary_expression** `top + rcPos.top`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L129) **assignment_expression** `rcTemp.sizeX = sizeX + rcPos.sizeX`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L129) **binary_expression** `sizeX + rcPos.sizeX`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L130) **assignment_expression** `rcTemp.sizeY = sizeY + rcPos.sizeY`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L130) **binary_expression** `sizeY + rcPos.sizeY`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L133) **assignment_expression** `rcTemp.right = right + rcPos.right`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L133) **binary_expression** `right + rcPos.right`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L134) **assignment_expression** `rcTemp.bottom = bottom + rcPos.bottom`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L134) **binary_expression** `bottom + rcPos.bottom`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L136) **return_statement** `return rcTemp;`

### operator == — [L139–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L139-L147)

`BOOL operator == ( const UIRECT &rcPos )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L141) **binary_expression** `left != rcPos.left`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L141) **if_statement** `if ( left != rcPos.left )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L141) **return_statement** `return FALSE;`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L142) **binary_expression** `top != rcPos.top`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L142) **if_statement** `if ( top != rcPos.top )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L142) **return_statement** `return FALSE;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L143) **binary_expression** `sizeX!= rcPos.sizeX`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L143) **if_statement** `if ( sizeX!= rcPos.sizeX)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L143) **return_statement** `return FALSE;`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L144) **binary_expression** `sizeY!= rcPos.sizeY`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L144) **if_statement** `if ( sizeY!= rcPos.sizeY)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L144) **return_statement** `return FALSE;`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L146) **return_statement** `return TRUE;`

### SetPosition — [L149–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L149-L158)

`void SetPosition( float _left, float _top, float _sizeX, float _sizeY )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L151) **assignment_expression** `left = _left`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L152) **assignment_expression** `top = _top`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L153) **assignment_expression** `sizeX = _sizeX`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L154) **assignment_expression** `sizeY = _sizeY`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L156) **assignment_expression** `right = left + sizeX`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L156) **binary_expression** `left + sizeX`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L157) **assignment_expression** `bottom = top + sizeY`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L157) **binary_expression** `top + sizeY`

## Global, member initializer and inline expression evidence
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L10) **binary_expression** `D3DFVF_XYZRHW \| D3DFVF_DIFFUSE`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L10) **binary_expression** `D3DFVF_XYZRHW \| D3DFVF_DIFFUSE \| D3DFVF_TEX1`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L163) **init_declarator** `NO_ID = 0`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L164) **init_declarator** `FORCE_ID = 10000`

## Call-name cross-reference candidates
- [`D3DCOLOR_ARGB`](../../../symbols/07.md#sym-071b1627084a8bf38d0598ae54f8db3d8e3ac176): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L16), [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L22)
- [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L47), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L58)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L20) `UIVERTEX ( float _x, float _y, float _z = 1.0f, float _rhw = 0.0f,`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L21) `float _tu1 = 0.0f, float _tv1 = 0.0f,`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L28) `void operator += ( const D3DXVECTOR2& vPos )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L33) `void operator = ( const D3DXVECTOR2& vPos )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L124) `UIRECT operator+ ( const UIRECT &rcPos )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIDataType.h#L139) `BOOL operator == ( const UIRECT &rcPos )`
