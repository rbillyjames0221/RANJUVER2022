# RanSource/Lib_Engine/NaviMesh/line2d.h

Source: [RanSource/Lib_Engine/NaviMesh/line2d.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h)

- Encoding: `utf-8-sig`; lines: 369
- Parsed function definitions: 18; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L3) `cmath` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L2-L3) **preproc_def** `#define LINE2D_H`
- [L16–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L16-L81) **class_specifier** `Line2D`
- [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L21-L26) **enum_specifier** `POINT_CLASSIFICATION`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L23) **enumerator** `ON_LINE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L24) **enumerator** `LEFT_SIDE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L25) **enumerator** `RIGHT_SIDE`
- [L28–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L28-L36) **enum_specifier** `LINE_CLASSIFICATION`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L30) **enumerator** `COLLINEAR`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L31) **enumerator** `LINES_INTERSECT`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L32) **enumerator** `SEGMENTS_INTERSECT`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L33) **enumerator** `A_BISECTS_B`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L34) **enumerator** `B_BISECTS_A`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L35) **enumerator** `PARALELL`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L40) **declaration** `Line2D();`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L41) **declaration** `Line2D( const Line2D& Src);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L42) **declaration** `Line2D( const D3DXVECTOR2& PointA, const D3DXVECTOR2& PointB);`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L43) **declaration** `~Line2D();`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L46) **field_declaration** `Line2D& operator=( const Line2D& Src);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L49) **field_declaration** `void SetEndPointA(const D3DXVECTOR2& Point);`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L50) **field_declaration** `void SetEndPointB(const D3DXVECTOR2& Point);`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L51) **field_declaration** `void SetPoints(const D3DXVECTOR2& PointA, const D3DXVECTOR2& PointB);`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L52) **field_declaration** `void SetPoints(float PointAx, float PointAy, float PointBx, float PointBy);`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L54) **field_declaration** `float SignedDistance(const D3DXVECTOR2& Point) const;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L55) **field_declaration** `POINT_CLASSIFICATION ClassifyPoint(const D3DXVECTOR2& Point, float Epsilon = 0.0f) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L56) **field_declaration** `LINE_CLASSIFICATION Intersection(const Line2D& Line, D3DXVECTOR2* pIntersectPoint=0)const;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L58) **field_declaration** `void GetDirection(D3DXVECTOR2& Direction)const;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L61) **field_declaration** `const D3DXVECTOR2& EndPointA()const;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L62) **field_declaration** `const D3DXVECTOR2& EndPointB()const;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L63) **field_declaration** `const D3DXVECTOR2& Normal()const;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L64) **field_declaration** `float Length() const;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L69) **field_declaration** `D3DXVECTOR2 m_PointA;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L70) **field_declaration** `D3DXVECTOR2 m_PointB;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L72) **field_declaration** `mutable D3DXVECTOR2 m_Normal;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L75) **field_declaration** `mutable bool m_NormalCalculated;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L78) **field_declaration** `void ComputeNormal() const;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L1) `#ifndef LINE2D_H`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L2) `#define LINE2D_H`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L368) `#endif`

