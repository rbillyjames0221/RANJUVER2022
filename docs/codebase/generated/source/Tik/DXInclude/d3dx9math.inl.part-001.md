# RanSource/Tik/DXInclude/d3dx9math.inl — part 1

[Back to file index](d3dx9math.inl.md)

## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L11-L12) **preproc_def** `#define __D3DX9MATH_INL__`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L111) **declaration** `D3DXINLINE D3DXVECTOR2`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L119) **declaration** `D3DXINLINE D3DXVECTOR2`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L326) **declaration** `D3DXINLINE D3DXVECTOR3`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L335) **declaration** `D3DXINLINE D3DXVECTOR3`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L562) **declaration** `D3DXINLINE D3DXVECTOR4`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L572) **declaration** `D3DXINLINE D3DXVECTOR4`
- [L974–984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L974-L984) **declaration** `D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( FLOAT _11, FLOAT _12, FLOAT _13, FLOAT _14, FLOAT _21, FLOAT _22, FLOAT _23, FLOAT _24, FLOAT _31, FLOAT _32, FLOAT _33, FLOAT _34, FLOAT _41, FLOAT _42, FLOAT _43, FLOAT _44 ) : D3DXMATRIX(_11, _12, _13, _14, _21, _22, _23, _24, _31, _32, _33, _34, _41, _42, _43, _44) { }`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1034) **declaration** `D3DXINLINE _D3DXMATRIXA16`
- [L1096](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1096) **declaration** `D3DXINLINE D3DXQUATERNION`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1106) **declaration** `D3DXINLINE D3DXQUATERNION`
- [L1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1116) **declaration** `D3DXINLINE D3DXQUATERNION`


## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L10) `#ifndef __D3DX9MATH_INL__`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L11) `#define __D3DX9MATH_INL__`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L20) `#ifdef __cplusplus`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L68) `#ifdef D3DX_DEBUG`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L71) `#endif`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L80) `#ifdef D3DX_DEBUG`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L83) `#endif`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L212) `#ifdef D3DX_DEBUG`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L215) `#endif`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L223) `#ifdef D3DX_DEBUG`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L226) `#endif`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L273) `#ifdef D3DX_DEBUG`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L276) `#endif`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L294) `#ifdef D3DX_DEBUG`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L297) `#endif`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L433) `#ifdef D3DX_DEBUG`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L436) `#endif`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L452) `#ifdef D3DX_DEBUG`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L455) `#endif`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L506) `#ifdef D3DX_DEBUG`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L509) `#endif`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L520) `#ifdef D3DX_DEBUG`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L523) `#endif`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L672) `#ifdef D3DX_DEBUG`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L675) `#endif`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L683) `#ifdef D3DX_DEBUG`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L686) `#endif`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L747) `#ifdef D3DX_DEBUG`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L750) `#endif`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L764) `#ifdef D3DX_DEBUG`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L767) `#endif`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1049) `#ifdef D3DX_DEBUG`
- [L1052](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1052) `#endif`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1063) `#ifdef D3DX_DEBUG`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1066) `#endif`
- [L1222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1222) `#ifdef D3DX_DEBUG`
- [L1225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1225) `#endif`
- [L1236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1236) `#ifdef D3DX_DEBUG`
- [L1239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1239) `#endif`
- [L1357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1357) `#ifdef D3DX_DEBUG`
- [L1360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1360) `#endif`
- [L1371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1371) `#ifdef D3DX_DEBUG`
- [L1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1374) `#endif`
- [L1554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1554) `#endif`
- [L1572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1572) `#ifdef D3DX_DEBUG`
- [L1575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1575) `#endif`
- [L1577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1577) `#ifdef __cplusplus`
- [L1579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1579) `#else`
- [L1581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1581) `#endif`
- [L1587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1587) `#ifdef D3DX_DEBUG`
- [L1590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1590) `#endif`
- [L1598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1598) `#ifdef D3DX_DEBUG`
- [L1601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1601) `#endif`
- [L1609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1609) `#ifdef D3DX_DEBUG`
- [L1612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1612) `#endif`
- [L1620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1620) `#ifdef D3DX_DEBUG`
- [L1623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1623) `#endif`
- [L1633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1633) `#ifdef D3DX_DEBUG`
- [L1636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1636) `#endif`
- [L1646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1646) `#ifdef D3DX_DEBUG`
- [L1649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1649) `#endif`
- [L1659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1659) `#ifdef D3DX_DEBUG`
- [L1662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1662) `#endif`
- [L1672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1672) `#ifdef D3DX_DEBUG`
- [L1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1675) `#endif`
- [L1686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1686) `#ifdef D3DX_DEBUG`
- [L1689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1689) `#endif`
- [L1704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1704) `#ifdef D3DX_DEBUG`
- [L1707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1707) `#endif`
- [L1709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1709) `#ifdef __cplusplus`
- [L1711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1711) `#else`
- [L1713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1713) `#endif`
- [L1719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1719) `#ifdef D3DX_DEBUG`
- [L1722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1722) `#endif`
- [L1730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1730) `#ifdef D3DX_DEBUG`
- [L1733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1733) `#endif`
- [L1743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1743) `#ifdef D3DX_DEBUG`
- [L1746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1746) `#endif`
- [L1759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1759) `#ifdef D3DX_DEBUG`
- [L1762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1762) `#endif`
- [L1773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1773) `#ifdef D3DX_DEBUG`
- [L1776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1776) `#endif`
- [L1787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1787) `#ifdef D3DX_DEBUG`
- [L1790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1790) `#endif`
- [L1801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1801) `#ifdef D3DX_DEBUG`
- [L1804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1804) `#endif`
- [L1815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1815) `#ifdef D3DX_DEBUG`
- [L1818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1818) `#endif`
- [L1830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1830) `#ifdef D3DX_DEBUG`
- [L1833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1833) `#endif`
- [L1849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1849) `#ifdef D3DX_DEBUG`
- [L1852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1852) `#endif`
- [L1854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1854) `#ifdef __cplusplus`
- [L1856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1856) `#else`
- [L1858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1858) `#endif`
- [L1864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1864) `#ifdef D3DX_DEBUG`
- [L1867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1867) `#endif`
- [L1875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1875) `#ifdef D3DX_DEBUG`
- [L1878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1878) `#endif`
- [L1886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1886) `#ifdef D3DX_DEBUG`
- [L1889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1889) `#endif`
- [L1901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1901) `#ifdef D3DX_DEBUG`
- [L1904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1904) `#endif`
- [L1916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1916) `#ifdef D3DX_DEBUG`
- [L1919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1919) `#endif`
- [L1931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1931) `#ifdef D3DX_DEBUG`
- [L1934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1934) `#endif`
- [L1946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1946) `#ifdef D3DX_DEBUG`
- [L1949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1949) `#endif`
- [L1962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1962) `#ifdef D3DX_DEBUG`
- [L1965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1965) `#endif`
- [L1982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1982) `#ifdef D3DX_DEBUG`
- [L1985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1985) `#endif`
- [L2000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2000) `#ifdef D3DX_DEBUG`
- [L2003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2003) `#endif`
- [L2019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2019) `#ifdef D3DX_DEBUG`
- [L2022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2022) `#endif`
- [L2024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2024) `#ifdef __cplusplus`
- [L2026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2026) `#else`
- [L2028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2028) `#endif`
- [L2034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2034) `#ifdef D3DX_DEBUG`
- [L2037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2037) `#endif`
- [L2045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2045) `#ifdef D3DX_DEBUG`
- [L2048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2048) `#endif`
- [L2057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2057) `#ifdef D3DX_DEBUG`
- [L2060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2060) `#endif`
- [L2070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2070) `#ifdef D3DX_DEBUG`
- [L2073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2073) `#endif`
- [L2082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2082) `#ifdef D3DX_DEBUG`
- [L2085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2085) `#endif`
- [L2102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2102) `#ifdef D3DX_DEBUG`
- [L2105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2105) `#endif`
- [L2113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2113) `#ifdef D3DX_DEBUG`
- [L2116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2116) `#endif`
- [L2124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2124) `#ifdef D3DX_DEBUG`
- [L2127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2127) `#endif`
- [L2135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2135) `#ifdef D3DX_DEBUG`
- [L2138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2138) `#endif`
- [L2155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2155) `#ifdef D3DX_DEBUG`
- [L2158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2158) `#endif`
- [L2170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2170) `#ifdef D3DX_DEBUG`
- [L2173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2173) `#endif`
- [L2185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2185) `#ifdef D3DX_DEBUG`
- [L2188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2188) `#endif`
- [L2200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2200) `#ifdef D3DX_DEBUG`
- [L2203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2203) `#endif`
- [L2215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2215) `#ifdef D3DX_DEBUG`
- [L2218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2218) `#endif`
- [L2230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2230) `#ifdef D3DX_DEBUG`
- [L2233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2233) `#endif`
- [L2243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2243) `#endif`


