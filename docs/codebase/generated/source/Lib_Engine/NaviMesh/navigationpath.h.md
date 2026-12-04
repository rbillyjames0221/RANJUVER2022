# RanSource/Lib_Engine/NaviMesh/navigationpath.h

Source: [RanSource/Lib_Engine/NaviMesh/navigationpath.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h)

- Encoding: `cp949`; lines: 153
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L3) `list` — external/unresolved
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L5) `navigationcell.h` — relative-exact: [RanSource/Lib_Engine/NaviMesh/navigationcell.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L6) `navigationmesh.h` — relative-exact: [RanSource/Lib_Engine/NaviMesh/navigationmesh.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationmesh.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L2-L3) **preproc_def** `#define NAVIGATIONPATH_H`
- [L9–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L9-L48) **class_specifier** `NavigationPath`
- [L13–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L13-L17) **struct_specifier** `WAYPOINT`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L15) **field_declaration** `D3DXVECTOR3 Position;`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L16) **field_declaration** `DWORD CellID;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L19) **type_definition** `typedef std::list <WAYPOINT> WAYPOINT_LIST;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L20) **type_definition** `typedef WAYPOINT_LIST::const_iterator WayPointID;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L22) **declaration** `NavigationPath();`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L23) **declaration** `~NavigationPath();`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L25) **field_declaration** `void Clear();`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L27) **field_declaration** `void Setup(NavigationMesh* Parent, const D3DXVECTOR3& StartPoint, DWORD StartID, const D3DXVECTOR3& EndPoint, DWORD EndID);`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L28) **field_declaration** `void AddWayPoint(const D3DXVECTOR3& Point, DWORD CellID);`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L29) **field_declaration** `void EndPath();`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L31) **field_declaration** `NavigationMesh* Parent()const;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L32) **field_declaration** `const WAYPOINT& StartPoint()const;`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L33) **field_declaration** `const WAYPOINT& EndPoint()const;`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L34) **field_declaration** `WAYPOINT_LIST& WaypointList();`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L35) **field_declaration** `WayPointID GetFurthestVisibleWayPoint(const WayPointID& VantagePoint)const;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L38) **field_declaration** `NavigationMesh* m_Parent;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L39) **field_declaration** `WAYPOINT m_StartPoint;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L40) **field_declaration** `WAYPOINT m_EndPoint;`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L41) **field_declaration** `WayPointID m_EndID;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L42) **field_declaration** `WAYPOINT_LIST m_WaypointList;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L44) **declaration** `NavigationPath( const NavigationPath& Src);`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L45) **field_declaration** `NavigationPath& operator=( const NavigationPath& Src);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L1) `#ifndef NAVIGATIONPATH_H`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L2) `#define NAVIGATIONPATH_H`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L152) `#endif`