## Function list
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L95-L98) `inline Line2D::Line2D() : m_NormalCalculated(false)` → [`Line2D`](../../../symbols/01.md#sym-01eaf6e4bb877601ca79bca9b07ed3a2f0e8240c)
- [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L100-L105) `inline Line2D::Line2D( const D3DXVECTOR2& PointA, const D3DXVECTOR2& PointB)` → [`Line2D`](../../../symbols/01.md#sym-01eaf6e4bb877601ca79bca9b07ed3a2f0e8240c)
- [L116–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L116-L120) `inline Line2D::Line2D( const Line2D& Src) :m_NormalCalculated(false)` → [`Line2D`](../../../symbols/01.md#sym-01eaf6e4bb877601ca79bca9b07ed3a2f0e8240c)
- [L131–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L131-L133) `inline Line2D::~Line2D()` → [`~Line2D`](../../../symbols/ff.md#sym-ffad217b8d7d779b88e57cdbfcf70a6086b62062)
- [L138–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L138-L145) `inline Line2D& Line2D::operator=( const Line2D& Src)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L148–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L148-L153) `inline void Line2D::SetEndPointA(const D3DXVECTOR2& Point)` → [`SetEndPointA`](../../../symbols/94.md#sym-94513a46b6c498e2a59304322ea537cb894c91cc)
- [L155–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L155-L159) `inline void Line2D::SetEndPointB(const D3DXVECTOR2& Point)` → [`SetEndPointB`](../../../symbols/66.md#sym-6697d6d206ce61e9d764523eaeebad903d6ab310)
- [L161–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L161-L169) `inline const D3DXVECTOR2& Line2D::Normal()const` → [`Normal`](../../../symbols/45.md#sym-45e118d0563ea8581f830f46e85b60ae714faae4)
- [L171–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L171-L176) `inline void Line2D::SetPoints(const D3DXVECTOR2& PointA, const D3DXVECTOR2& PointB)` → [`SetPoints`](../../../symbols/f1.md#sym-f19dd0de1a976c3b5716697c8b2883c9481f01aa)
- [L179–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L179-L186) `inline void Line2D::SetPoints(float PointAx, float PointAy, float PointBx, float PointBy)` → [`SetPoints`](../../../symbols/f1.md#sym-f19dd0de1a976c3b5716697c8b2883c9481f01aa)
- [L198–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L198-L209) `inline float Line2D::SignedDistance(const D3DXVECTOR2& Point) const` → [`SignedDistance`](../../../symbols/94.md#sym-94fabdae3727c21b7508f9ec3ad4264a24ed00c2)
- [L221–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L221-L237) `inline Line2D::POINT_CLASSIFICATION Line2D::ClassifyPoint(const D3DXVECTOR2& Point, float Epsilon) const` → [`ClassifyPoint`](../../../symbols/40.md#sym-40ace65cca0f9b6bc4aaf8d680e756f8c8eb9564)
- [L254–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L254-L314) `inline Line2D::LINE_CLASSIFICATION Line2D::Intersection(const Line2D& Line, D3DXVECTOR2* pIntersectPoint)const` → [`Intersection`](../../../symbols/d0.md#sym-d0f596ba112a353008597117b57b10b067fc620b)
- [L318–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L318-L321) `inline const D3DXVECTOR2& Line2D::EndPointA()const` → [`EndPointA`](../../../symbols/49.md#sym-49e19c97c66b7261e82b8b7c2d50f990084a82de)
- [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L324-L327) `inline const D3DXVECTOR2& Line2D::EndPointB()const` → [`EndPointB`](../../../symbols/f1.md#sym-f1bb90aeea602fc58ab7ef40ec207be3a62f30ea)
- [L330–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L330-L339) `inline float Line2D::Length() const` → [`Length`](../../../symbols/3b.md#sym-3bade34ecbc5d996b2f301ebd4ba689e81c7c9ea)
- [L341–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L341-L345) `inline void Line2D::GetDirection(D3DXVECTOR2& Direction)const` → [`GetDirection`](../../../symbols/4c.md#sym-4c0ec15a33f6dc959c568b44e3c5c8445bc0748f)
- [L347–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L347-L362) `inline void Line2D::ComputeNormal() const` → [`ComputeNormal`](../../../symbols/94.md#sym-94b49fece9564c7d1b79e1e248436deb7a1e9e9d)

### Line2D::Line2D — [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L95-L98)

`inline Line2D::Line2D() : m_NormalCalculated(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Line2D::Line2D — [L100–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L100-L105)

`inline Line2D::Line2D( const D3DXVECTOR2& PointA, const D3DXVECTOR2& PointB)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L102) **assignment_expression** `m_PointA = PointA`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L103) **assignment_expression** `m_PointB = PointB`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L104) **assignment_expression** `m_NormalCalculated = false`

### Line2D::Line2D — [L116–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L116-L120)

`inline Line2D::Line2D( const Line2D& Src) :m_NormalCalculated(false)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L119) **assignment_expression** `*this = Src`

### Line2D::~Line2D — [L131–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L131-L133)

`inline Line2D::~Line2D()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Line2D::operator= — [L138–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L138-L145)

`inline Line2D& Line2D::operator=( const Line2D& Src)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L140) **assignment_expression** `m_PointA = Src.m_PointA`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L141) **assignment_expression** `m_PointB = Src.m_PointB`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L142) **assignment_expression** `m_Normal = Src.m_Normal`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L143) **assignment_expression** `m_NormalCalculated = Src.m_NormalCalculated`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L144) **return_statement** `return (*this);`