## Function list
- [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L26-L30) `D3DXINLINE D3DXFLOAT16::D3DXFLOAT16( FLOAT f )` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L32-L36) `D3DXINLINE D3DXFLOAT16::D3DXFLOAT16( CONST D3DXFLOAT16& f )` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L39–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L39-L45) `D3DXINLINE D3DXFLOAT16::operator FLOAT ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L48–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L48-L52) `D3DXINLINE BOOL D3DXFLOAT16::operator == ( CONST D3DXFLOAT16& f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L54-L58) `D3DXINLINE BOOL D3DXFLOAT16::operator != ( CONST D3DXFLOAT16& f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L65–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L65-L75) `D3DXINLINE D3DXVECTOR2::D3DXVECTOR2( CONST FLOAT *pf )` → [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18)
- [L77–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L77-L86) `D3DXINLINE D3DXVECTOR2::D3DXVECTOR2( CONST D3DXFLOAT16 *pf )` → [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18)
- [L88–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L88-L93) `D3DXINLINE D3DXVECTOR2::D3DXVECTOR2( FLOAT fx, FLOAT fy )` → [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18)
- [L97–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L97-L101) `D3DXINLINE D3DXVECTOR2::operator FLOAT* ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L103–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L103-L107) `D3DXINLINE D3DXVECTOR2::operator CONST FLOAT* () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L127-L133) `D3DXINLINE D3DXVECTOR2& D3DXVECTOR2::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L135–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L135-L142) `D3DXINLINE D3DXVECTOR2& D3DXVECTOR2::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L146–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L146-L150) `D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L152–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L152-L156) `D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L160–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L160-L164) `D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator + ( CONST D3DXVECTOR2& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L166–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L166-L170) `D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator - ( CONST D3DXVECTOR2& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L172–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L172-L176) `D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L178-L183) `D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L185-L189) `D3DXINLINE D3DXVECTOR2 operator * ( FLOAT f, CONST D3DXVECTOR2& v )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L191–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L191-L195) `D3DXINLINE BOOL D3DXVECTOR2::operator == ( CONST D3DXVECTOR2& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L197–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L197-L201) `D3DXINLINE BOOL D3DXVECTOR2::operator != ( CONST D3DXVECTOR2& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L209–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L209-L218) `D3DXINLINE D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST FLOAT *pf )` → [`D3DXVECTOR2_16F`](../../../symbols/c6.md#sym-c68d1f1f9042e19666e8654f2e7de88cd42fe9d3)
- [L220–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L220-L229) `D3DXINLINE D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST D3DXFLOAT16 *pf )` → [`D3DXVECTOR2_16F`](../../../symbols/c6.md#sym-c68d1f1f9042e19666e8654f2e7de88cd42fe9d3)
- [L231–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L231-L236) `D3DXINLINE D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST D3DXFLOAT16 &fx, CONST D3DXFLOAT16 &fy )` → [`D3DXVECTOR2_16F`](../../../symbols/c6.md#sym-c68d1f1f9042e19666e8654f2e7de88cd42fe9d3)
- [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L240-L244) `D3DXINLINE D3DXVECTOR2_16F::operator D3DXFLOAT16* ()` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L246–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L246-L250) `D3DXINLINE D3DXVECTOR2_16F::operator CONST D3DXFLOAT16* () const` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L254–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L254-L258) `D3DXINLINE BOOL D3DXVECTOR2_16F::operator == ( CONST D3DXVECTOR2_16F &v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L260–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L260-L264) `D3DXINLINE BOOL D3DXVECTOR2_16F::operator != ( CONST D3DXVECTOR2_16F &v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L270–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L270-L281) `D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( CONST FLOAT *pf )` → [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e)
- [L283–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L283-L289) `D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( CONST D3DVECTOR& v )` → [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e)
- [L291–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L291-L300) `D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( CONST D3DXFLOAT16 *pf )` → [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e)
- [L302–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L302-L308) `D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( FLOAT fx, FLOAT fy, FLOAT fz )` → [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e)
- [L312–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L312-L316) `D3DXINLINE D3DXVECTOR3::operator FLOAT* ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L318–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L318-L322) `D3DXINLINE D3DXVECTOR3::operator CONST FLOAT* () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L344–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L344-L351) `D3DXINLINE D3DXVECTOR3& D3DXVECTOR3::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L353–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L353-L361) `D3DXINLINE D3DXVECTOR3& D3DXVECTOR3::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L365–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L365-L369) `D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L371–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L371-L375) `D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L379–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L379-L383) `D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator + ( CONST D3DXVECTOR3& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L385–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L385-L389) `D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator - ( CONST D3DXVECTOR3& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L391–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L391-L395) `D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L397–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L397-L402) `D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L405–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L405-L409) `D3DXINLINE D3DXVECTOR3 operator * ( FLOAT f, CONST struct D3DXVECTOR3& v )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L412–416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L412-L416) `D3DXINLINE BOOL D3DXVECTOR3::operator == ( CONST D3DXVECTOR3& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L418–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L418-L422) `D3DXINLINE BOOL D3DXVECTOR3::operator != ( CONST D3DXVECTOR3& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L430–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L430-L439) `D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST FLOAT *pf )` → [`D3DXVECTOR3_16F`](../../../symbols/17.md#sym-171472b965849a54a16d853605f03bbe906c1830)
- [L441–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L441-L447) `D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DVECTOR& v )` → [`D3DXVECTOR3_16F`](../../../symbols/17.md#sym-171472b965849a54a16d853605f03bbe906c1830)
- [L449–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L449-L459) `D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DXFLOAT16 *pf )` → [`D3DXVECTOR3_16F`](../../../symbols/17.md#sym-171472b965849a54a16d853605f03bbe906c1830)
- [L461–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L461-L467) `D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DXFLOAT16 &fx, CONST D3DXFLOAT16 &fy, CONST D3DXFLOAT16 &fz )` → [`D3DXVECTOR3_16F`](../../../symbols/17.md#sym-171472b965849a54a16d853605f03bbe906c1830)
- [L471–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L471-L475) `D3DXINLINE D3DXVECTOR3_16F::operator D3DXFLOAT16* ()` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L477–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L477-L481) `D3DXINLINE D3DXVECTOR3_16F::operator CONST D3DXFLOAT16* () const` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L485–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L485-L490) `D3DXINLINE BOOL D3DXVECTOR3_16F::operator == ( CONST D3DXVECTOR3_16F &v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L492–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L492-L497) `D3DXINLINE BOOL D3DXVECTOR3_16F::operator != ( CONST D3DXVECTOR3_16F &v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L503–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L503-L515) `D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( CONST FLOAT *pf )` → [`D3DXVECTOR4`](../../../symbols/4a.md#sym-4afa83b71c434eaf6234b020c1ba5fff37b3918d)
- [L517–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L517-L526) `D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( CONST D3DXFLOAT16 *pf )` → [`D3DXVECTOR4`](../../../symbols/4a.md#sym-4afa83b71c434eaf6234b020c1ba5fff37b3918d)
- [L528–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L528-L535) `D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( CONST D3DVECTOR& v, FLOAT f )` → [`D3DXVECTOR4`](../../../symbols/4a.md#sym-4afa83b71c434eaf6234b020c1ba5fff37b3918d)
- [L537–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L537-L544) `D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( FLOAT fx, FLOAT fy, FLOAT fz, FLOAT fw )` → [`D3DXVECTOR4`](../../../symbols/4a.md#sym-4afa83b71c434eaf6234b020c1ba5fff37b3918d)
- [L548–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L548-L552) `D3DXINLINE D3DXVECTOR4::operator FLOAT* ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L554–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L554-L558) `D3DXINLINE D3DXVECTOR4::operator CONST FLOAT* () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L582–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L582-L590) `D3DXINLINE D3DXVECTOR4& D3DXVECTOR4::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L592–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L592-L601) `D3DXINLINE D3DXVECTOR4& D3DXVECTOR4::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L605–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L605-L609) `D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L611–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L611-L615) `D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L619–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L619-L623) `D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator + ( CONST D3DXVECTOR4& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L625–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L625-L629) `D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator - ( CONST D3DXVECTOR4& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L631–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L631-L635) `D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L637–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L637-L642) `D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L644–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L644-L648) `D3DXINLINE D3DXVECTOR4 operator * ( FLOAT f, CONST D3DXVECTOR4& v )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L651–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L651-L655) `D3DXINLINE BOOL D3DXVECTOR4::operator == ( CONST D3DXVECTOR4& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L657–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L657-L661) `D3DXINLINE BOOL D3DXVECTOR4::operator != ( CONST D3DXVECTOR4& v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L669–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L669-L678) `D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST FLOAT *pf )` → [`D3DXVECTOR4_16F`](../../../symbols/fd.md#sym-fdce592f0168ab4f432895c4db0b952097d8e874)
- [L680–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L680-L690) `D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXFLOAT16 *pf )` → [`D3DXVECTOR4_16F`](../../../symbols/fd.md#sym-fdce592f0168ab4f432895c4db0b952097d8e874)
- [L692–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L692-L699) `D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXVECTOR3_16F& v, CONST D3DXFLOAT16& f )` → [`D3DXVECTOR4_16F`](../../../symbols/fd.md#sym-fdce592f0168ab4f432895c4db0b952097d8e874)
- [L701–708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L701-L708) `D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXFLOAT16 &fx, CONST D3DXFLOAT16 &fy, CONST D3DXFLOAT16 &fz, CONST D3DXFLOAT16 &fw )` → [`D3DXVECTOR4_16F`](../../../symbols/fd.md#sym-fdce592f0168ab4f432895c4db0b952097d8e874)
- [L712–716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L712-L716) `D3DXINLINE D3DXVECTOR4_16F::operator D3DXFLOAT16* ()` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L718–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L718-L722) `D3DXINLINE D3DXVECTOR4_16F::operator CONST D3DXFLOAT16* () const` → [`D3DXFLOAT16`](../../../symbols/43.md#sym-437977f5300cd434a4e62422d2527372f2662701)
- [L726–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L726-L731) `D3DXINLINE BOOL D3DXVECTOR4_16F::operator == ( CONST D3DXVECTOR4_16F &v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L733–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L733-L738) `D3DXINLINE BOOL D3DXVECTOR4_16F::operator != ( CONST D3DXVECTOR4_16F &v ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L744–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L744-L753) `D3DXINLINE D3DXMATRIX::D3DXMATRIX( CONST FLOAT* pf )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L755–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L755-L759) `D3DXINLINE D3DXMATRIX::D3DXMATRIX( CONST D3DMATRIX& mat )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L761–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L761-L770) `D3DXINLINE D3DXMATRIX::D3DXMATRIX( CONST D3DXFLOAT16* pf )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L772–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L772-L782) `D3DXINLINE D3DXMATRIX::D3DXMATRIX( FLOAT f11, FLOAT f12, FLOAT f13, FLOAT f14, FLOAT f21, FLOAT f22, FLOAT f23, FLOAT f24, FLOAT f31, FLOAT f32, FLOAT f33, FLOAT f34, FLOAT f41, FLOAT f42, FLOAT f43, FLOAT f44 )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L787–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L787-L791) `D3DXINLINE FLOAT& D3DXMATRIX::operator () ( UINT iRow, UINT iCol )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L793–797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L793-L797) `D3DXINLINE FLOAT D3DXMATRIX::operator () ( UINT iRow, UINT iCol ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L801–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L801-L805) `D3DXINLINE D3DXMATRIX::operator FLOAT* ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L807–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L807-L811) `D3DXINLINE D3DXMATRIX::operator CONST FLOAT* () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L815–820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L815-L820) `D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator *= ( CONST D3DXMATRIX& mat )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L822–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L822-L830) `D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator += ( CONST D3DXMATRIX& mat )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L832–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L832-L840) `D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator -= ( CONST D3DXMATRIX& mat )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L842–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L842-L850) `D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L852–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L852-L861) `D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L865–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L865-L869) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L871–878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L871-L878) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L882–888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L882-L888) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator * ( CONST D3DXMATRIX& mat ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L890–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L890-L897) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator + ( CONST D3DXMATRIX& mat ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L899–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L899-L906) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator - ( CONST D3DXMATRIX& mat ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L908–915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L908-L915) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L917–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L917-L925) `D3DXINLINE D3DXMATRIX D3DXMATRIX::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L928–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L928-L935) `D3DXINLINE D3DXMATRIX operator * ( FLOAT f, CONST D3DXMATRIX& mat )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L938–942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L938-L942) `D3DXINLINE BOOL D3DXMATRIX::operator == ( CONST D3DXMATRIX& mat ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L944–948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L944-L948) `D3DXINLINE BOOL D3DXMATRIX::operator != ( CONST D3DXMATRIX& mat ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L956–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L956-L960) `D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( CONST FLOAT* f ) : D3DXMATRIX( f )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L962–966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L962-L966) `D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( CONST D3DMATRIX& m ) : D3DXMATRIX( m )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L968–972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L968-L972) `D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( CONST D3DXFLOAT16* f ) : D3DXMATRIX( f )` → [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e)
- [L986–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L986-L997) `D3DXINLINE void* _D3DXMATRIXA16::operator new( size_t s )` → [`new`](../../../symbols/c2.md#sym-c2a6b03f190dfb2b4aa91f8af8d477a9bc3401dc)
- [L999–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L999-L1010) `D3DXINLINE void* _D3DXMATRIXA16::operator new[]( size_t s )` → [`new`](../../../symbols/c2.md#sym-c2a6b03f190dfb2b4aa91f8af8d477a9bc3401dc)
- [L1012–1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1012-L1021) `D3DXINLINE void _D3DXMATRIXA16::operator delete(void* p)` → [`delete`](../../../symbols/94.md#sym-9485989ff514b5106b7738850fd73c23e8c1e3f7)
- [L1023–1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1023-L1032) `D3DXINLINE void _D3DXMATRIXA16::operator delete[](void* p)` → [`delete`](../../../symbols/94.md#sym-9485989ff514b5106b7738850fd73c23e8c1e3f7)
- [L1046–1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1046-L1058) `D3DXINLINE D3DXQUATERNION::D3DXQUATERNION( CONST FLOAT* pf )` → [`D3DXQUATERNION`](../../../symbols/ee.md#sym-ee3bd9258b4efaebc94baa7f4de8046e93de9b01)
- [L1060–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1060-L1069) `D3DXINLINE D3DXQUATERNION::D3DXQUATERNION( CONST D3DXFLOAT16* pf )` → [`D3DXQUATERNION`](../../../symbols/ee.md#sym-ee3bd9258b4efaebc94baa7f4de8046e93de9b01)
- [L1071–1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1071-L1078) `D3DXINLINE D3DXQUATERNION::D3DXQUATERNION( FLOAT fx, FLOAT fy, FLOAT fz, FLOAT fw )` → [`D3DXQUATERNION`](../../../symbols/ee.md#sym-ee3bd9258b4efaebc94baa7f4de8046e93de9b01)
- [L1082–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1082-L1086) `D3DXINLINE D3DXQUATERNION::operator FLOAT* ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L1088–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1088-L1092) `D3DXINLINE D3DXQUATERNION::operator CONST FLOAT* () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L1123–1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1123-L1131) `D3DXINLINE D3DXQUATERNION& D3DXQUATERNION::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1133–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1133-L1142) `D3DXINLINE D3DXQUATERNION& D3DXQUATERNION::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1146–1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1146-L1150) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1152–1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1152-L1156) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1160–1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1160-L1164) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator + ( CONST D3DXQUATERNION& q ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1166–1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1166-L1170) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator - ( CONST D3DXQUATERNION& q ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1172–1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1172-L1178) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator * ( CONST D3DXQUATERNION& q ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1180–1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1180-L1184) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1186–1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1186-L1191) `D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1194–1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1194-L1198) `D3DXINLINE D3DXQUATERNION operator * (FLOAT f, CONST D3DXQUATERNION& q )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1201–1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1201-L1205) `D3DXINLINE BOOL D3DXQUATERNION::operator == ( CONST D3DXQUATERNION& q ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1207–1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1207-L1211) `D3DXINLINE BOOL D3DXQUATERNION::operator != ( CONST D3DXQUATERNION& q ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1219–1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1219-L1231) `D3DXINLINE D3DXPLANE::D3DXPLANE( CONST FLOAT* pf )` → [`D3DXPLANE`](../../../symbols/3e.md#sym-3ed3d215983a5ac4c52be94be2a5ea55a2b0aae4)
- [L1233–1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1233-L1242) `D3DXINLINE D3DXPLANE::D3DXPLANE( CONST D3DXFLOAT16* pf )` → [`D3DXPLANE`](../../../symbols/3e.md#sym-3ed3d215983a5ac4c52be94be2a5ea55a2b0aae4)
- [L1244–1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1244-L1251) `D3DXINLINE D3DXPLANE::D3DXPLANE( FLOAT fa, FLOAT fb, FLOAT fc, FLOAT fd )` → [`D3DXPLANE`](../../../symbols/3e.md#sym-3ed3d215983a5ac4c52be94be2a5ea55a2b0aae4)
- [L1255–1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1255-L1259) `D3DXINLINE D3DXPLANE::operator FLOAT* ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L1261–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1261-L1265) `D3DXINLINE D3DXPLANE::operator CONST FLOAT* () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L1269–1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1269-L1277) `D3DXINLINE D3DXPLANE& D3DXPLANE::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1279–1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1279-L1288) `D3DXINLINE D3DXPLANE& D3DXPLANE::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1292–1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1292-L1296) `D3DXINLINE D3DXPLANE D3DXPLANE::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1298–1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1298-L1302) `D3DXINLINE D3DXPLANE D3DXPLANE::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1306–1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1306-L1310) `D3DXINLINE D3DXPLANE D3DXPLANE::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1312–1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1312-L1317) `D3DXINLINE D3DXPLANE D3DXPLANE::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1319–1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1319-L1323) `D3DXINLINE D3DXPLANE operator * (FLOAT f, CONST D3DXPLANE& p )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1325–1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1325-L1329) `D3DXINLINE BOOL D3DXPLANE::operator == ( CONST D3DXPLANE& p ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1331–1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1331-L1335) `D3DXINLINE BOOL D3DXPLANE::operator != ( CONST D3DXPLANE& p ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1344–1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1344-L1352) `D3DXINLINE D3DXCOLOR::D3DXCOLOR( DWORD dw )` → [`D3DXCOLOR`](../../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547)
- [L1354–1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1354-L1366) `D3DXINLINE D3DXCOLOR::D3DXCOLOR( CONST FLOAT* pf )` → [`D3DXCOLOR`](../../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547)
- [L1368–1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1368-L1377) `D3DXINLINE D3DXCOLOR::D3DXCOLOR( CONST D3DXFLOAT16* pf )` → [`D3DXCOLOR`](../../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547)
- [L1379–1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1379-L1386) `D3DXINLINE D3DXCOLOR::D3DXCOLOR( CONST D3DCOLORVALUE& c )` → [`D3DXCOLOR`](../../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547)
- [L1388–1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1388-L1395) `D3DXINLINE D3DXCOLOR::D3DXCOLOR( FLOAT fr, FLOAT fg, FLOAT fb, FLOAT fa )` → [`D3DXCOLOR`](../../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547)
- [L1399–1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1399-L1408) `D3DXINLINE D3DXCOLOR::operator DWORD () const` → [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a)
- [L1411–1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1411-L1415) `D3DXINLINE D3DXCOLOR::operator FLOAT * ()` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L1417–1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1417-L1421) `D3DXINLINE D3DXCOLOR::operator CONST FLOAT * () const` → [`FLOAT`](../../../symbols/cd.md#sym-cd98ae36981ee80a267c314ec60000c7f9d30870)
- [L1424–1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1424-L1428) `D3DXINLINE D3DXCOLOR::operator D3DCOLORVALUE * ()` → [`D3DCOLORVALUE`](../../../symbols/23.md#sym-237f3a626bec2f84632cda8349455a1b679518c3)
- [L1430–1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1430-L1434) `D3DXINLINE D3DXCOLOR::operator CONST D3DCOLORVALUE * () const` → [`D3DCOLORVALUE`](../../../symbols/23.md#sym-237f3a626bec2f84632cda8349455a1b679518c3)
- [L1437–1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1437-L1441) `D3DXINLINE D3DXCOLOR::operator D3DCOLORVALUE& ()` → [`D3DCOLORVALUE`](../../../symbols/23.md#sym-237f3a626bec2f84632cda8349455a1b679518c3)
- [L1443–1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1443-L1447) `D3DXINLINE D3DXCOLOR::operator CONST D3DCOLORVALUE& () const` → [`D3DCOLORVALUE`](../../../symbols/23.md#sym-237f3a626bec2f84632cda8349455a1b679518c3)
- [L1451–1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1451-L1459) `D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator += ( CONST D3DXCOLOR& c )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1461–1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1461-L1469) `D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator -= ( CONST D3DXCOLOR& c )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1471–1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1471-L1479) `D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator *= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1481–1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1481-L1490) `D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator /= ( FLOAT f )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1494–1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1494-L1498) `D3DXINLINE D3DXCOLOR D3DXCOLOR::operator + () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1500–1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1500-L1504) `D3DXINLINE D3DXCOLOR D3DXCOLOR::operator - () const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1508–1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1508-L1512) `D3DXINLINE D3DXCOLOR D3DXCOLOR::operator + ( CONST D3DXCOLOR& c ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1514–1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1514-L1518) `D3DXINLINE D3DXCOLOR D3DXCOLOR::operator - ( CONST D3DXCOLOR& c ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1520–1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1520-L1524) `D3DXINLINE D3DXCOLOR D3DXCOLOR::operator * ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1526–1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1526-L1531) `D3DXINLINE D3DXCOLOR D3DXCOLOR::operator / ( FLOAT f ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1534–1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1534-L1538) `D3DXINLINE D3DXCOLOR operator * (FLOAT f, CONST D3DXCOLOR& c )` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1541–1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1541-L1545) `D3DXINLINE BOOL D3DXCOLOR::operator == ( CONST D3DXCOLOR& c ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1547–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1547-L1551) `D3DXINLINE BOOL D3DXCOLOR::operator != ( CONST D3DXCOLOR& c ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L1569–1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1569-L1582) `D3DXINLINE FLOAT D3DXVec2Length ( CONST D3DXVECTOR2 *pV )` → [`D3DXVec2Length`](../../../symbols/5e.md#sym-5eeddcb0138a1ef66573c10f14b16643f71f96cf)
- [L1584–1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1584-L1593) `D3DXINLINE FLOAT D3DXVec2LengthSq ( CONST D3DXVECTOR2 *pV )` → [`D3DXVec2LengthSq`](../../../symbols/29.md#sym-29b94703615634b5f9d08cb7562c799dbabe56cf)
- [L1595–1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1595-L1604) `D3DXINLINE FLOAT D3DXVec2Dot ( CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )` → [`D3DXVec2Dot`](../../../symbols/73.md#sym-73a4e2e4d1ed5fe7e2cb3e3e0d95282f6e5f9fe2)
- [L1606–1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1606-L1615) `D3DXINLINE FLOAT D3DXVec2CCW ( CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )` → [`D3DXVec2CCW`](../../../symbols/be.md#sym-be1be98f9061d5fec6b75cd978f9e5297db4a556)
- [L1617–1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1617-L1628) `D3DXINLINE D3DXVECTOR2* D3DXVec2Add ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1630–1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1630-L1641) `D3DXINLINE D3DXVECTOR2* D3DXVec2Subtract ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1643–1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1643-L1654) `D3DXINLINE D3DXVECTOR2* D3DXVec2Minimize ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1656–1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1656-L1667) `D3DXINLINE D3DXVECTOR2* D3DXVec2Maximize ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1669–1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1669-L1680) `D3DXINLINE D3DXVECTOR2* D3DXVec2Scale ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV, FLOAT s )` → [`s`](../../../symbols/a0.md#sym-a0f1490a20d0211c997b44bc357e1972deab8ae3)
- [L1682–1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1682-L1694) `D3DXINLINE D3DXVECTOR2* D3DXVec2Lerp ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2, FLOAT s )` → [`s`](../../../symbols/a0.md#sym-a0f1490a20d0211c997b44bc357e1972deab8ae3)
- [L1701–1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1701-L1714) `D3DXINLINE FLOAT D3DXVec3Length ( CONST D3DXVECTOR3 *pV )` → [`D3DXVec3Length`](../../../symbols/b7.md#sym-b78006ff2c1364b62716385fe36fa6adeacfebf1)
- [L1716–1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1716-L1725) `D3DXINLINE FLOAT D3DXVec3LengthSq ( CONST D3DXVECTOR3 *pV )` → [`D3DXVec3LengthSq`](../../../symbols/42.md#sym-4260d59ad0e778b38295382480ffdb703a346519)
- [L1727–1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1727-L1736) `D3DXINLINE FLOAT D3DXVec3Dot ( CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )` → [`D3DXVec3Dot`](../../../symbols/2e.md#sym-2ecb41fb5aec4e1242d74ace28ff5f5efca6fe0b)
- [L1738–1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1738-L1754) `D3DXINLINE D3DXVECTOR3* D3DXVec3Cross ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1756–1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1756-L1768) `D3DXINLINE D3DXVECTOR3* D3DXVec3Add ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1770–1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1770-L1782) `D3DXINLINE D3DXVECTOR3* D3DXVec3Subtract ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1784–1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1784-L1796) `D3DXINLINE D3DXVECTOR3* D3DXVec3Minimize ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1798–1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1798-L1810) `D3DXINLINE D3DXVECTOR3* D3DXVec3Maximize ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1812–1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1812-L1824) `D3DXINLINE D3DXVECTOR3* D3DXVec3Scale ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV, FLOAT s)` → [`s`](../../../symbols/a0.md#sym-a0f1490a20d0211c997b44bc357e1972deab8ae3)
- [L1826–1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1826-L1839) `D3DXINLINE D3DXVECTOR3* D3DXVec3Lerp ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2, FLOAT s )` → [`s`](../../../symbols/a0.md#sym-a0f1490a20d0211c997b44bc357e1972deab8ae3)
- [L1846–1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1846-L1859) `D3DXINLINE FLOAT D3DXVec4Length ( CONST D3DXVECTOR4 *pV )` → [`D3DXVec4Length`](../../../symbols/93.md#sym-935bc89b94a0502fea32841cc78c0c33ca7ea7ed)
- [L1861–1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1861-L1870) `D3DXINLINE FLOAT D3DXVec4LengthSq ( CONST D3DXVECTOR4 *pV )` → [`D3DXVec4LengthSq`](../../../symbols/e9.md#sym-e99f65b3c9bf184d164943e12be14ed1330840e6)
- [L1872–1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1872-L1881) `D3DXINLINE FLOAT D3DXVec4Dot ( CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2 )` → [`D3DXVec4Dot`](../../../symbols/fc.md#sym-fc198fd8bde259a60b71d64353d3fce15d6d63bf)
- [L1883–1896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1883-L1896) `D3DXINLINE D3DXVECTOR4* D3DXVec4Add ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1898–1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1898-L1911) `D3DXINLINE D3DXVECTOR4* D3DXVec4Subtract ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1913–1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1913-L1926) `D3DXINLINE D3DXVECTOR4* D3DXVec4Minimize ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1928–1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1928-L1941) `D3DXINLINE D3DXVECTOR4* D3DXVec4Maximize ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)` → [`pV2`](../../../symbols/fb.md#sym-fbfe4a7aa513b19eb5aa71130b8c1c453afc4745)
- [L1943–1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1943-L1956) `D3DXINLINE D3DXVECTOR4* D3DXVec4Scale ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV, FLOAT s)` → [`s`](../../../symbols/a0.md#sym-a0f1490a20d0211c997b44bc357e1972deab8ae3)
- [L1958–1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1958-L1972) `D3DXINLINE D3DXVECTOR4* D3DXVec4Lerp ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2, FLOAT s )` → [`s`](../../../symbols/a0.md#sym-a0f1490a20d0211c997b44bc357e1972deab8ae3)
- [L1979–1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1979-L1994) `D3DXINLINE D3DXMATRIX* D3DXMatrixIdentity ( D3DXMATRIX *pOut )` → [`D3DXMatrixIdentity`](../../../symbols/3c.md#sym-3cc0174bbcd3452da521d34dadedd85701fac0af)
- [L1997–2009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1997-L2009) `D3DXINLINE BOOL D3DXMatrixIsIdentity ( CONST D3DXMATRIX *pM )` → [`D3DXMatrixIsIdentity`](../../../symbols/a2.md#sym-a2a062a8ae45d56ceaa0d9f3dc2c4e5c239b8cf7)
- [L2016–2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2016-L2029) `D3DXINLINE FLOAT D3DXQuaternionLength ( CONST D3DXQUATERNION *pQ )` → [`D3DXQuaternionLength`](../../../symbols/db.md#sym-db381b2d922f6a0768d17d23be614b68423f587d)
- [L2031–2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2031-L2040) `D3DXINLINE FLOAT D3DXQuaternionLengthSq ( CONST D3DXQUATERNION *pQ )` → [`D3DXQuaternionLengthSq`](../../../symbols/09.md#sym-09e09644d0826b85d6a086ef500cfa4da55ad44a)
- [L2042–2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2042-L2051) `D3DXINLINE FLOAT D3DXQuaternionDot ( CONST D3DXQUATERNION *pQ1, CONST D3DXQUATERNION *pQ2 )` → [`D3DXQuaternionDot`](../../../symbols/89.md#sym-89eead25c92e4792d89e22dbbf9dfb4302da2a25)
- [L2054–2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2054-L2065) `D3DXINLINE D3DXQUATERNION* D3DXQuaternionIdentity ( D3DXQUATERNION *pOut )` → [`pOut`](../../../symbols/0a.md#sym-0af0ddbce58605fcbbf24bc6a12029ba242b2fea)
- [L2067–2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2067-L2076) `D3DXINLINE BOOL D3DXQuaternionIsIdentity ( CONST D3DXQUATERNION *pQ )` → [`D3DXQuaternionIsIdentity`](../../../symbols/0f.md#sym-0fb591aee7fce603cf5331556c6fdb003e1ff2af)
- [L2079–2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2079-L2092) `D3DXINLINE D3DXQUATERNION* D3DXQuaternionConjugate ( D3DXQUATERNION *pOut, CONST D3DXQUATERNION *pQ )` → [`pQ`](../../../symbols/1a.md#sym-1af737bef608043978c6d4ac74f155e1319c7527)
- [L2099–2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2099-L2108) `D3DXINLINE FLOAT D3DXPlaneDot ( CONST D3DXPLANE *pP, CONST D3DXVECTOR4 *pV)` → [`D3DXPlaneDot`](../../../symbols/f1.md#sym-f1e698de321a8522ac934de379cb9ccc58958f98)
- [L2110–2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2110-L2119) `D3DXINLINE FLOAT D3DXPlaneDotCoord ( CONST D3DXPLANE *pP, CONST D3DXVECTOR3 *pV)` → [`D3DXPlaneDotCoord`](../../../symbols/49.md#sym-49e0ceff5fb65215adaf06b7af51fd2b0017038b)
- [L2121–2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2121-L2130) `D3DXINLINE FLOAT D3DXPlaneDotNormal ( CONST D3DXPLANE *pP, CONST D3DXVECTOR3 *pV)` → [`D3DXPlaneDotNormal`](../../../symbols/cf.md#sym-cfa04c785257892f1eac92685ab9fea4a782fdea)
- [L2132–2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2132-L2145) `D3DXINLINE D3DXPLANE* D3DXPlaneScale (D3DXPLANE *pOut, CONST D3DXPLANE *pP, FLOAT s)` → [`D3DXPlaneScale`](../../../symbols/5d.md#sym-5d23cfa77d16ce1fa2940a7df7c369d5dc981a7d)
- [L2152–2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2152-L2165) `D3DXINLINE D3DXCOLOR* D3DXColorNegative (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC)` → [`D3DXColorNegative`](../../../symbols/b5.md#sym-b572d517bb0d016feb5a9823d5293d80f72c4f9b)
- [L2167–2180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2167-L2180) `D3DXINLINE D3DXCOLOR* D3DXColorAdd (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2)` → [`D3DXColorAdd`](../../../symbols/27.md#sym-276d53b20377011f0bc2e7962b4c16ab084ceb64)
- [L2182–2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2182-L2195) `D3DXINLINE D3DXCOLOR* D3DXColorSubtract (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2)` → [`D3DXColorSubtract`](../../../symbols/e3.md#sym-e3c1213f4e330540095ad57649df764ef0dd4391)
- [L2197–2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2197-L2210) `D3DXINLINE D3DXCOLOR* D3DXColorScale (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC, FLOAT s)` → [`D3DXColorScale`](../../../symbols/c0.md#sym-c0a5a8c45ed48a87058a0805d539c21014c9e417)
- [L2212–2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2212-L2225) `D3DXINLINE D3DXCOLOR* D3DXColorModulate (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2)` → [`D3DXColorModulate`](../../../symbols/1a.md#sym-1afb84f288a6c5647302e346c777681eff6ea47c)
- [L2227–2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2227-L2240) `D3DXINLINE D3DXCOLOR* D3DXColorLerp (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2, FLOAT s)` → [`D3DXColorLerp`](../../../symbols/7b.md#sym-7b9181c7889df6ad78720c79165fde31e247da96)


### D3DXFLOAT16::D3DXFLOAT16 — [L26–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L26-L30)

`D3DXINLINE D3DXFLOAT16::D3DXFLOAT16( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L29) **call_expression** `D3DXFloat32To16Array(this, &f, 1)`


### D3DXFLOAT16::D3DXFLOAT16 — [L32–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L32-L36)

`D3DXINLINE D3DXFLOAT16::D3DXFLOAT16( CONST D3DXFLOAT16& f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L35) **assignment_expression** `value = f.value`


### D3DXFLOAT16::operator FLOAT — [L39–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L39-L45)

`D3DXINLINE D3DXFLOAT16::operator FLOAT ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L43) **call_expression** `D3DXFloat16To32Array(&f, this, 1)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L44) **return_statement** `return f;`


### D3DXFLOAT16::operator == — [L48–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L48-L52)

`D3DXINLINE BOOL D3DXFLOAT16::operator == ( CONST D3DXFLOAT16& f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L51) **binary_expression** `value == f.value`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L51) **return_statement** `return value == f.value;`


### D3DXFLOAT16::operator != — [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L54-L58)

`D3DXINLINE BOOL D3DXFLOAT16::operator != ( CONST D3DXFLOAT16& f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L57) **binary_expression** `value != f.value`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L57) **return_statement** `return value != f.value;`


### D3DXVECTOR2::D3DXVECTOR2 — [L65–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L65-L75)

`D3DXINLINE D3DXVECTOR2::D3DXVECTOR2( CONST FLOAT *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L69) **if_statement** `if(!pf)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L69) **unary_expression** `!pf`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L70) **return_statement** `return;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L73) **assignment_expression** `x = pf[0]`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L74) **assignment_expression** `y = pf[1]`


### D3DXVECTOR2::D3DXVECTOR2 — [L77–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L77-L86)

`D3DXINLINE D3DXVECTOR2::D3DXVECTOR2( CONST D3DXFLOAT16 *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L81) **if_statement** `if(!pf)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L81) **unary_expression** `!pf`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L82) **return_statement** `return;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L85) **call_expression** `D3DXFloat16To32Array(&x, pf, 2)`


### D3DXVECTOR2::D3DXVECTOR2 — [L88–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L88-L93)

`D3DXINLINE D3DXVECTOR2::D3DXVECTOR2( FLOAT fx, FLOAT fy )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L91) **assignment_expression** `x = fx`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L92) **assignment_expression** `y = fy`


### D3DXVECTOR2::operator FLOAT* — [L97–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L97-L101)

`D3DXINLINE D3DXVECTOR2::operator FLOAT* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L100) **cast_expression** `(FLOAT *) &x`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L100) **return_statement** `return (FLOAT *) &x;`


### D3DXVECTOR2::operator CONST FLOAT* — [L103–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L103-L107)

`D3DXINLINE D3DXVECTOR2::operator CONST FLOAT* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L106) **cast_expression** `(CONST FLOAT *) &x`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L106) **return_statement** `return (CONST FLOAT *) &x;`


### D3DXVECTOR2::operator *= — [L127–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L127-L133)

`D3DXINLINE D3DXVECTOR2& D3DXVECTOR2::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L130) **assignment_expression** `x *= f`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L131) **assignment_expression** `y *= f`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L132) **return_statement** `return *this;`


### D3DXVECTOR2::operator /= — [L135–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L135-L142)

`D3DXINLINE D3DXVECTOR2& D3DXVECTOR2::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L138) **binary_expression** `1.0f / f`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L138) **init_declarator** `fInv = 1.0f / f`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L139) **assignment_expression** `x *= fInv`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L140) **assignment_expression** `y *= fInv`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L141) **return_statement** `return *this;`


### D3DXVECTOR2 D3DXVECTOR2::operator + — [L146–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L146-L150)

`D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L149) **return_statement** `return *this;`


### D3DXVECTOR2 D3DXVECTOR2::operator - — [L152–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L152-L156)

`D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L155) **call_expression** `D3DXVECTOR2(-x, -y)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L155) **return_statement** `return D3DXVECTOR2(-x, -y);`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L155) **unary_expression** `-x`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L155) **unary_expression** `-y`


### D3DXVECTOR2 D3DXVECTOR2::operator + — [L160–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L160-L164)

`D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator + ( CONST D3DXVECTOR2& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L163) **binary_expression** `x + v.x`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L163) **binary_expression** `y + v.y`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L163) **call_expression** `D3DXVECTOR2(x + v.x, y + v.y)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L163) **return_statement** `return D3DXVECTOR2(x + v.x, y + v.y);`


### D3DXVECTOR2 D3DXVECTOR2::operator - — [L166–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L166-L170)

`D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator - ( CONST D3DXVECTOR2& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L169) **binary_expression** `x - v.x`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L169) **binary_expression** `y - v.y`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L169) **call_expression** `D3DXVECTOR2(x - v.x, y - v.y)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L169) **return_statement** `return D3DXVECTOR2(x - v.x, y - v.y);`


### D3DXVECTOR2 D3DXVECTOR2::operator * — [L172–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L172-L176)

`D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L175) **binary_expression** `x * f`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L175) **binary_expression** `y * f`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L175) **call_expression** `D3DXVECTOR2(x * f, y * f)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L175) **return_statement** `return D3DXVECTOR2(x * f, y * f);`


### D3DXVECTOR2 D3DXVECTOR2::operator / — [L178–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L178-L183)

`D3DXINLINE D3DXVECTOR2 D3DXVECTOR2::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L181) **binary_expression** `1.0f / f`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L181) **init_declarator** `fInv = 1.0f / f`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L182) **binary_expression** `x * fInv`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L182) **binary_expression** `y * fInv`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L182) **call_expression** `D3DXVECTOR2(x * fInv, y * fInv)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L182) **return_statement** `return D3DXVECTOR2(x * fInv, y * fInv);`


### D3DXVECTOR2 operator * — [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L185-L189)

`D3DXINLINE D3DXVECTOR2 operator * ( FLOAT f, CONST D3DXVECTOR2& v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L188) **binary_expression** `f * v.x`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L188) **binary_expression** `f * v.y`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L188) **call_expression** `D3DXVECTOR2(f * v.x, f * v.y)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L188) **return_statement** `return D3DXVECTOR2(f * v.x, f * v.y);`


### D3DXVECTOR2::operator == — [L191–195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L191-L195)

`D3DXINLINE BOOL D3DXVECTOR2::operator == ( CONST D3DXVECTOR2& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L194) **binary_expression** `x == v.x`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L194) **binary_expression** `x == v.x && y == v.y`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L194) **binary_expression** `y == v.y`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L194) **return_statement** `return x == v.x && y == v.y;`


### D3DXVECTOR2::operator != — [L197–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L197-L201)

`D3DXINLINE BOOL D3DXVECTOR2::operator != ( CONST D3DXVECTOR2& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L200) **binary_expression** `x != v.x`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L200) **binary_expression** `x != v.x \|\| y != v.y`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L200) **binary_expression** `y != v.y`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L200) **return_statement** `return x != v.x \|\| y != v.y;`


### D3DXVECTOR2_16F::D3DXVECTOR2_16F — [L209–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L209-L218)

`D3DXINLINE D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST FLOAT *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L213) **if_statement** `if(!pf)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L213) **unary_expression** `!pf`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L214) **return_statement** `return;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L217) **call_expression** `D3DXFloat32To16Array(&x, pf, 2)`


### D3DXVECTOR2_16F::D3DXVECTOR2_16F — [L220–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L220-L229)

`D3DXINLINE D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST D3DXFLOAT16 *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L224) **if_statement** `if(!pf)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L224) **unary_expression** `!pf`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L225) **return_statement** `return;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L228) **assignment_expression** `*((DWORD *) &x) = *((DWORD *) &pf[0])`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L228) **cast_expression** `(DWORD *) &pf[0]`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L228) **cast_expression** `(DWORD *) &x`


