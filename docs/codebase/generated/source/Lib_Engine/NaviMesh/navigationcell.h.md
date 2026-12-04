# RanSource/Lib_Engine/NaviMesh/navigationcell.h

Source: [RanSource/Lib_Engine/NaviMesh/navigationcell.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h)

- Encoding: `cp949`; lines: 442
- Parsed function definitions: 19; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L3) `plane.h` — relative-exact: [RanSource/Lib_Engine/NaviMesh/plane.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/plane.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L5) `line2d.h` — relative-exact: [RanSource/Lib_Engine/NaviMesh/line2d.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/line2d.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L2-L3) **preproc_def** `#define NAVIGATIONCELL_H`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L8) **class_specifier** `NavigationHeap`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L9) **class_specifier** `CSerialFile`
- [L23–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L23-L129) **class_specifier** `NavigationCell`
- [L28–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L28-L33) **enum_specifier** `CELL_VERT`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L30) **enumerator** `VERT_A = 0`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L31) **enumerator** `VERT_B`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L32) **enumerator** `VERT_C`
- [L35–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L35-L40) **enum_specifier** `CELL_SIDE`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L37) **enumerator** `SIDE_AB = 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L38) **enumerator** `SIDE_BC`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L39) **enumerator** `SIDE_CA`
- [L42–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L42-L47) **enum_specifier** `PATH_RESULT`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L44) **enumerator** `NO_RELATIONSHIP`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L45) **enumerator** `ENDING_CELL`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L46) **enumerator** `EXITING_CELL`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L51) **declaration** `NavigationCell();`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L53) **declaration** `~NavigationCell();`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L56) **field_declaration** `NavigationCell& operator=( const NavigationCell& Src);`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L59) **field_declaration** `HRESULT Initialize ( D3DXVECTOR3 *pNaviVertex, const DWORD& PointA, const DWORD& PointB, const DWORD& PointC, const DWORD& CellID );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L60) **field_declaration** `HRESULT ComputeCellData ( D3DXVECTOR3 *pNaviVertex );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L61) **field_declaration** `bool RequestLink(const DWORD& PointA, const DWORD& PointB, NavigationCell* Caller, D3DXVECTOR3 *pNaviVertex);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L62) **field_declaration** `void SetLink(CELL_SIDE Side, NavigationCell* Caller);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L64) **field_declaration** `PATH_RESULT ClassifyPathToCell(const Line2D& MotionPath, NavigationCell** pNextCell, CELL_SIDE& Side, D3DXVECTOR2* pPointOfIntersection)const;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L66) **field_declaration** `void ProjectPathOnCellWall(CELL_SIDE SideNumber, Line2D& MotionPath)const;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L68) **field_declaration** `void MapVectorHeightToCell(D3DXVECTOR3& MotionPoint)const;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L70) **field_declaration** `bool ForcePointToCellCollumn(D3DXVECTOR3& TestPoint)const;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L71) **field_declaration** `bool ForcePointToCellCollumn(D3DXVECTOR2& TestPoint)const;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L72) **field_declaration** `bool ForcePointToWallInterior(CELL_SIDE SideNumber, D3DXVECTOR2& TestPoint)const;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L73) **field_declaration** `bool ForcePointToWallInterior(CELL_SIDE SideNumber, D3DXVECTOR3& TestPoint)const;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L75) **field_declaration** `bool ProcessCell(NavigationHeap* pHeap);`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L76) **field_declaration** `bool QueryForPath(NavigationHeap* pHeap, NavigationCell* Caller, float arrivalcost);`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L80) **field_declaration** `bool IsPointInCellCollumn(const D3DXVECTOR3& TestPoint)const;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L81) **field_declaration** `bool IsPointInCellCollumn(const D3DXVECTOR2& TestPoint)const;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L82) **field_declaration** `const DWORD& Vertex(int Vert)const;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L83) **field_declaration** `const D3DXVECTOR3& CenterPoint()const;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L84) **field_declaration** `NavigationCell* Link(int Side)const;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L86) **field_declaration** `const D3DXVECTOR3& Normal() const;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L87) **field_declaration** `const D3DXVECTOR3& LinkPoint()const;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L89) **field_declaration** `float ArrivalCost()const;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L90) **field_declaration** `float Heuristic()const;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L91) **field_declaration** `float PathfindingCost()const;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L93) **field_declaration** `int ArrivalWall()const;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L94) **field_declaration** `const D3DXVECTOR3 WallMidpoint(int Side)const;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L96) **field_declaration** `const DWORD& CellID () const;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L99) **field_declaration** `void SaveFile ( CSerialFile &SFile );`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L100) **field_declaration** `void LoadFile ( CSerialFile &SFile );`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L105) **field_declaration** `Plane m_CellPlane;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L106) **field_declaration** `D3DXVECTOR3 m_CenterPoint;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L107) **field_declaration** `Line2D m_Side[3];`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L108) **field_declaration** `DWORD m_Vertex[3];`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L111) **field_declaration** `DWORD m_CellID;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L113) **field_declaration** `NavigationCell* m_Link[3];`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L117) **field_declaration** `int m_SessionID;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L118) **field_declaration** `float m_ArrivalCost;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L119) **field_declaration** `float m_Heuristic;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L120) **field_declaration** `bool m_Open;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L121) **field_declaration** `int m_ArrivalWall;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L122) **field_declaration** `D3DXVECTOR3 m_WallMidpoint[3];`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L123) **field_declaration** `float m_WallDistance[3];`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L126) **field_declaration** `void ComputeHeuristic(const D3DXVECTOR3& Goal);`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L1) `#ifndef NAVIGATIONCELL_H`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L2) `#define NAVIGATIONCELL_H`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L441) `#endif`