### Line2D::SetEndPointA — [L148–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L148-L153)

`inline void Line2D::SetEndPointA(const D3DXVECTOR2& Point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L150) **assignment_expression** `m_PointA = Point`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L151) **assignment_expression** `m_NormalCalculated = false`

### Line2D::SetEndPointB — [L155–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L155-L159)

`inline void Line2D::SetEndPointB(const D3DXVECTOR2& Point)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L157) **assignment_expression** `m_PointB = Point`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L158) **assignment_expression** `m_NormalCalculated = false`

### Line2D::Normal — [L161–169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L161-L169)

`inline const D3DXVECTOR2& Line2D::Normal()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L163) **if_statement** `if (!m_NormalCalculated)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L163) **unary_expression** `!m_NormalCalculated`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L165) **call_expression** `ComputeNormal()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L168) **return_statement** `return (m_Normal);`

### Line2D::SetPoints — [L171–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L171-L176)

`inline void Line2D::SetPoints(const D3DXVECTOR2& PointA, const D3DXVECTOR2& PointB)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L173) **assignment_expression** `m_PointA = PointA`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L174) **assignment_expression** `m_PointB = PointB`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L175) **assignment_expression** `m_NormalCalculated = false`

### Line2D::SetPoints — [L179–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L179-L186)