### D3DXVECTOR2_16F::D3DXVECTOR2_16F — [L231–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L231-L236)

`D3DXINLINE D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST D3DXFLOAT16 &fx, CONST D3DXFLOAT16 &fy )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L234) **assignment_expression** `x = fx`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L235) **assignment_expression** `y = fy`


### D3DXVECTOR2_16F::operator D3DXFLOAT16* — [L240–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L240-L244)

`D3DXINLINE D3DXVECTOR2_16F::operator D3DXFLOAT16* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L243) **cast_expression** `(D3DXFLOAT16*) &x`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L243) **return_statement** `return (D3DXFLOAT16*) &x;`


### D3DXVECTOR2_16F::operator CONST D3DXFLOAT16 — [L246–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L246-L250)

`D3DXINLINE D3DXVECTOR2_16F::operator CONST D3DXFLOAT16* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L249) **cast_expression** `(CONST D3DXFLOAT16*) &x`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L249) **return_statement** `return (CONST D3DXFLOAT16*) &x;`


### D3DXVECTOR2_16F::operator == — [L254–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L254-L258)

`D3DXINLINE BOOL D3DXVECTOR2_16F::operator == ( CONST D3DXVECTOR2_16F &v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L257) **binary_expression** `*((DWORD *) &x) == *((DWORD *) &v.x)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L257) **cast_expression** `(DWORD *) &v.x`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L257) **cast_expression** `(DWORD *) &x`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L257) **return_statement** `return *((DWORD *) &x) == *((DWORD *) &v.x);`


### D3DXVECTOR2_16F::operator != — [L260–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L260-L264)

`D3DXINLINE BOOL D3DXVECTOR2_16F::operator != ( CONST D3DXVECTOR2_16F &v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L263) **binary_expression** `*((DWORD *) &x) != *((DWORD *) &v.x)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L263) **cast_expression** `(DWORD *) &v.x`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L263) **cast_expression** `(DWORD *) &x`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L263) **return_statement** `return *((DWORD *) &x) != *((DWORD *) &v.x);`


### D3DXVECTOR3::D3DXVECTOR3 — [L270–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L270-L281)

`D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( CONST FLOAT *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L274) **if_statement** `if(!pf)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L274) **unary_expression** `!pf`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L275) **return_statement** `return;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L278) **assignment_expression** `x = pf[0]`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L279) **assignment_expression** `y = pf[1]`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L280) **assignment_expression** `z = pf[2]`


