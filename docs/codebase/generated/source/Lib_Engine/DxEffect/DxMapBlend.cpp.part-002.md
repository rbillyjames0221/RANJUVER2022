# RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp — part 2

[Back to file index](DxMapBlend.cpp.md)

- [`find`](../../../symbols/de.md#sym-ded8dae5786fb0e9e6ffb657401fd861ba2efe11): [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L425)
- [`for_each`](../../../symbols/ea.md#sym-eaa7b46519bfcc73f5bcdb878bb298fdafcfdecf): [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L385), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L393)
- [`insert`](../../../symbols/a2.md#sym-a26aafc1f521420b84a65c0884ceaff6c083f05b): [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L397), [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L430)
- [`make_pair`](../../../symbols/c0.md#sym-c087b8a383720ea953fd432f3aea9b33ff23014c): [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L397), [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L430)
- [`strcmp`](../../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L437)


## Lexical fallback (review macro or parser coverage)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L5) `#include <sys/types.h>`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L6) `#include <sys/stat.h>`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L53) `void DxBlendData::InitData ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L95) `void DxBlendData::InitData ( LPDIRECT3DDEVICEQ pd3dDevice, const char* cName )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L237) `else`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L265) `void DxBlendData::ModifyVB ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L274) `VERTEX_XT2* pVertices;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L309) `WORD* pIndices;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L336) `void DxBlendData::Modify_Height_PART ( TILE* pTile )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L338) `VERTEX_XT2* pVertices;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L391) `void DxBlend::Create ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L417) `void DxBlend::ModifyTex ( LPDIRECT3DDEVICEQ pd3dDevice, const char* strName, int nTempX, int nTempY )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L441) `else`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L448) `void DxBlend::Modify ( LPDIRECT3DDEVICEQ pd3dDevice, TILE* pTile )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L455) `else`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxMapBlend.cpp#L469) `void DxBlend::Modify_Height ( TILE* pTile )`
