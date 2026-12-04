# RanSource/Lib_Engine/NaviMesh/plane.h

Source: [RanSource/Lib_Engine/NaviMesh/plane.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h)

- Encoding: `utf-8-sig`; lines: 223
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L2-L3) **preproc_def** `#define PLANE_H`
- [L16–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L16-L66) **class_specifier** `Plane`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L22) **declaration** `Plane();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L23) **declaration** `Plane(const Plane& Plane);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L24) **declaration** `Plane(const D3DXVECTOR3& Point0, const D3DXVECTOR3& Point1, const D3DXVECTOR3& Point2);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L25) **declaration** `~Plane();`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L29) **field_declaration** `Plane& operator=( const Plane& Src );`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L40) **field_declaration** `void Set(const D3DXVECTOR3& Point0, const D3DXVECTOR3& Point1, const D3DXVECTOR3& Point2);`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L42) **field_declaration** `float SolveForX(float Y, float Z)const;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L43) **field_declaration** `float SolveForY(float X, float Z)const;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L44) **field_declaration** `float SolveForZ(float X, float Y)const;`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L48) **field_declaration** `const D3DXVECTOR3& Normal() const;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L49) **field_declaration** `const D3DXVECTOR3& Point() const;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L50) **field_declaration** `const float& Distance() const;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L52) **field_declaration** `float SignedDistance(const D3DXVECTOR3& Point) const;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L58) **field_declaration** `D3DXVECTOR3 m_Normal;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L59) **field_declaration** `D3DXVECTOR3 m_Point;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L60) **field_declaration** `float m_Distance;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L1) `#ifndef PLANE_H`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L2) `#define PLANE_H`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L222) `#endif`

## Function list
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L33-L36) `bool operator==( const Plane& PlaneA, const Plane& PlaneB )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L79–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L79-L81) `inline Plane::Plane()` → [`Plane`](../../../symbols/a5.md#sym-a59e151e43c322c8bf9639b6df501ac1fd60f26b)
- [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L90-L95) `inline Plane::Plane(const Plane& Rhs)` → [`Plane`](../../../symbols/a5.md#sym-a59e151e43c322c8bf9639b6df501ac1fd60f26b)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L98-L101) `inline Plane::Plane(const D3DXVECTOR3& Point0, const D3DXVECTOR3& Point1, const D3DXVECTOR3& Point2)` → [`Plane`](../../../symbols/a5.md#sym-a59e151e43c322c8bf9639b6df501ac1fd60f26b)
- [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L103-L105) `inline Plane::~Plane()` → [`~Plane`](../../../symbols/c5.md#sym-c5358488b9b365ae8d12cbdb10852a7bf9f35950)
- [L110–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L110-L117) `inline Plane& Plane::operator=( const Plane& Src )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L127–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L127-L139) `inline float Plane::SolveForX(float Y, float Z)const` → [`SolveForX`](../../../symbols/1d.md#sym-1d0b5fcd6adcf4a6a3a2c4478de11cab6d980886)
- [L147–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L147-L159) `inline float Plane::SolveForY(float X, float Z)const` → [`SolveForY`](../../../symbols/c1.md#sym-c14e142da9e0f90c794f307f078d0fc360a3509c)
- [L167–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L167-L179) `inline float Plane::SolveForZ(float X, float Y)const` → [`SolveForZ`](../../../symbols/ef.md#sym-ef2ae922926671464507a22e10f26d7d5dff0997)
- [L188–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L188-L198) `inline void Plane::Set(const D3DXVECTOR3& Point0, const D3DXVECTOR3& Point1, const D3DXVECTOR3& Point2)` → [`Set`](../../../symbols/44.md#sym-448ab73ba1c21e671e218fb91f2644c834f0c16f)
- [L203–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L203-L206) `inline const D3DXVECTOR3& Plane::Normal() const` → [`Normal`](../../../symbols/45.md#sym-45e118d0563ea8581f830f46e85b60ae714faae4)
- [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L208-L211) `inline const D3DXVECTOR3& Plane::Point() const` → [`Point`](../../../symbols/f7.md#sym-f79a28423ed1ae0232efb54ad41227d0955084f3)
- [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L213-L216) `inline const float& Plane::Distance() const` → [`Distance`](../../../symbols/42.md#sym-423208095dd7fc394399b8c356f8f00cd260869b)

### operator== — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L33-L36)

`bool operator==( const Plane& PlaneA, const Plane& PlaneB )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L35) **binary_expression** `PlaneA.m_Normal == PlaneB.m_Normal`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L35) **binary_expression** `PlaneA.m_Normal == PlaneB.m_Normal && PlaneA.m_Point==PlaneB.m_Point`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L35) **binary_expression** `PlaneA.m_Point==PlaneB.m_Point`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L35) **return_statement** `return (PlaneA.m_Normal == PlaneB.m_Normal && PlaneA.m_Point==PlaneB.m_Point);`

### Plane::Plane — [L79–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L79-L81)

`inline Plane::Plane()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Plane::Plane — [L90–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L90-L95)

`inline Plane::Plane(const Plane& Rhs)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L92) **assignment_expression** `m_Normal = Rhs.m_Normal`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L93) **assignment_expression** `m_Point = Rhs.m_Point`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L94) **assignment_expression** `m_Distance = Rhs.m_Distance`

### Plane::Plane — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L98-L101)

`inline Plane::Plane(const D3DXVECTOR3& Point0, const D3DXVECTOR3& Point1, const D3DXVECTOR3& Point2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L100) **call_expression** `Set(Point0, Point1, Point2)`

### Plane::~Plane — [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L103-L105)

`inline Plane::~Plane()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### Plane::operator= — [L110–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L110-L117)

`inline Plane& Plane::operator=( const Plane& Src )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L112) **assignment_expression** `m_Normal = Src.m_Normal`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L113) **assignment_expression** `m_Point = Src.m_Point`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L114) **assignment_expression** `m_Distance = Src.m_Distance`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L116) **return_statement** `return (*this);`

### Plane::SolveForX — [L127–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L127-L139)

`inline float Plane::SolveForX(float Y, float Z)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L133) **if_statement** `if (m_Normal[0])`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **binary_expression** `-(m_Normal[1]*Y + m_Normal[2]*Z + m_Distance) / m_Normal[0]`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **binary_expression** `m_Normal[1]*Y`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **binary_expression** `m_Normal[1]*Y + m_Normal[2]*Z`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **binary_expression** `m_Normal[1]*Y + m_Normal[2]*Z + m_Distance`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **binary_expression** `m_Normal[2]*Z`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **return_statement** `return ( -(m_Normal[1]*Y + m_Normal[2]*Z + m_Distance) / m_Normal[0] );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L135) **unary_expression** `-(m_Normal[1]*Y + m_Normal[2]*Z + m_Distance)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L138) **return_statement** `return (0.0f);`

### Plane::SolveForY — [L147–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L147-L159)

`inline float Plane::SolveForY(float X, float Z)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L153) **if_statement** `if (m_Normal[1])`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **binary_expression** `-(m_Normal[0]*X + m_Normal[2]*Z + m_Distance) / m_Normal[1]`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **binary_expression** `m_Normal[0]*X`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **binary_expression** `m_Normal[0]*X + m_Normal[2]*Z`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **binary_expression** `m_Normal[0]*X + m_Normal[2]*Z + m_Distance`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **binary_expression** `m_Normal[2]*Z`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **return_statement** `return ( -(m_Normal[0]*X + m_Normal[2]*Z + m_Distance) / m_Normal[1] );`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L155) **unary_expression** `-(m_Normal[0]*X + m_Normal[2]*Z + m_Distance)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L158) **return_statement** `return (0.0f);`

### Plane::SolveForZ — [L167–179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L167-L179)

`inline float Plane::SolveForZ(float X, float Y)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L173) **if_statement** `if (m_Normal[2])`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **binary_expression** `-(m_Normal[0]*X + m_Normal[1]*Y + m_Distance) / m_Normal[2]`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **binary_expression** `m_Normal[0]*X`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **binary_expression** `m_Normal[0]*X + m_Normal[1]*Y`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **binary_expression** `m_Normal[0]*X + m_Normal[1]*Y + m_Distance`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **binary_expression** `m_Normal[1]*Y`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **return_statement** `return ( -(m_Normal[0]*X + m_Normal[1]*Y + m_Distance) / m_Normal[2] );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L175) **unary_expression** `-(m_Normal[0]*X + m_Normal[1]*Y + m_Distance)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L178) **return_statement** `return (0.0f);`