### D3DXVECTOR3::D3DXVECTOR3 — [L283–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L283-L289)

`D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( CONST D3DVECTOR& v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L286) **assignment_expression** `x = v.x`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L287) **assignment_expression** `y = v.y`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L288) **assignment_expression** `z = v.z`


### D3DXVECTOR3::D3DXVECTOR3 — [L291–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L291-L300)

`D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( CONST D3DXFLOAT16 *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L295) **if_statement** `if(!pf)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L295) **unary_expression** `!pf`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L296) **return_statement** `return;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L299) **call_expression** `D3DXFloat16To32Array(&x, pf, 3)`


### D3DXVECTOR3::D3DXVECTOR3 — [L302–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L302-L308)

`D3DXINLINE D3DXVECTOR3::D3DXVECTOR3( FLOAT fx, FLOAT fy, FLOAT fz )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L305) **assignment_expression** `x = fx`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L306) **assignment_expression** `y = fy`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L307) **assignment_expression** `z = fz`


### D3DXVECTOR3::operator FLOAT* — [L312–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L312-L316)

`D3DXINLINE D3DXVECTOR3::operator FLOAT* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L315) **cast_expression** `(FLOAT *) &x`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L315) **return_statement** `return (FLOAT *) &x;`


### D3DXVECTOR3::operator CONST FLOAT* — [L318–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L318-L322)

