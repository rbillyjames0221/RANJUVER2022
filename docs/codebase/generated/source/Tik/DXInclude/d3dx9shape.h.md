# RanSource/Tik/DXInclude/d3dx9shape.h

Source: [RanSource/Tik/DXInclude/d3dx9shape.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h)

- Encoding: `utf-8-sig`; lines: 221
- Parsed function definitions: 0; syntax errors: 8
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L1) `d3dx9.h` — relative-exact: [RanSource/Tik/DXInclude/d3dx9.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9.h)

## Types, fields, declarations, enumerators and macros
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L13-L14) **preproc_def** `#define __D3DX9SHAPES_H__`
- [L38–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L38-L44) **declaration** `HRESULT WINAPI D3DXCreatePolygon( LPDIRECT3DDEVICE9 pDevice, FLOAT Length, UINT Sides, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency);`
- [L62–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L62-L69) **declaration** `HRESULT WINAPI D3DXCreateBox( LPDIRECT3DDEVICE9 pDevice, FLOAT Width, FLOAT Height, FLOAT Depth, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency);`
- [L89–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L89-L98) **declaration** `HRESULT WINAPI D3DXCreateCylinder( LPDIRECT3DDEVICE9 pDevice, FLOAT Radius1, FLOAT Radius2, FLOAT Length, UINT Slices, UINT Stacks, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency);`
- [L116–123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L116-L123) **declaration** `HRESULT WINAPI D3DXCreateSphere( LPDIRECT3DDEVICE9 pDevice, FLOAT Radius, UINT Slices, UINT Stacks, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency);`
- [L142–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L142-L150) **declaration** `HRESULT WINAPI D3DXCreateTorus( LPDIRECT3DDEVICE9 pDevice, FLOAT InnerRadius, FLOAT OuterRadius, UINT Sides, UINT Rings, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency);`
- [L164–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L164-L168) **declaration** `HRESULT WINAPI D3DXCreateTeapot( LPDIRECT3DDEVICE9 pDevice, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency);`
- [L187–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L187-L196) **declaration** `HRESULT WINAPI D3DXCreateTextA( LPDIRECT3DDEVICE9 pDevice, HDC hDC, LPCSTR pText, FLOAT Deviation, FLOAT Extrusion, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency, LPGLYPHMETRICSFLOAT pGlyphMetrics);`
- [L198–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L198-L207) **declaration** `HRESULT WINAPI D3DXCreateTextW( LPDIRECT3DDEVICE9 pDevice, HDC hDC, LPCWSTR pText, FLOAT Deviation, FLOAT Extrusion, LPD3DXMESH* ppMesh, LPD3DXBUFFER* ppAdjacency, LPGLYPHMETRICSFLOAT pGlyphMetrics);`
- [L210–211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L210-L211) **preproc_def** `#define D3DXCreateText D3DXCreateTextW`
- [L212–213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L212-L213) **preproc_def** `#define D3DXCreateText D3DXCreateTextA`

## Conditional compilation and directives
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L12) `#ifndef __D3DX9SHAPES_H__`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L13) `#define __D3DX9SHAPES_H__`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L19) `#ifdef __cplusplus`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L21) `#endif`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L209) `#ifdef UNICODE`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L210) `#define D3DXCreateText D3DXCreateTextW`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L211) `#else`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L212) `#define D3DXCreateText D3DXCreateTextA`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L213) `#endif`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L216) `#ifdef __cplusplus`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L218) `#endif`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L220) `#endif`

## Lexical fallback (review macro or parser coverage)
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L43) `LPD3DXMESH* ppMesh,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L44) `LPD3DXBUFFER* ppAdjacency);`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L68) `LPD3DXMESH* ppMesh,`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L69) `LPD3DXBUFFER* ppAdjacency);`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L97) `LPD3DXMESH* ppMesh,`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L98) `LPD3DXBUFFER* ppAdjacency);`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L122) `LPD3DXMESH* ppMesh,`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L123) `LPD3DXBUFFER* ppAdjacency);`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L149) `LPD3DXMESH* ppMesh,`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L150) `LPD3DXBUFFER* ppAdjacency);`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L167) `LPD3DXMESH* ppMesh,`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L168) `LPD3DXBUFFER* ppAdjacency);`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L194) `LPD3DXMESH* ppMesh,`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L195) `LPD3DXBUFFER* ppAdjacency,`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L205) `LPD3DXMESH* ppMesh,`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L206) `LPD3DXBUFFER* ppAdjacency,`

## Parser issue locations
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L38) ERROR
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L62) ERROR
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L89) ERROR
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L116) ERROR
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L142) ERROR
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L164) ERROR
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L187) ERROR
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9shape.h#L198) ERROR