### Plane::Set — [L188–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L188-L198)

`inline void Plane::Set(const D3DXVECTOR3& Point0, const D3DXVECTOR3& Point1, const D3DXVECTOR3& Point2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L191) **assignment_expression** `v1 = Point1 - Point0`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L191) **binary_expression** `Point1 - Point0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L192) **assignment_expression** `v2 = Point2 - Point0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L192) **binary_expression** `Point2 - Point0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L193) **call_expression** `D3DXVec3Cross(&m_Normal, &v1, &v2)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L194) **call_expression** `D3DXVec3Normalize ( &m_Normal, &m_Normal )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L195) **assignment_expression** `m_Point = Point0`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L197) **assignment_expression** `m_Distance = -D3DXVec3Dot(&m_Point,&m_Normal)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L197) **call_expression** `D3DXVec3Dot(&m_Point,&m_Normal)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L197) **unary_expression** `-D3DXVec3Dot(&m_Point,&m_Normal)`

### Plane::Normal — [L203–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L203-L206)

`inline const D3DXVECTOR3& Plane::Normal() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L205) **return_statement** `return(m_Normal);`

### Plane::Point — [L208–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L208-L211)

`inline const D3DXVECTOR3& Plane::Point() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L210) **return_statement** `return(m_Point);`

### Plane::Distance — [L213–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L213-L216)

`inline const float& Plane::Distance() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L215) **return_statement** `return(m_Distance);`

## Call-name cross-reference candidates
- [`D3DXVec3Cross`](../../../symbols/2e.md#sym-2ead5190c1afce8715418694ad780f692d4223bb): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L193)
- [`D3DXVec3Dot`](../../../symbols/2e.md#sym-2ecb41fb5aec4e1242d74ace28ff5f5efca6fe0b): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L197)
- [`D3DXVec3Normalize`](../../../symbols/5b.md#sym-5b88d5675080e19eff283f17bfcd066eda6e660c): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L194)
- [`Set`](../../../symbols/44.md#sym-448ab73ba1c21e671e218fb91f2644c834f0c16f): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L100)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h#L33) `friend bool operator==( const Plane& PlaneA, const Plane& PlaneB )`