`D3DXINLINE D3DXVECTOR3::operator CONST FLOAT* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L321) **cast_expression** `(CONST FLOAT *) &x`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L321) **return_statement** `return (CONST FLOAT *) &x;`


### D3DXVECTOR3::operator *= — [L344–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L344-L351)

`D3DXINLINE D3DXVECTOR3& D3DXVECTOR3::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L347) **assignment_expression** `x *= f`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L348) **assignment_expression** `y *= f`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L349) **assignment_expression** `z *= f`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L350) **return_statement** `return *this;`


### D3DXVECTOR3::operator /= — [L353–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L353-L361)

`D3DXINLINE D3DXVECTOR3& D3DXVECTOR3::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L356) **binary_expression** `1.0f / f`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L356) **init_declarator** `fInv = 1.0f / f`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L357) **assignment_expression** `x *= fInv`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L358) **assignment_expression** `y *= fInv`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L359) **assignment_expression** `z *= fInv`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L360) **return_statement** `return *this;`


### D3DXVECTOR3 D3DXVECTOR3::operator + — [L365–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L365-L369)

`D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L368) **return_statement** `return *this;`


### D3DXVECTOR3 D3DXVECTOR3::operator - — [L371–375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L371-L375)

`D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L374) **call_expression** `D3DXVECTOR3(-x, -y, -z)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L374) **return_statement** `return D3DXVECTOR3(-x, -y, -z);`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L374) **unary_expression** `-x`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L374) **unary_expression** `-y`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L374) **unary_expression** `-z`