## Function list
- [L50–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L50-L52) `inline NavigationPath::NavigationPath()` → [`NavigationPath`](../../../symbols/5c.md#sym-5c35e2c3889907d9561c6dd88434828ea9fd49c9)
- [L54–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L54-L56) `inline NavigationPath::~NavigationPath()` → [`~NavigationPath`](../../../symbols/e3.md#sym-e3aab3d95dd5a62bf661fc0e376eccf4cbc82616)
- [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L58-L61) `inline void NavigationPath::Clear()` → [`Clear`](../../../symbols/71.md#sym-719ea396ad92e01b4757ec2b93bb1e5f270f771d)
- [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L63-L74) `inline void NavigationPath::Setup(NavigationMesh* Parent, const D3DXVECTOR3& StartPoint, DWORD StartID, const D3DXVECTOR3& EndPoint, DWORD EndID)` → [`Setup`](../../../symbols/cd.md#sym-cdd7bb2816b7a8f88bce0e47be39943bc369516b)
- [L76–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L76-L84) `inline void NavigationPath::AddWayPoint(const D3DXVECTOR3& Point, DWORD CellID)` → [`AddWayPoint`](../../../symbols/9b.md#sym-9bd631153ae0df7bf9b921094048d458986c0c26)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L86-L89) `inline void NavigationPath::EndPath()` → [`EndPath`](../../../symbols/72.md#sym-72450fd73909b1ddc1e7ab442cc35c2c64279082)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L91-L94) `inline NavigationMesh* NavigationPath::Parent()const` → [`Parent`](../../../symbols/23.md#sym-23d692f07a3fb646a8e54fcd2dc724f4ea2ed2c6)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L96-L99) `inline const NavigationPath::WAYPOINT& NavigationPath::StartPoint()const` → [`StartPoint`](../../../symbols/4c.md#sym-4cb0ac6b3efa3e45b3e9b23e82630fea4d241985)
- [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L101-L104) `inline const NavigationPath::WAYPOINT& NavigationPath::EndPoint()const` → [`EndPoint`](../../../symbols/0c.md#sym-0c94889e05730fcf9f740d984bd1f183f83f770c)
- [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L106-L109) `inline NavigationPath::WAYPOINT_LIST& NavigationPath::WaypointList()` → [`WaypointList`](../../../symbols/e5.md#sym-e5d2c46a5d0846756c9436c6a7e57f21f79251f7)
- [L111–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L111-L150) `inline NavigationPath::WayPointID NavigationPath::GetFurthestVisibleWayPoint(const WayPointID& VantagePoint)const` → [`GetFurthestVisibleWayPoint`](../../../symbols/2b.md#sym-2bc68290b0cc70634e768e8ac6a3b5ccf56f151a)

### NavigationPath::NavigationPath — [L50–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L50-L52)

`inline NavigationPath::NavigationPath()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### NavigationPath::~NavigationPath — [L54–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L54-L56)

`inline NavigationPath::~NavigationPath()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### NavigationPath::Clear — [L58–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L58-L61)

`inline void NavigationPath::Clear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L60) **call_expression** `m_WaypointList.clear()`

### NavigationPath::Setup — [L63–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L63-L74)

`inline void NavigationPath::Setup(NavigationMesh* Parent, const D3DXVECTOR3& StartPoint, DWORD StartID, const D3DXVECTOR3& EndPoint, DWORD EndID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L65) **call_expression** `m_WaypointList.clear()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L67) **assignment_expression** `m_Parent = Parent`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L68) **assignment_expression** `m_StartPoint.Position = StartPoint`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L69) **assignment_expression** `m_StartPoint.CellID = StartID`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L70) **assignment_expression** `m_EndPoint.Position = EndPoint`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L71) **assignment_expression** `m_EndPoint.CellID = EndID`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L73) **call_expression** `m_WaypointList.push_back(m_StartPoint)`

### NavigationPath::AddWayPoint — [L76–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L76-L84)

`inline void NavigationPath::AddWayPoint(const D3DXVECTOR3& Point, DWORD CellID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L80) **assignment_expression** `NewPoint.Position = Point`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L81) **assignment_expression** `NewPoint.CellID = CellID`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L83) **call_expression** `m_WaypointList.push_back(NewPoint)`

### NavigationPath::EndPath — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L86-L89)

`inline void NavigationPath::EndPath()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L88) **call_expression** `m_WaypointList.push_back(m_EndPoint)`

### NavigationPath::Parent — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L91-L94)

`inline NavigationMesh* NavigationPath::Parent()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L93) **return_statement** `return(m_Parent);`

### NavigationPath::StartPoint — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L96-L99)

`inline const NavigationPath::WAYPOINT& NavigationPath::StartPoint()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L98) **return_statement** `return(m_StartPoint);`

### NavigationPath::EndPoint — [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L101-L104)

`inline const NavigationPath::WAYPOINT& NavigationPath::EndPoint()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L103) **return_statement** `return(m_EndPoint);`

### NavigationPath::WaypointList — [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L106-L109)

`inline NavigationPath::WAYPOINT_LIST& NavigationPath::WaypointList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L108) **return_statement** `return(m_WaypointList);`

### NavigationPath::GetFurthestVisibleWayPoint — [L111–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L111-L150)

`inline NavigationPath::WayPointID NavigationPath::GetFurthestVisibleWayPoint(const WayPointID& VantagePoint)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L118) **binary_expression** `VantagePoint == m_WaypointList.end()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L118) **call_expression** `m_WaypointList.end()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L118) **if_statement** `if (VantagePoint == m_WaypointList.end())`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L120) **return_statement** `return(VantagePoint);`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L125) **init_declarator** `& Vantage = *VantagePoint`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L126) **init_declarator** `TestWaypoint = VantagePoint`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L127) **update_expression** `++TestWaypoint`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L130) **binary_expression** `TestWaypoint == m_WaypointList.end()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L130) **call_expression** `m_WaypointList.end()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L130) **if_statement** `if (TestWaypoint == m_WaypointList.end())`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L132) **return_statement** `return(TestWaypoint);`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L136) **init_declarator** `VisibleWaypoint = TestWaypoint`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L137) **update_expression** `++TestWaypoint`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L139) **binary_expression** `TestWaypoint != m_WaypointList.end()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L139) **call_expression** `m_WaypointList.end()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L139) **while_statement** `while (TestWaypoint != m_WaypointList.end())`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L141) **init_declarator** `& Test = *TestWaypoint`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L142) **call_expression** `m_Parent->LineOfSightTest(Vantage.CellID, Vantage.Position, Test.CellID, Test.Position)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L142) **if_statement** `if (!m_Parent->LineOfSightTest(Vantage.CellID, Vantage.Position, Test.CellID, Test.Position))`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L142) **unary_expression** `!m_Parent->LineOfSightTest(Vantage.CellID, Vantage.Position, Test.CellID, Test.Position)`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L144) **return_statement** `return(VisibleWaypoint);`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L146) **assignment_expression** `VisibleWaypoint = TestWaypoint`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L147) **update_expression** `++TestWaypoint`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L149) **return_statement** `return(VisibleWaypoint);`

## Call-name cross-reference candidates
- [`LineOfSightTest`](../../../symbols/d2.md#sym-d24c1cff5fe8e5d71c867d3b22849823f2104690): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L142)
- [`clear`](../../../symbols/16.md#sym-168cbb2ea52b9e34d271accecfa7d7951e948a99): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L60), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L65)
- [`end`](../../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L118), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L130), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L139)
- [`push_back`](../../../symbols/1f.md#sym-1f89f3103b6ade7028ab38d41f8e2ebe6152f8e0): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L73), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L83), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L88)

## Lexical fallback (review macro or parser coverage)
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L27) `void Setup(NavigationMesh* Parent, const D3DXVECTOR3& StartPoint, DWORD StartID, const D3DXVECTOR3& EndPoint, DWORD EndID);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L31) `NavigationMesh* Parent()const;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L38) `NavigationMesh* m_Parent;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L63) `inline void NavigationPath::Setup(NavigationMesh* Parent, const D3DXVECTOR3& StartPoint, DWORD StartID, const D3DXVECTOR3& EndPoint, DWORD EndID)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationpath.h#L91) `inline NavigationMesh* NavigationPath::Parent()const`