## Function list
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L52) `inline NavigationCell( const NavigationCell& Src)` → [`NavigationCell`](../../../symbols/6f.md#sym-6fd27692933a5a4c62aa8a752c474c5b43693c3c)
- [L136–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L136-L158) `inline NavigationCell& NavigationCell::operator=( const NavigationCell& Src)` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L168–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L168-L185) `inline HRESULT NavigationCell::Initialize( D3DXVECTOR3 *pNaviVertex, const DWORD& PointA, const DWORD& PointB, const DWORD& PointC, const DWORD& CellID)` → [`Initialize`](../../../symbols/a4.md#sym-a459dff3012da591453989e5860a6fd825f63ce3)
- [L193–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L193-L265) `inline HRESULT NavigationCell::ComputeCellData( D3DXVECTOR3 *pNaviVertex )` → [`ComputeCellData`](../../../symbols/43.md#sym-43f0b0d64e6d5528c36e567406d65e1c8320ca49)
- [L275–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L275-L320) `inline bool NavigationCell::RequestLink(const DWORD& PointA, const DWORD& PointB, NavigationCell* Caller, D3DXVECTOR3 *pNaviVertex)` → [`RequestLink`](../../../symbols/7b.md#sym-7bb507f2cd51aaea79996167d5fa9d3982b50874)
- [L329–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L329-L332) `inline void NavigationCell::SetLink(CELL_SIDE Side, NavigationCell* Caller)` → [`SetLink`](../../../symbols/3f.md#sym-3f3b18ca401df387d92960be18d3a59a8c88671c)
- [L340–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L340-L343) `inline void NavigationCell::MapVectorHeightToCell(D3DXVECTOR3& MotionPoint)const` → [`MapVectorHeightToCell`](../../../symbols/d3.md#sym-d3aa79193ace1ee18e9107651d398b4af2e9baf5)
- [L354–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L354-L370) `inline bool NavigationCell::IsPointInCellCollumn(const D3DXVECTOR2& TestPoint) const` → [`IsPointInCellCollumn`](../../../symbols/be.md#sym-be408d8ddb43a49c60b888418f2729c2d70ea7b3)
- [L379–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L379-L384) `inline bool NavigationCell::IsPointInCellCollumn(const D3DXVECTOR3& TestPoint) const` → [`IsPointInCellCollumn`](../../../symbols/be.md#sym-be408d8ddb43a49c60b888418f2729c2d70ea7b3)
- [L386–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L386-L389) `inline const DWORD& NavigationCell::Vertex(int Vert)const` → [`Vertex`](../../../symbols/e5.md#sym-e5648eccf2ada7509f9293bed38e65578d366748)
- [L391–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L391-L394) `inline const D3DXVECTOR3& NavigationCell::CenterPoint()const` → [`CenterPoint`](../../../symbols/dd.md#sym-ddc8e95e96cb2aaf6bc0cc449643693dc2284629)
- [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L396-L399) `inline NavigationCell* NavigationCell::Link(int Side)const` → [`Link`](../../../symbols/d0.md#sym-d0517071aa376e797705058bbad4b658954b9930)
- [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L401-L404) `inline float NavigationCell::ArrivalCost()const` → [`ArrivalCost`](../../../symbols/55.md#sym-556a10c3f509bb4ab278e6937a8619fca8d94a9a)
- [L406–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L406-L409) `inline float NavigationCell::Heuristic()const` → [`Heuristic`](../../../symbols/fa.md#sym-fa5bae184aa51605e7160c5ce8b166719e3a47bf)
- [L411–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L411-L414) `inline float NavigationCell::PathfindingCost()const` → [`PathfindingCost`](../../../symbols/cf.md#sym-cf0623e700ed699bc657fafa648a74405bdfd1c4)
- [L416–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L416-L419) `inline int NavigationCell::ArrivalWall()const` → [`ArrivalWall`](../../../symbols/b0.md#sym-b07cf52a06f8b93f33daf89f3092a5633002d68a)
- [L421–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L421-L424) `inline const D3DXVECTOR3 NavigationCell::WallMidpoint(int Side)const` → [`WallMidpoint`](../../../symbols/b1.md#sym-b1b830e5e4a42d8760a86363606e0f4d6ef8f9b1)
- [L426–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L426-L430) `inline const D3DXVECTOR3& NavigationCell::Normal() const` → [`Normal`](../../../symbols/45.md#sym-45e118d0563ea8581f830f46e85b60ae714faae4)
- [L432–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L432-L435) `inline const DWORD& NavigationCell::CellID () const` → [`CellID`](../../../symbols/48.md#sym-48be020f57618d5ec8b488e034d374653e3b76a5)

### NavigationCell — [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L52)

`inline NavigationCell( const NavigationCell& Src)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L52) **assignment_expression** `*this = Src`

### NavigationCell::operator= — [L136–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L136-L158)

`inline NavigationCell& NavigationCell::operator=( const NavigationCell& Src)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L138) **binary_expression** `this != &Src`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L138) **if_statement** `if (this != &Src)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L140) **assignment_expression** `m_CellPlane = Src.m_CellPlane`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L141) **assignment_expression** `m_CenterPoint = Src.m_CenterPoint`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L142) **assignment_expression** `m_SessionID= Src.m_SessionID`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L143) **assignment_expression** `m_ArrivalCost= Src.m_ArrivalCost`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L144) **assignment_expression** `m_Heuristic= Src.m_Heuristic`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L145) **assignment_expression** `m_Open= Src.m_Open`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L146) **assignment_expression** `m_ArrivalWall= Src.m_ArrivalWall`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L148) **binary_expression** `i<3`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L148) **for_statement** `for (int i=0;i<3;i++)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L148) **init_declarator** `i=0`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L148) **update_expression** `i++`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L150) **assignment_expression** `m_Vertex[i] = Src.m_Vertex[i]`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L151) **assignment_expression** `m_Side[i] = Src.m_Side[i]`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L152) **assignment_expression** `m_Link[i] = Src.m_Link[i]`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L153) **assignment_expression** `m_WallMidpoint[i] = Src.m_WallMidpoint[i]`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L154) **assignment_expression** `m_WallDistance[i] = Src.m_WallDistance[i]`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L157) **return_statement** `return (*this);`

### NavigationCell::Initialize — [L168–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L168-L185)

`inline HRESULT NavigationCell::Initialize( D3DXVECTOR3 *pNaviVertex, const DWORD& PointA, const DWORD& PointB, const DWORD& PointC, const DWORD& CellID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L171) **assignment_expression** `m_CellID = CellID`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L174) **assignment_expression** `m_Vertex[VERT_A] = PointA`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L175) **assignment_expression** `m_Vertex[VERT_B] = PointB`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L176) **assignment_expression** `m_Vertex[VERT_C] = PointC`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L179) **assignment_expression** `m_Link[SIDE_AB] = 0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L180) **assignment_expression** `m_Link[SIDE_BC] = 0`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L181) **assignment_expression** `m_Link[SIDE_CA] = 0`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L184) **call_expression** `ComputeCellData ( pNaviVertex )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L184) **return_statement** `return ComputeCellData ( pNaviVertex );`

### NavigationCell::ComputeCellData — [L193–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L193-L265)

`inline HRESULT NavigationCell::ComputeCellData( D3DXVECTOR3 *pNaviVertex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L199) **assignment_expression** `RealVertex[VERT_A] = pNaviVertex[m_Vertex[VERT_A]]`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L200) **assignment_expression** `RealVertex[VERT_B] = pNaviVertex[m_Vertex[VERT_B]]`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L201) **assignment_expression** `RealVertex[VERT_C] = pNaviVertex[m_Vertex[VERT_C]]`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L205) **init_declarator** `Point1(RealVertex[VERT_A].x,RealVertex[VERT_A].z)`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L206) **init_declarator** `Point2(RealVertex[VERT_B].x,RealVertex[VERT_B].z)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L207) **init_declarator** `Point3(RealVertex[VERT_C].x,RealVertex[VERT_C].z)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L210) **call_expression** `m_Side[SIDE_AB].SetPoints(Point1,Point2)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L211) **call_expression** `m_Side[SIDE_BC].SetPoints(Point2,Point3)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L212) **call_expression** `m_Side[SIDE_CA].SetPoints(Point3,Point1)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L214) **call_expression** `m_CellPlane.Set(RealVertex[VERT_A],RealVertex[VERT_B],RealVertex[VERT_C])`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L217) **assignment_expression** `m_CenterPoint.x=((RealVertex[VERT_A].x + RealVertex[VERT_B].x + RealVertex[VERT_C].x)/3)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L217) **binary_expression** `(RealVertex[VERT_A].x + RealVertex[VERT_B].x + RealVertex[VERT_C].x)/3`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L217) **binary_expression** `RealVertex[VERT_A].x + RealVertex[VERT_B].x`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L217) **binary_expression** `RealVertex[VERT_A].x + RealVertex[VERT_B].x + RealVertex[VERT_C].x`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L218) **assignment_expression** `m_CenterPoint.y=((RealVertex[VERT_A].y + RealVertex[VERT_B].y + RealVertex[VERT_C].y)/3)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L218) **binary_expression** `(RealVertex[VERT_A].y + RealVertex[VERT_B].y + RealVertex[VERT_C].y)/3`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L218) **binary_expression** `RealVertex[VERT_A].y + RealVertex[VERT_B].y`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L218) **binary_expression** `RealVertex[VERT_A].y + RealVertex[VERT_B].y + RealVertex[VERT_C].y`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L219) **assignment_expression** `m_CenterPoint.z=((RealVertex[VERT_A].z + RealVertex[VERT_B].z + RealVertex[VERT_C].z)/3)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L219) **binary_expression** `(RealVertex[VERT_A].z + RealVertex[VERT_B].z + RealVertex[VERT_C].z)/3`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L219) **binary_expression** `RealVertex[VERT_A].z + RealVertex[VERT_B].z`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L219) **binary_expression** `RealVertex[VERT_A].z + RealVertex[VERT_B].z + RealVertex[VERT_C].z`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L222) **assignment_expression** `m_WallMidpoint[0].x = (RealVertex[VERT_A].x + RealVertex[VERT_B].x)/2.0f`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L222) **binary_expression** `(RealVertex[VERT_A].x + RealVertex[VERT_B].x)/2.0f`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L222) **binary_expression** `RealVertex[VERT_A].x + RealVertex[VERT_B].x`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L223) **assignment_expression** `m_WallMidpoint[0].y = (RealVertex[VERT_A].y + RealVertex[VERT_B].y)/2.0f`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L223) **binary_expression** `(RealVertex[VERT_A].y + RealVertex[VERT_B].y)/2.0f`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L223) **binary_expression** `RealVertex[VERT_A].y + RealVertex[VERT_B].y`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L224) **assignment_expression** `m_WallMidpoint[0].z = (RealVertex[VERT_A].z + RealVertex[VERT_B].z)/2.0f`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L224) **binary_expression** `(RealVertex[VERT_A].z + RealVertex[VERT_B].z)/2.0f`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L224) **binary_expression** `RealVertex[VERT_A].z + RealVertex[VERT_B].z`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L226) **assignment_expression** `m_WallMidpoint[1].x = (RealVertex[VERT_C].x + RealVertex[VERT_B].x)/2.0f`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L226) **binary_expression** `(RealVertex[VERT_C].x + RealVertex[VERT_B].x)/2.0f`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L226) **binary_expression** `RealVertex[VERT_C].x + RealVertex[VERT_B].x`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L227) **assignment_expression** `m_WallMidpoint[1].y = (RealVertex[VERT_C].y + RealVertex[VERT_B].y)/2.0f`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L227) **binary_expression** `(RealVertex[VERT_C].y + RealVertex[VERT_B].y)/2.0f`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L227) **binary_expression** `RealVertex[VERT_C].y + RealVertex[VERT_B].y`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L228) **assignment_expression** `m_WallMidpoint[1].z = (RealVertex[VERT_C].z + RealVertex[VERT_B].z)/2.0f`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L228) **binary_expression** `(RealVertex[VERT_C].z + RealVertex[VERT_B].z)/2.0f`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L228) **binary_expression** `RealVertex[VERT_C].z + RealVertex[VERT_B].z`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L230) **assignment_expression** `m_WallMidpoint[2].x = (RealVertex[VERT_C].x + RealVertex[VERT_A].x)/2.0f`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L230) **binary_expression** `(RealVertex[VERT_C].x + RealVertex[VERT_A].x)/2.0f`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L230) **binary_expression** `RealVertex[VERT_C].x + RealVertex[VERT_A].x`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L231) **assignment_expression** `m_WallMidpoint[2].y = (RealVertex[VERT_C].y + RealVertex[VERT_A].y)/2.0f`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L231) **binary_expression** `(RealVertex[VERT_C].y + RealVertex[VERT_A].y)/2.0f`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L231) **binary_expression** `RealVertex[VERT_C].y + RealVertex[VERT_A].y`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L232) **assignment_expression** `m_WallMidpoint[2].z = (RealVertex[VERT_C].z + RealVertex[VERT_A].z)/2.0f`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L232) **binary_expression** `(RealVertex[VERT_C].z + RealVertex[VERT_A].z)/2.0f`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L232) **binary_expression** `RealVertex[VERT_C].z + RealVertex[VERT_A].z`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L236) **assignment_expression** `WallVector = m_WallMidpoint[0] - m_WallMidpoint[1]`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L236) **binary_expression** `m_WallMidpoint[0] - m_WallMidpoint[1]`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237) **binary_expression** `WallVector.x * WallVector.x`
- [L237–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237-L238) **binary_expression** `WallVector.x * WallVector.x + WallVector.y * WallVector.y`
- [L237–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237-L239) **assignment_expression** `m_WallDistance[0] = (float)sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L237–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237-L239) **binary_expression** `WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z`
- [L237–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237-L239) **call_expression** `sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L237–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237-L239) **cast_expression** `(float)sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L238) **binary_expression** `WallVector.y * WallVector.y`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L239) **binary_expression** `WallVector.z * WallVector.z`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L242) **assignment_expression** `WallVector = m_WallMidpoint[1] - m_WallMidpoint[2]`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L242) **binary_expression** `m_WallMidpoint[1] - m_WallMidpoint[2]`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243) **binary_expression** `WallVector.x * WallVector.x`
- [L243–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243-L244) **binary_expression** `WallVector.x * WallVector.x + WallVector.y * WallVector.y`
- [L243–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243-L245) **assignment_expression** `m_WallDistance[1] = (float)sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L243–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243-L245) **binary_expression** `WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z`
- [L243–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243-L245) **call_expression** `sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L243–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243-L245) **cast_expression** `(float)sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L244) **binary_expression** `WallVector.y * WallVector.y`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L245) **binary_expression** `WallVector.z * WallVector.z`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L248) **assignment_expression** `WallVector = m_WallMidpoint[2] - m_WallMidpoint[0]`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L248) **binary_expression** `m_WallMidpoint[2] - m_WallMidpoint[0]`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249) **binary_expression** `WallVector.x * WallVector.x`
- [L249–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249-L250) **binary_expression** `WallVector.x * WallVector.x + WallVector.y * WallVector.y`
- [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249-L251) **assignment_expression** `m_WallDistance[2] = (float)sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249-L251) **binary_expression** `WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z`
- [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249-L251) **call_expression** `sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L249–251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249-L251) **cast_expression** `(float)sqrt ( WallVector.x * WallVector.x + WallVector.y * WallVector.y + WallVector.z * WallVector.z )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L250) **binary_expression** `WallVector.y * WallVector.y`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L251) **binary_expression** `WallVector.z * WallVector.z`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L263) **return_statement** `return S_OK;`

### NavigationCell::RequestLink — [L275–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L275-L320)

`inline bool NavigationCell::RequestLink(const DWORD& PointA, const DWORD& PointB, NavigationCell* Caller, D3DXVECTOR3 *pNaviVertex)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L278) **binary_expression** `pNaviVertex[m_Vertex[VERT_A]] == pNaviVertex[PointA]`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L278) **if_statement** `if (pNaviVertex[m_Vertex[VERT_A]] == pNaviVertex[PointA])`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L280) **binary_expression** `pNaviVertex[m_Vertex[VERT_B]] == pNaviVertex[PointB]`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L280) **if_statement** `if (pNaviVertex[m_Vertex[VERT_B]] == pNaviVertex[PointB])`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L282) **assignment_expression** `m_Link[SIDE_AB] = Caller`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L283) **return_statement** `return (true);`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L285) **binary_expression** `pNaviVertex[m_Vertex[VERT_C]] == pNaviVertex[PointB]`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L285) **if_statement** `if (pNaviVertex[m_Vertex[VERT_C]] == pNaviVertex[PointB])`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L287) **assignment_expression** `m_Link[SIDE_CA] = Caller`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L288) **return_statement** `return (true);`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L291) **binary_expression** `pNaviVertex[m_Vertex[VERT_B]] == pNaviVertex[PointA]`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L291) **if_statement** `if (pNaviVertex[m_Vertex[VERT_B]] == pNaviVertex[PointA])`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L293) **binary_expression** `pNaviVertex[m_Vertex[VERT_A]] == pNaviVertex[PointB]`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L293) **if_statement** `if (pNaviVertex[m_Vertex[VERT_A]] == pNaviVertex[PointB])`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L295) **assignment_expression** `m_Link[SIDE_AB] = Caller`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L296) **return_statement** `return (true);`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L298) **binary_expression** `pNaviVertex[m_Vertex[VERT_C]] == pNaviVertex[PointB]`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L298) **if_statement** `if (pNaviVertex[m_Vertex[VERT_C]] == pNaviVertex[PointB])`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L300) **assignment_expression** `m_Link[SIDE_BC] = Caller`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L301) **return_statement** `return (true);`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L304) **binary_expression** `pNaviVertex[m_Vertex[VERT_C]] == pNaviVertex[PointA]`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L304) **if_statement** `if (pNaviVertex[m_Vertex[VERT_C]] == pNaviVertex[PointA])`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L306) **binary_expression** `pNaviVertex[m_Vertex[VERT_A]] == pNaviVertex[PointB]`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L306) **if_statement** `if (pNaviVertex[m_Vertex[VERT_A]] == pNaviVertex[PointB])`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L308) **assignment_expression** `m_Link[SIDE_CA] = Caller`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L309) **return_statement** `return (true);`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L311) **binary_expression** `pNaviVertex[m_Vertex[VERT_B]] == pNaviVertex[PointB]`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L311) **if_statement** `if (pNaviVertex[m_Vertex[VERT_B]] == pNaviVertex[PointB])`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L313) **assignment_expression** `m_Link[SIDE_BC] = Caller`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L314) **return_statement** `return (true);`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L319) **return_statement** `return (false);`