### D3DXVECTOR3 D3DXVECTOR3::operator + — [L379–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L379-L383)

`D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator + ( CONST D3DXVECTOR3& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L382) **binary_expression** `x + v.x`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L382) **binary_expression** `y + v.y`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L382) **binary_expression** `z + v.z`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L382) **call_expression** `D3DXVECTOR3(x + v.x, y + v.y, z + v.z)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L382) **return_statement** `return D3DXVECTOR3(x + v.x, y + v.y, z + v.z);`


### D3DXVECTOR3 D3DXVECTOR3::operator - — [L385–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L385-L389)

`D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator - ( CONST D3DXVECTOR3& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L388) **binary_expression** `x - v.x`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L388) **binary_expression** `y - v.y`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L388) **binary_expression** `z - v.z`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L388) **call_expression** `D3DXVECTOR3(x - v.x, y - v.y, z - v.z)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L388) **return_statement** `return D3DXVECTOR3(x - v.x, y - v.y, z - v.z);`


### D3DXVECTOR3 D3DXVECTOR3::operator * — [L391–395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L391-L395)

`D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L394) **binary_expression** `x * f`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L394) **binary_expression** `y * f`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L394) **binary_expression** `z * f`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L394) **call_expression** `D3DXVECTOR3(x * f, y * f, z * f)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L394) **return_statement** `return D3DXVECTOR3(x * f, y * f, z * f);`