`inline void Line2D::SetPoints(float PointAx, float PointAy, float PointBx, float PointBy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L181) **assignment_expression** `m_PointA.x=PointAx`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L182) **assignment_expression** `m_PointA.y=PointAy`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L183) **assignment_expression** `m_PointB.x=PointBx`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L184) **assignment_expression** `m_PointB.y=PointBy`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L185) **assignment_expression** `m_NormalCalculated = false`

### Line2D::SignedDistance — [L198–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L198-L209)

`inline float Line2D::SignedDistance(const D3DXVECTOR2& Point) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L200) **if_statement** `if (!m_NormalCalculated)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L200) **unary_expression** `!m_NormalCalculated`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L202) **call_expression** `ComputeNormal()`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L205) **binary_expression** `Point - m_PointA`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L205) **init_declarator** `TestVector(Point - m_PointA)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L207) **call_expression** `D3DXVec2Dot(&TestVector,&m_Normal)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L207) **return_statement** `return D3DXVec2Dot(&TestVector,&m_Normal);`

### Line2D::ClassifyPoint — [L221–237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L221-L237)

`inline Line2D::POINT_CLASSIFICATION Line2D::ClassifyPoint(const D3DXVECTOR2& Point, float Epsilon) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L223) **init_declarator** `Result = ON_LINE`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L225) **call_expression** `SignedDistance(Point)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L225) **init_declarator** `Distance = SignedDistance(Point)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L227) **binary_expression** `Distance > Epsilon`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L227) **if_statement** `if (Distance > Epsilon)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L229) **assignment_expression** `Result = RIGHT_SIDE`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L231) **binary_expression** `Distance < -Epsilon`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L231) **if_statement** `if (Distance < -Epsilon)`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L231) **unary_expression** `-Epsilon`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L233) **assignment_expression** `Result = LEFT_SIDE`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L236) **return_statement** `return(Result);`

### Line2D::Intersection — [L254–314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L254-L314)

`inline Line2D::LINE_CLASSIFICATION Line2D::Intersection(const Line2D& Line, D3DXVECTOR2* pIntersectPoint)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L256) **binary_expression** `m_PointA.y - Line.EndPointA().y`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L256) **call_expression** `Line.EndPointA()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L256) **init_declarator** `Ay_minus_Cy = m_PointA.y - Line.EndPointA().y`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L257) **binary_expression** `Line.EndPointB().x - Line.EndPointA().x`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L257) **call_expression** `Line.EndPointA()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L257) **call_expression** `Line.EndPointB()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L257) **init_declarator** `Dx_minus_Cx = Line.EndPointB().x - Line.EndPointA().x`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L258) **binary_expression** `m_PointA.x - Line.EndPointA().x`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L258) **call_expression** `Line.EndPointA()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L258) **init_declarator** `Ax_minus_Cx = m_PointA.x - Line.EndPointA().x`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L259) **binary_expression** `Line.EndPointB().y - Line.EndPointA().y`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L259) **call_expression** `Line.EndPointA()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L259) **call_expression** `Line.EndPointB()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L259) **init_declarator** `Dy_minus_Cy = Line.EndPointB().y - Line.EndPointA().y`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L260) **binary_expression** `m_PointB.x - m_PointA.x`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L260) **init_declarator** `Bx_minus_Ax = m_PointB.x - m_PointA.x`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L261) **binary_expression** `m_PointB.y - m_PointA.y`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L261) **init_declarator** `By_minus_Ay = m_PointB.y - m_PointA.y`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L263) **binary_expression** `(Ay_minus_Cy * Dx_minus_Cx) - (Ax_minus_Cx * Dy_minus_Cy)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L263) **binary_expression** `Ax_minus_Cx * Dy_minus_Cy`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L263) **binary_expression** `Ay_minus_Cy * Dx_minus_Cx`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L263) **init_declarator** `Numerator = (Ay_minus_Cy * Dx_minus_Cx) - (Ax_minus_Cx * Dy_minus_Cy)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L264) **binary_expression** `(Bx_minus_Ax * Dy_minus_Cy) - (By_minus_Ay * Dx_minus_Cx)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L264) **binary_expression** `Bx_minus_Ax * Dy_minus_Cy`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L264) **binary_expression** `By_minus_Ay * Dx_minus_Cx`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L264) **init_declarator** `Denominator = (Bx_minus_Ax * Dy_minus_Cy) - (By_minus_Ay * Dx_minus_Cx)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L267) **if_statement** `if (!Denominator)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L267) **unary_expression** `!Denominator`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L269) **if_statement** `if (!Numerator)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L269) **unary_expression** `!Numerator`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L271) **return_statement** `return COLLINEAR;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L274) **return_statement** `return PARALELL;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L277) **binary_expression** `Numerator / Denominator`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L277) **init_declarator** `FactorAB = Numerator / Denominator`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L278) **binary_expression** `((Ay_minus_Cy * Bx_minus_Ax) - (Ax_minus_Cx * By_minus_Ay)) / Denominator`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L278) **binary_expression** `(Ay_minus_Cy * Bx_minus_Ax) - (Ax_minus_Cx * By_minus_Ay)`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L278) **binary_expression** `Ax_minus_Cx * By_minus_Ay`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L278) **binary_expression** `Ay_minus_Cy * Bx_minus_Ax`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L278) **init_declarator** `FactorCD = ((Ay_minus_Cy * Bx_minus_Ax) - (Ax_minus_Cx * By_minus_Ay)) / Denominator`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L293) **if_statement** `if (pIntersectPoint)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L295) **assignment_expression** `pIntersectPoint->x = (m_PointA.x + (FactorAB * Bx_minus_Ax))`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L295) **binary_expression** `FactorAB * Bx_minus_Ax`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L295) **binary_expression** `m_PointA.x + (FactorAB * Bx_minus_Ax)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L296) **assignment_expression** `pIntersectPoint->y = (m_PointA.y + (FactorAB * By_minus_Ay))`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L296) **binary_expression** `FactorAB * By_minus_Ay`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L296) **binary_expression** `m_PointA.y + (FactorAB * By_minus_Ay)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `(FactorAB >= 0.0f) && (FactorAB <= 1.0f)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `(FactorAB >= 0.0f) && (FactorAB <= 1.0f) && (FactorCD >= 0.0f)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `(FactorAB >= 0.0f) && (FactorAB <= 1.0f) && (FactorCD >= 0.0f) && (FactorCD <= 1.0f)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `FactorAB <= 1.0f`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `FactorAB >= 0.0f`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `FactorCD <= 1.0f`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **binary_expression** `FactorCD >= 0.0f`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L300) **if_statement** `if ((FactorAB >= 0.0f) && (FactorAB <= 1.0f) && (FactorCD >= 0.0f) && (FactorCD <= 1.0f))`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L302) **return_statement** `return SEGMENTS_INTERSECT;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L304) **binary_expression** `(FactorCD >= 0.0f) && (FactorCD <= 1.0f)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L304) **binary_expression** `FactorCD <= 1.0f`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L304) **binary_expression** `FactorCD >= 0.0f`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L304) **if_statement** `if ((FactorCD >= 0.0f) && (FactorCD <= 1.0f))`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L306) **return_statement** `return (A_BISECTS_B);`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L308) **binary_expression** `(FactorAB >= 0.0f) && (FactorAB <= 1.0f)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L308) **binary_expression** `FactorAB <= 1.0f`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L308) **binary_expression** `FactorAB >= 0.0f`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L308) **if_statement** `if ((FactorAB >= 0.0f) && (FactorAB <= 1.0f))`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L310) **return_statement** `return (B_BISECTS_A);`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L313) **return_statement** `return LINES_INTERSECT;`

### Line2D::EndPointA — [L318–321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L318-L321)

`inline const D3DXVECTOR2& Line2D::EndPointA()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L320) **return_statement** `return (m_PointA);`