### NavigationCell::SetLink — [L329–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L329-L332)

`inline void NavigationCell::SetLink(CELL_SIDE Side, NavigationCell* Caller)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L331) **assignment_expression** `m_Link[Side] = Caller`

### NavigationCell::MapVectorHeightToCell — [L340–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L340-L343)

`inline void NavigationCell::MapVectorHeightToCell(D3DXVECTOR3& MotionPoint)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L342) **assignment_expression** `MotionPoint.y= m_CellPlane.SolveForY(MotionPoint.x, MotionPoint.z)`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L342) **call_expression** `m_CellPlane.SolveForY(MotionPoint.x, MotionPoint.z)`

### NavigationCell::IsPointInCellCollumn — [L354–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L354-L370)

`inline bool NavigationCell::IsPointInCellCollumn(const D3DXVECTOR2& TestPoint) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L357) **init_declarator** `InteriorCount = 0`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L359) **binary_expression** `i<3`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L359) **for_statement** `for (int i=0;i<3;i++)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L359) **init_declarator** `i=0`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L359) **update_expression** `i++`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L361) **call_expression** `m_Side[i].ClassifyPoint(TestPoint)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L361) **init_declarator** `SideResult = m_Side[i].ClassifyPoint(TestPoint)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L363) **binary_expression** `SideResult != Line2D::LEFT_SIDE`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L363) **if_statement** `if (SideResult != Line2D::LEFT_SIDE)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L365) **update_expression** `InteriorCount++`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L369) **binary_expression** `InteriorCount == 3`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L369) **return_statement** `return (InteriorCount == 3);`

### NavigationCell::IsPointInCellCollumn — [L379–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L379-L384)

`inline bool NavigationCell::IsPointInCellCollumn(const D3DXVECTOR3& TestPoint) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L381) **init_declarator** `TestPoint2D(TestPoint.x,TestPoint.z)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L383) **call_expression** `IsPointInCellCollumn(TestPoint2D)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L383) **return_statement** `return (IsPointInCellCollumn(TestPoint2D));`