### D3DXVECTOR3 D3DXVECTOR3::operator / — [L397–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L397-L402)

`D3DXINLINE D3DXVECTOR3 D3DXVECTOR3::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L400) **binary_expression** `1.0f / f`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L400) **init_declarator** `fInv = 1.0f / f`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L401) **binary_expression** `x * fInv`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L401) **binary_expression** `y * fInv`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L401) **binary_expression** `z * fInv`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L401) **call_expression** `D3DXVECTOR3(x * fInv, y * fInv, z * fInv)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L401) **return_statement** `return D3DXVECTOR3(x * fInv, y * fInv, z * fInv);`


### D3DXVECTOR3 operator * — [L405–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L405-L409)

`D3DXINLINE D3DXVECTOR3 operator * ( FLOAT f, CONST struct D3DXVECTOR3& v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L408) **binary_expression** `f * v.x`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L408) **binary_expression** `f * v.y`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L408) **binary_expression** `f * v.z`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L408) **call_expression** `D3DXVECTOR3(f * v.x, f * v.y, f * v.z)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L408) **return_statement** `return D3DXVECTOR3(f * v.x, f * v.y, f * v.z);`


### D3DXVECTOR3::operator == — [L412–416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L412-L416)

`D3DXINLINE BOOL D3DXVECTOR3::operator == ( CONST D3DXVECTOR3& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L415) **binary_expression** `x == v.x`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L415) **binary_expression** `x == v.x && y == v.y`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L415) **binary_expression** `x == v.x && y == v.y && z == v.z`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L415) **binary_expression** `y == v.y`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L415) **binary_expression** `z == v.z`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L415) **return_statement** `return x == v.x && y == v.y && z == v.z;`


### D3DXVECTOR3::operator != — [L418–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L418-L422)

`D3DXINLINE BOOL D3DXVECTOR3::operator != ( CONST D3DXVECTOR3& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L421) **binary_expression** `x != v.x`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L421) **binary_expression** `x != v.x \|\| y != v.y`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L421) **binary_expression** `x != v.x \|\| y != v.y \|\| z != v.z`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L421) **binary_expression** `y != v.y`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L421) **binary_expression** `z != v.z`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L421) **return_statement** `return x != v.x \|\| y != v.y \|\| z != v.z;`


### D3DXVECTOR3_16F::D3DXVECTOR3_16F — [L430–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L430-L439)

`D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST FLOAT *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L434) **if_statement** `if(!pf)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L434) **unary_expression** `!pf`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L435) **return_statement** `return;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L438) **call_expression** `D3DXFloat32To16Array(&x, pf, 3)`


### D3DXVECTOR3_16F::D3DXVECTOR3_16F — [L441–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L441-L447)

`D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DVECTOR& v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L444) **call_expression** `D3DXFloat32To16Array(&x, &v.x, 1)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L445) **call_expression** `D3DXFloat32To16Array(&y, &v.y, 1)`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L446) **call_expression** `D3DXFloat32To16Array(&z, &v.z, 1)`


### D3DXVECTOR3_16F::D3DXVECTOR3_16F — [L449–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L449-L459)

`D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DXFLOAT16 *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L453) **if_statement** `if(!pf)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L453) **unary_expression** `!pf`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L454) **return_statement** `return;`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L457) **assignment_expression** `*((DWORD *) &x) = *((DWORD *) &pf[0])`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L457) **cast_expression** `(DWORD *) &pf[0]`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L457) **cast_expression** `(DWORD *) &x`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L458) **assignment_expression** `*((WORD *) &z) = *((WORD *) &pf[2])`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L458) **cast_expression** `(WORD *) &pf[2]`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L458) **cast_expression** `(WORD *) &z`


### D3DXVECTOR3_16F::D3DXVECTOR3_16F — [L461–467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L461-L467)

`D3DXINLINE D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DXFLOAT16 &fx, CONST D3DXFLOAT16 &fy, CONST D3DXFLOAT16 &fz )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L464) **assignment_expression** `x = fx`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L465) **assignment_expression** `y = fy`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L466) **assignment_expression** `z = fz`


### D3DXVECTOR3_16F::operator D3DXFLOAT16* — [L471–475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L471-L475)

`D3DXINLINE D3DXVECTOR3_16F::operator D3DXFLOAT16* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L474) **cast_expression** `(D3DXFLOAT16*) &x`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L474) **return_statement** `return (D3DXFLOAT16*) &x;`


### D3DXVECTOR3_16F::operator CONST D3DXFLOAT16 — [L477–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L477-L481)

`D3DXINLINE D3DXVECTOR3_16F::operator CONST D3DXFLOAT16* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L480) **cast_expression** `(CONST D3DXFLOAT16*) &x`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L480) **return_statement** `return (CONST D3DXFLOAT16*) &x;`


### D3DXVECTOR3_16F::operator == — [L485–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L485-L490)

`D3DXINLINE BOOL D3DXVECTOR3_16F::operator == ( CONST D3DXVECTOR3_16F &v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L488) **binary_expression** `*((DWORD *) &x) == *((DWORD *) &v.x)`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L488) **cast_expression** `(DWORD *) &v.x`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L488) **cast_expression** `(DWORD *) &x`
- [L488–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L488-L489) **binary_expression** `*((DWORD *) &x) == *((DWORD *) &v.x) && *((WORD *) &z) == *((WORD *) &v.z)`
- [L488–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L488-L489) **return_statement** `return *((DWORD *) &x) == *((DWORD *) &v.x) && *((WORD *) &z) == *((WORD *) &v.z);`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L489) **binary_expression** `*((WORD *) &z) == *((WORD *) &v.z)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L489) **cast_expression** `(WORD *) &v.z`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L489) **cast_expression** `(WORD *) &z`


### D3DXVECTOR3_16F::operator != — [L492–497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L492-L497)

`D3DXINLINE BOOL D3DXVECTOR3_16F::operator != ( CONST D3DXVECTOR3_16F &v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L495) **binary_expression** `*((DWORD *) &x) != *((DWORD *) &v.x)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L495) **cast_expression** `(DWORD *) &v.x`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L495) **cast_expression** `(DWORD *) &x`
- [L495–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L495-L496) **binary_expression** `*((DWORD *) &x) != *((DWORD *) &v.x) \|\| *((WORD *) &z) != *((WORD *) &v.z)`
- [L495–496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L495-L496) **return_statement** `return *((DWORD *) &x) != *((DWORD *) &v.x) \|\| *((WORD *) &z) != *((WORD *) &v.z);`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L496) **binary_expression** `*((WORD *) &z) != *((WORD *) &v.z)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L496) **cast_expression** `(WORD *) &v.z`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L496) **cast_expression** `(WORD *) &z`


### D3DXVECTOR4::D3DXVECTOR4 — [L503–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L503-L515)

`D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( CONST FLOAT *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L507) **if_statement** `if(!pf)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L507) **unary_expression** `!pf`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L508) **return_statement** `return;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L511) **assignment_expression** `x = pf[0]`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L512) **assignment_expression** `y = pf[1]`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L513) **assignment_expression** `z = pf[2]`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L514) **assignment_expression** `w = pf[3]`