### Line2D::EndPointB — [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L324-L327)

`inline const D3DXVECTOR2& Line2D::EndPointB()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L326) **return_statement** `return (m_PointB);`

### Line2D::Length — [L330–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L330-L339)

`inline float Line2D::Length() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L332) **binary_expression** `m_PointB.x-m_PointA.x`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L332) **init_declarator** `xdist = m_PointB.x-m_PointA.x`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L333) **binary_expression** `m_PointB.y-m_PointA.y`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L333) **init_declarator** `ydist = m_PointB.y-m_PointA.y`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L335) **assignment_expression** `xdist *= xdist`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L336) **assignment_expression** `ydist *= ydist`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L338) **binary_expression** `xdist + ydist`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L338) **call_expression** `sqrt(xdist + ydist)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L338) **call_expression** `static_cast<float>(sqrt(xdist + ydist))`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L338) **return_statement** `return static_cast<float>(sqrt(xdist + ydist));`

### Line2D::GetDirection — [L341–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L341-L345)

`inline void Line2D::GetDirection(D3DXVECTOR2& Direction)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L343) **assignment_expression** `Direction = (m_PointB - m_PointA)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L343) **binary_expression** `m_PointB - m_PointA`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L344) **call_expression** `D3DXVec2Normalize ( &Direction, &Direction )`

### Line2D::ComputeNormal — [L347–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L347-L362)

`inline void Line2D::ComputeNormal() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L352) **call_expression** `GetDirection(m_Normal)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L357) **init_declarator** `OldYValue = m_Normal[1]`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L358) **assignment_expression** `m_Normal[1] = -m_Normal[0]`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L358) **unary_expression** `-m_Normal[0]`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L359) **assignment_expression** `m_Normal[0] = OldYValue`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L360) **assignment_expression** `m_NormalCalculated = true`

## Call-name cross-reference candidates
- [`ComputeNormal`](../../../symbols/94.md#sym-94b49fece9564c7d1b79e1e248436deb7a1e9e9d): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L165), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L202)
- [`D3DXVec2Dot`](../../../symbols/73.md#sym-73a4e2e4d1ed5fe7e2cb3e3e0d95282f6e5f9fe2): [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L207)
- [`D3DXVec2Normalize`](../../../symbols/7a.md#sym-7ab1a2d6852b491b0d195efe3fe812e7953aab57): [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L344)
- [`EndPointA`](../../../symbols/49.md#sym-49e19c97c66b7261e82b8b7c2d50f990084a82de): [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L256), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L257), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L258), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L259)
- [`EndPointB`](../../../symbols/f1.md#sym-f1bb90aeea602fc58ab7ef40ec207be3a62f30ea): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L257), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L259)
- [`GetDirection`](../../../symbols/4c.md#sym-4c0ec15a33f6dc959c568b44e3c5c8445bc0748f): [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L352)
- [`SignedDistance`](../../../symbols/94.md#sym-94fabdae3727c21b7508f9ec3ad4264a24ed00c2): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L225)
- [`sqrt`](../../../symbols/72.md#sym-72f3153cdbbfbaaca9285b4d7d97df1c90194172): [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L338)
- [`static_cast`](../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L338)

## Lexical fallback (review macro or parser coverage)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L55) `POINT_CLASSIFICATION ClassifyPoint(const D3DXVECTOR2& Point, float Epsilon = 0.0f) const;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L56) `LINE_CLASSIFICATION Intersection(const Line2D& Line, D3DXVECTOR2* pIntersectPoint=0)const;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h#L254) `inline Line2D::LINE_CLASSIFICATION Line2D::Intersection(const Line2D& Line, D3DXVECTOR2* pIntersectPoint)const`