### NavigationCell::Vertex — [L386–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L386-L389)

`inline const DWORD& NavigationCell::Vertex(int Vert)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L388) **return_statement** `return(m_Vertex[Vert]);`

### NavigationCell::CenterPoint — [L391–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L391-L394)

`inline const D3DXVECTOR3& NavigationCell::CenterPoint()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L393) **return_statement** `return(m_CenterPoint);`

### NavigationCell::Link — [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L396-L399)

`inline NavigationCell* NavigationCell::Link(int Side)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L398) **return_statement** `return(m_Link[Side]);`

### NavigationCell::ArrivalCost — [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L401-L404)

`inline float NavigationCell::ArrivalCost()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L403) **return_statement** `return(m_ArrivalCost);`

### NavigationCell::Heuristic — [L406–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L406-L409)

`inline float NavigationCell::Heuristic()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L408) **return_statement** `return(m_Heuristic);`

### NavigationCell::PathfindingCost — [L411–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L411-L414)

`inline float NavigationCell::PathfindingCost()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L413) **binary_expression** `m_ArrivalCost + m_Heuristic`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L413) **return_statement** `return(m_ArrivalCost + m_Heuristic);`

### NavigationCell::ArrivalWall — [L416–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L416-L419)

`inline int NavigationCell::ArrivalWall()const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L418) **return_statement** `return(m_ArrivalWall);`

### NavigationCell::WallMidpoint — [L421–424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L421-L424)

`inline const D3DXVECTOR3 NavigationCell::WallMidpoint(int Side)const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L423) **return_statement** `return(m_WallMidpoint[Side]);`