### D3DXVECTOR4::D3DXVECTOR4 — [L517–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L517-L526)

`D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( CONST D3DXFLOAT16 *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L521) **if_statement** `if(!pf)`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L521) **unary_expression** `!pf`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L522) **return_statement** `return;`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L525) **call_expression** `D3DXFloat16To32Array(&x, pf, 4)`


### D3DXVECTOR4::D3DXVECTOR4 — [L528–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L528-L535)

`D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( CONST D3DVECTOR& v, FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L531) **assignment_expression** `x = v.x`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L532) **assignment_expression** `y = v.y`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L533) **assignment_expression** `z = v.z`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L534) **assignment_expression** `w = f`


### D3DXVECTOR4::D3DXVECTOR4 — [L537–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L537-L544)

`D3DXINLINE D3DXVECTOR4::D3DXVECTOR4( FLOAT fx, FLOAT fy, FLOAT fz, FLOAT fw )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L540) **assignment_expression** `x = fx`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L541) **assignment_expression** `y = fy`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L542) **assignment_expression** `z = fz`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L543) **assignment_expression** `w = fw`


### D3DXVECTOR4::operator FLOAT* — [L548–552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L548-L552)

`D3DXINLINE D3DXVECTOR4::operator FLOAT* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L551) **cast_expression** `(FLOAT *) &x`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L551) **return_statement** `return (FLOAT *) &x;`


### D3DXVECTOR4::operator CONST FLOAT* — [L554–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L554-L558)

`D3DXINLINE D3DXVECTOR4::operator CONST FLOAT* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L557) **cast_expression** `(CONST FLOAT *) &x`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L557) **return_statement** `return (CONST FLOAT *) &x;`


### D3DXVECTOR4::operator *= — [L582–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L582-L590)

`D3DXINLINE D3DXVECTOR4& D3DXVECTOR4::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L585) **assignment_expression** `x *= f`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L586) **assignment_expression** `y *= f`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L587) **assignment_expression** `z *= f`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L588) **assignment_expression** `w *= f`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L589) **return_statement** `return *this;`


### D3DXVECTOR4::operator /= — [L592–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L592-L601)

`D3DXINLINE D3DXVECTOR4& D3DXVECTOR4::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L595) **binary_expression** `1.0f / f`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L595) **init_declarator** `fInv = 1.0f / f`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L596) **assignment_expression** `x *= fInv`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L597) **assignment_expression** `y *= fInv`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L598) **assignment_expression** `z *= fInv`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L599) **assignment_expression** `w *= fInv`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L600) **return_statement** `return *this;`


### D3DXVECTOR4 D3DXVECTOR4::operator + — [L605–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L605-L609)

`D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L608) **return_statement** `return *this;`


### D3DXVECTOR4 D3DXVECTOR4::operator - — [L611–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L611-L615)

`D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614) **call_expression** `D3DXVECTOR4(-x, -y, -z, -w)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614) **return_statement** `return D3DXVECTOR4(-x, -y, -z, -w);`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614) **unary_expression** `-w`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614) **unary_expression** `-x`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614) **unary_expression** `-y`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614) **unary_expression** `-z`


### D3DXVECTOR4 D3DXVECTOR4::operator + — [L619–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L619-L623)

`D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator + ( CONST D3DXVECTOR4& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622) **binary_expression** `w + v.w`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622) **binary_expression** `x + v.x`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622) **binary_expression** `y + v.y`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622) **binary_expression** `z + v.z`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622) **call_expression** `D3DXVECTOR4(x + v.x, y + v.y, z + v.z, w + v.w)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622) **return_statement** `return D3DXVECTOR4(x + v.x, y + v.y, z + v.z, w + v.w);`


### D3DXVECTOR4 D3DXVECTOR4::operator - — [L625–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L625-L629)

`D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator - ( CONST D3DXVECTOR4& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628) **binary_expression** `w - v.w`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628) **binary_expression** `x - v.x`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628) **binary_expression** `y - v.y`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628) **binary_expression** `z - v.z`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628) **call_expression** `D3DXVECTOR4(x - v.x, y - v.y, z - v.z, w - v.w)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628) **return_statement** `return D3DXVECTOR4(x - v.x, y - v.y, z - v.z, w - v.w);`


### D3DXVECTOR4 D3DXVECTOR4::operator * — [L631–635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L631-L635)

`D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634) **binary_expression** `w * f`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634) **binary_expression** `x * f`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634) **binary_expression** `y * f`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634) **binary_expression** `z * f`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634) **call_expression** `D3DXVECTOR4(x * f, y * f, z * f, w * f)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634) **return_statement** `return D3DXVECTOR4(x * f, y * f, z * f, w * f);`


### D3DXVECTOR4 D3DXVECTOR4::operator / — [L637–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L637-L642)

`D3DXINLINE D3DXVECTOR4 D3DXVECTOR4::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L640) **binary_expression** `1.0f / f`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L640) **init_declarator** `fInv = 1.0f / f`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641) **binary_expression** `w * fInv`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641) **binary_expression** `x * fInv`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641) **binary_expression** `y * fInv`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641) **binary_expression** `z * fInv`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641) **call_expression** `D3DXVECTOR4(x * fInv, y * fInv, z * fInv, w * fInv)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641) **return_statement** `return D3DXVECTOR4(x * fInv, y * fInv, z * fInv, w * fInv);`


### D3DXVECTOR4 operator * — [L644–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L644-L648)

`D3DXINLINE D3DXVECTOR4 operator * ( FLOAT f, CONST D3DXVECTOR4& v )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647) **binary_expression** `f * v.w`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647) **binary_expression** `f * v.x`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647) **binary_expression** `f * v.y`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647) **binary_expression** `f * v.z`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647) **call_expression** `D3DXVECTOR4(f * v.x, f * v.y, f * v.z, f * v.w)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647) **return_statement** `return D3DXVECTOR4(f * v.x, f * v.y, f * v.z, f * v.w);`


### D3DXVECTOR4::operator == — [L651–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L651-L655)

`D3DXINLINE BOOL D3DXVECTOR4::operator == ( CONST D3DXVECTOR4& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `w == v.w`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `x == v.x`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `x == v.x && y == v.y`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `x == v.x && y == v.y && z == v.z`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `x == v.x && y == v.y && z == v.z && w == v.w`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `y == v.y`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **binary_expression** `z == v.z`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L654) **return_statement** `return x == v.x && y == v.y && z == v.z && w == v.w;`


### D3DXVECTOR4::operator != — [L657–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L657-L661)

`D3DXINLINE BOOL D3DXVECTOR4::operator != ( CONST D3DXVECTOR4& v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `w != v.w`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `x != v.x`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `x != v.x \|\| y != v.y`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `x != v.x \|\| y != v.y \|\| z != v.z`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `x != v.x \|\| y != v.y \|\| z != v.z \|\| w != v.w`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `y != v.y`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **binary_expression** `z != v.z`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L660) **return_statement** `return x != v.x \|\| y != v.y \|\| z != v.z \|\| w != v.w;`


### D3DXVECTOR4_16F::D3DXVECTOR4_16F — [L669–678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L669-L678)

`D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST FLOAT *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L673) **if_statement** `if(!pf)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L673) **unary_expression** `!pf`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L674) **return_statement** `return;`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L677) **call_expression** `D3DXFloat32To16Array(&x, pf, 4)`


### D3DXVECTOR4_16F::D3DXVECTOR4_16F — [L680–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L680-L690)

`D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXFLOAT16 *pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L684) **if_statement** `if(!pf)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L684) **unary_expression** `!pf`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L685) **return_statement** `return;`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L688) **assignment_expression** `*((DWORD *) &x) = *((DWORD *) &pf[0])`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L688) **cast_expression** `(DWORD *) &pf[0]`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L688) **cast_expression** `(DWORD *) &x`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L689) **assignment_expression** `*((DWORD *) &z) = *((DWORD *) &pf[2])`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L689) **cast_expression** `(DWORD *) &pf[2]`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L689) **cast_expression** `(DWORD *) &z`


### D3DXVECTOR4_16F::D3DXVECTOR4_16F — [L692–699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L692-L699)

`D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXVECTOR3_16F& v, CONST D3DXFLOAT16& f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L695) **assignment_expression** `x = v.x`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L696) **assignment_expression** `y = v.y`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L697) **assignment_expression** `z = v.z`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L698) **assignment_expression** `w = f`


### D3DXVECTOR4_16F::D3DXVECTOR4_16F — [L701–708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L701-L708)

`D3DXINLINE D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXFLOAT16 &fx, CONST D3DXFLOAT16 &fy, CONST D3DXFLOAT16 &fz, CONST D3DXFLOAT16 &fw )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L704) **assignment_expression** `x = fx`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L705) **assignment_expression** `y = fy`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L706) **assignment_expression** `z = fz`