### NavigationCell::Normal — [L426–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L426-L430)

`inline const D3DXVECTOR3& NavigationCell::Normal() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L429) **call_expression** `m_CellPlane.Normal()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L429) **return_statement** `return (m_CellPlane.Normal());`

### NavigationCell::CellID — [L432–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L432-L435)

`inline const DWORD& NavigationCell::CellID () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L434) **return_statement** `return (m_CellID);`

## Call-name cross-reference candidates
- [`ClassifyPoint`](../../../symbols/40.md#sym-40ace65cca0f9b6bc4aaf8d680e756f8c8eb9564): [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L361)
- [`ComputeCellData`](../../../symbols/43.md#sym-43f0b0d64e6d5528c36e567406d65e1c8320ca49): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L184)
- [`IsPointInCellCollumn`](../../../symbols/be.md#sym-be408d8ddb43a49c60b888418f2729c2d70ea7b3): [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L383)
- [`Normal`](../../../symbols/45.md#sym-45e118d0563ea8581f830f46e85b60ae714faae4): [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L429)
- [`Set`](../../../symbols/44.md#sym-448ab73ba1c21e671e218fb91f2644c834f0c16f): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L214)
- [`SetPoints`](../../../symbols/f1.md#sym-f19dd0de1a976c3b5716697c8b2883c9481f01aa): [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L210), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L211), [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L212)
- [`SolveForY`](../../../symbols/c1.md#sym-c14e142da9e0f90c794f307f078d0fc360a3509c): [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L342)
- [`sqrt`](../../../symbols/72.md#sym-72f3153cdbbfbaaca9285b4d7d97df1c90194172): [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L237), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L243), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L249)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L30) `VERT_A = 0,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L37) `SIDE_AB = 0,`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L59) `HRESULT Initialize ( D3DXVECTOR3 *pNaviVertex, const DWORD& PointA, const DWORD& PointB, const DWORD& PointC, const DWORD& CellID );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L60) `HRESULT ComputeCellData ( D3DXVECTOR3 *pNaviVertex );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L61) `bool RequestLink(const DWORD& PointA, const DWORD& PointB, NavigationCell* Caller, D3DXVECTOR3 *pNaviVertex);`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L62) `void SetLink(CELL_SIDE Side, NavigationCell* Caller);`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L64) `PATH_RESULT ClassifyPathToCell(const Line2D& MotionPath, NavigationCell** pNextCell, CELL_SIDE& Side, D3DXVECTOR2* pPointOfIntersection)const;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L75) `bool ProcessCell(NavigationHeap* pHeap);`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L76) `bool QueryForPath(NavigationHeap* pHeap, NavigationCell* Caller, float arrivalcost);`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L84) `NavigationCell* Link(int Side)const;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L113) `NavigationCell* m_Link[3];`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L168) `inline HRESULT NavigationCell::Initialize( D3DXVECTOR3 *pNaviVertex, const DWORD& PointA, const DWORD& PointB, const DWORD& PointC, const DWORD& CellID)`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L193) `inline HRESULT NavigationCell::ComputeCellData( D3DXVECTOR3 *pNaviVertex )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L275) `inline bool NavigationCell::RequestLink(const DWORD& PointA, const DWORD& PointB, NavigationCell* Caller, D3DXVECTOR3 *pNaviVertex)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L329) `inline void NavigationCell::SetLink(CELL_SIDE Side, NavigationCell* Caller)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/NaviMesh/navigationcell.h#L396) `inline NavigationCell* NavigationCell::Link(int Side)const`
