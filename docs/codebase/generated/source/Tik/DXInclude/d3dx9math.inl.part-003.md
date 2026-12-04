# RanSource/Tik/DXInclude/d3dx9math.inl — part 3

[Back to file index](d3dx9math.inl.md)

- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **call_expression** `sqrtf(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z)`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **return_statement** `return sqrtf(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z);`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **binary_expression** `pV->x * pV->x`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **binary_expression** `pV->y * pV->y`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **binary_expression** `pV->z * pV->z`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **call_expression** `sqrt(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z)`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **cast_expression** `(FLOAT) sqrt(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z)`
- [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712) **return_statement** `return (FLOAT) sqrt(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z);`


### D3DXVec3LengthSq — [L1716–1725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1716-L1725)

`D3DXINLINE FLOAT D3DXVec3LengthSq ( CONST D3DXVECTOR3 *pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1720) **if_statement** `if(!pV)`
- [L1720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1720) **unary_expression** `!pV`
- [L1721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1721) **return_statement** `return 0.0f;`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1724) **binary_expression** `pV->x * pV->x`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1724) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1724) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1724) **binary_expression** `pV->y * pV->y`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1724) **binary_expression** `pV->z * pV->z`
- [L1724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1724) **return_statement** `return pV->x * pV->x + pV->y * pV->y + pV->z * pV->z;`


### D3DXVec3Dot — [L1727–1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1727-L1736)

`D3DXINLINE FLOAT D3DXVec3Dot ( CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1731) **binary_expression** `!pV1 \|\| !pV2`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1731) **if_statement** `if(!pV1 \|\| !pV2)`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1731) **unary_expression** `!pV1`
- [L1731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1731) **unary_expression** `!pV2`
- [L1732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1732) **return_statement** `return 0.0f;`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1735) **binary_expression** `pV1->x * pV2->x`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1735) **binary_expression** `pV1->x * pV2->x + pV1->y * pV2->y`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1735) **binary_expression** `pV1->x * pV2->x + pV1->y * pV2->y + pV1->z * pV2->z`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1735) **binary_expression** `pV1->y * pV2->y`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1735) **binary_expression** `pV1->z * pV2->z`
- [L1735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1735) **return_statement** `return pV1->x * pV2->x + pV1->y * pV2->y + pV1->z * pV2->z;`


### D3DXVECTOR3* D3DXVec3Cross ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 ) — [L1738–1754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1738-L1754)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Cross ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1744) **binary_expression** `!pOut \|\| !pV1`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1744) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1744) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1744) **unary_expression** `!pOut`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1744) **unary_expression** `!pV1`
- [L1744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1744) **unary_expression** `!pV2`
- [L1745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1745) **return_statement** `return NULL;`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1748) **assignment_expression** `v.x = pV1->y * pV2->z - pV1->z * pV2->y`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1748) **binary_expression** `pV1->y * pV2->z`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1748) **binary_expression** `pV1->y * pV2->z - pV1->z * pV2->y`
- [L1748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1748) **binary_expression** `pV1->z * pV2->y`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1749) **assignment_expression** `v.y = pV1->z * pV2->x - pV1->x * pV2->z`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1749) **binary_expression** `pV1->x * pV2->z`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1749) **binary_expression** `pV1->z * pV2->x`
- [L1749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1749) **binary_expression** `pV1->z * pV2->x - pV1->x * pV2->z`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1750) **assignment_expression** `v.z = pV1->x * pV2->y - pV1->y * pV2->x`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1750) **binary_expression** `pV1->x * pV2->y`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1750) **binary_expression** `pV1->x * pV2->y - pV1->y * pV2->x`
- [L1750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1750) **binary_expression** `pV1->y * pV2->x`
- [L1752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1752) **assignment_expression** `*pOut = v`
- [L1753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1753) **return_statement** `return pOut;`


### D3DXVECTOR3* D3DXVec3Add ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 ) — [L1756–1768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1756-L1768)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Add ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1760) **binary_expression** `!pOut \|\| !pV1`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1760) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1760) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1760) **unary_expression** `!pOut`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1760) **unary_expression** `!pV1`
- [L1760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1760) **unary_expression** `!pV2`
- [L1761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1761) **return_statement** `return NULL;`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1764) **assignment_expression** `pOut->x = pV1->x + pV2->x`
- [L1764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1764) **binary_expression** `pV1->x + pV2->x`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1765) **assignment_expression** `pOut->y = pV1->y + pV2->y`
- [L1765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1765) **binary_expression** `pV1->y + pV2->y`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1766) **assignment_expression** `pOut->z = pV1->z + pV2->z`
- [L1766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1766) **binary_expression** `pV1->z + pV2->z`
- [L1767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1767) **return_statement** `return pOut;`


### D3DXVECTOR3* D3DXVec3Subtract ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 ) — [L1770–1782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1770-L1782)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Subtract ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1774) **binary_expression** `!pOut \|\| !pV1`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1774) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1774) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1774) **unary_expression** `!pOut`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1774) **unary_expression** `!pV1`
- [L1774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1774) **unary_expression** `!pV2`
- [L1775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1775) **return_statement** `return NULL;`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1778) **assignment_expression** `pOut->x = pV1->x - pV2->x`
- [L1778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1778) **binary_expression** `pV1->x - pV2->x`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1779) **assignment_expression** `pOut->y = pV1->y - pV2->y`
- [L1779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1779) **binary_expression** `pV1->y - pV2->y`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1780) **assignment_expression** `pOut->z = pV1->z - pV2->z`
- [L1780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1780) **binary_expression** `pV1->z - pV2->z`
- [L1781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1781) **return_statement** `return pOut;`


### D3DXVECTOR3* D3DXVec3Minimize ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 ) — [L1784–1796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1784-L1796)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Minimize ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1788) **binary_expression** `!pOut \|\| !pV1`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1788) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1788) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1788) **unary_expression** `!pOut`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1788) **unary_expression** `!pV1`
- [L1788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1788) **unary_expression** `!pV2`
- [L1789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1789) **return_statement** `return NULL;`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1792) **assignment_expression** `pOut->x = pV1->x < pV2->x ? pV1->x : pV2->x`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1792) **binary_expression** `pV1->x < pV2->x`
- [L1792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1792) **conditional_expression** `pV1->x < pV2->x ? pV1->x : pV2->x`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1793) **assignment_expression** `pOut->y = pV1->y < pV2->y ? pV1->y : pV2->y`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1793) **binary_expression** `pV1->y < pV2->y`
- [L1793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1793) **conditional_expression** `pV1->y < pV2->y ? pV1->y : pV2->y`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1794) **assignment_expression** `pOut->z = pV1->z < pV2->z ? pV1->z : pV2->z`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1794) **binary_expression** `pV1->z < pV2->z`
- [L1794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1794) **conditional_expression** `pV1->z < pV2->z ? pV1->z : pV2->z`
- [L1795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1795) **return_statement** `return pOut;`


### D3DXVECTOR3* D3DXVec3Maximize ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 ) — [L1798–1810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1798-L1810)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Maximize ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1802) **binary_expression** `!pOut \|\| !pV1`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1802) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1802) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1802) **unary_expression** `!pOut`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1802) **unary_expression** `!pV1`
- [L1802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1802) **unary_expression** `!pV2`
- [L1803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1803) **return_statement** `return NULL;`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1806) **assignment_expression** `pOut->x = pV1->x > pV2->x ? pV1->x : pV2->x`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1806) **binary_expression** `pV1->x > pV2->x`
- [L1806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1806) **conditional_expression** `pV1->x > pV2->x ? pV1->x : pV2->x`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1807) **assignment_expression** `pOut->y = pV1->y > pV2->y ? pV1->y : pV2->y`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1807) **binary_expression** `pV1->y > pV2->y`
- [L1807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1807) **conditional_expression** `pV1->y > pV2->y ? pV1->y : pV2->y`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1808) **assignment_expression** `pOut->z = pV1->z > pV2->z ? pV1->z : pV2->z`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1808) **binary_expression** `pV1->z > pV2->z`
- [L1808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1808) **conditional_expression** `pV1->z > pV2->z ? pV1->z : pV2->z`
- [L1809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1809) **return_statement** `return pOut;`


### D3DXVECTOR3* D3DXVec3Scale ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV, FLOAT s) — [L1812–1824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1812-L1824)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Scale ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV, FLOAT s)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1816) **binary_expression** `!pOut \|\| !pV`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1816) **if_statement** `if(!pOut \|\| !pV)`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1816) **unary_expression** `!pOut`
- [L1816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1816) **unary_expression** `!pV`
- [L1817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1817) **return_statement** `return NULL;`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1820) **assignment_expression** `pOut->x = pV->x * s`
- [L1820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1820) **binary_expression** `pV->x * s`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1821) **assignment_expression** `pOut->y = pV->y * s`
- [L1821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1821) **binary_expression** `pV->y * s`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1822) **assignment_expression** `pOut->z = pV->z * s`
- [L1822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1822) **binary_expression** `pV->z * s`
- [L1823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1823) **return_statement** `return pOut;`


### D3DXVECTOR3* D3DXVec3Lerp ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2, FLOAT s ) — [L1826–1839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1826-L1839)

`D3DXINLINE D3DXVECTOR3* D3DXVec3Lerp ( D3DXVECTOR3 *pOut, CONST D3DXVECTOR3 *pV1, CONST D3DXVECTOR3 *pV2, FLOAT s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1831) **binary_expression** `!pOut \|\| !pV1`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1831) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1831) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1831) **unary_expression** `!pOut`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1831) **unary_expression** `!pV1`
- [L1831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1831) **unary_expression** `!pV2`
- [L1832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1832) **return_statement** `return NULL;`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1835) **assignment_expression** `pOut->x = pV1->x + s * (pV2->x - pV1->x)`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1835) **binary_expression** `pV1->x + s * (pV2->x - pV1->x)`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1835) **binary_expression** `pV2->x - pV1->x`
- [L1835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1835) **binary_expression** `s * (pV2->x - pV1->x)`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1836) **assignment_expression** `pOut->y = pV1->y + s * (pV2->y - pV1->y)`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1836) **binary_expression** `pV1->y + s * (pV2->y - pV1->y)`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1836) **binary_expression** `pV2->y - pV1->y`
- [L1836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1836) **binary_expression** `s * (pV2->y - pV1->y)`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1837) **assignment_expression** `pOut->z = pV1->z + s * (pV2->z - pV1->z)`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1837) **binary_expression** `pV1->z + s * (pV2->z - pV1->z)`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1837) **binary_expression** `pV2->z - pV1->z`
- [L1837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1837) **binary_expression** `s * (pV2->z - pV1->z)`
- [L1838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1838) **return_statement** `return pOut;`


### D3DXVec4Length — [L1846–1859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1846-L1859)

`D3DXINLINE FLOAT D3DXVec4Length ( CONST D3DXVECTOR4 *pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1850) **if_statement** `if(!pV)`
- [L1850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1850) **unary_expression** `!pV`
- [L1851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1851) **return_statement** `return 0.0f;`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->w * pV->w`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->x * pV->x`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->y * pV->y`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **binary_expression** `pV->z * pV->z`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **call_expression** `sqrtf(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w)`
- [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855) **return_statement** `return sqrtf(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w);`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->w * pV->w`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->x * pV->x`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->y * pV->y`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **binary_expression** `pV->z * pV->z`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **call_expression** `sqrt(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w)`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **cast_expression** `(FLOAT) sqrt(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w)`
- [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857) **return_statement** `return (FLOAT) sqrt(pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w);`


### D3DXVec4LengthSq — [L1861–1870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1861-L1870)

`D3DXINLINE FLOAT D3DXVec4LengthSq ( CONST D3DXVECTOR4 *pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1865) **if_statement** `if(!pV)`
- [L1865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1865) **unary_expression** `!pV`
- [L1866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1866) **return_statement** `return 0.0f;`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->w * pV->w`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->x * pV->x`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->y * pV->y`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **binary_expression** `pV->z * pV->z`
- [L1869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1869) **return_statement** `return pV->x * pV->x + pV->y * pV->y + pV->z * pV->z + pV->w * pV->w;`


### D3DXVec4Dot — [L1872–1881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1872-L1881)

`D3DXINLINE FLOAT D3DXVec4Dot ( CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1876) **binary_expression** `!pV1 \|\| !pV2`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1876) **if_statement** `if(!pV1 \|\| !pV2)`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1876) **unary_expression** `!pV1`
- [L1876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1876) **unary_expression** `!pV2`
- [L1877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1877) **return_statement** `return 0.0f;`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->w * pV2->w`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->x * pV2->x`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->x * pV2->x + pV1->y * pV2->y`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->x * pV2->x + pV1->y * pV2->y + pV1->z * pV2->z`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->x * pV2->x + pV1->y * pV2->y + pV1->z * pV2->z + pV1->w * pV2->w`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->y * pV2->y`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **binary_expression** `pV1->z * pV2->z`
- [L1880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1880) **return_statement** `return pV1->x * pV2->x + pV1->y * pV2->y + pV1->z * pV2->z + pV1->w * pV2->w;`


### D3DXVECTOR4* D3DXVec4Add ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2) — [L1883–1896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1883-L1896)

`D3DXINLINE D3DXVECTOR4* D3DXVec4Add ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1887) **binary_expression** `!pOut \|\| !pV1`
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1887) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1887) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1887) **unary_expression** `!pOut`
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1887) **unary_expression** `!pV1`
- [L1887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1887) **unary_expression** `!pV2`
- [L1888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1888) **return_statement** `return NULL;`
- [L1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1891) **assignment_expression** `pOut->x = pV1->x + pV2->x`
- [L1891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1891) **binary_expression** `pV1->x + pV2->x`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1892) **assignment_expression** `pOut->y = pV1->y + pV2->y`
- [L1892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1892) **binary_expression** `pV1->y + pV2->y`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1893) **assignment_expression** `pOut->z = pV1->z + pV2->z`
- [L1893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1893) **binary_expression** `pV1->z + pV2->z`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1894) **assignment_expression** `pOut->w = pV1->w + pV2->w`
- [L1894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1894) **binary_expression** `pV1->w + pV2->w`
- [L1895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1895) **return_statement** `return pOut;`


### D3DXVECTOR4* D3DXVec4Subtract ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2) — [L1898–1911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1898-L1911)

`D3DXINLINE D3DXVECTOR4* D3DXVec4Subtract ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1902) **binary_expression** `!pOut \|\| !pV1`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1902) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1902) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1902) **unary_expression** `!pOut`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1902) **unary_expression** `!pV1`
- [L1902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1902) **unary_expression** `!pV2`
- [L1903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1903) **return_statement** `return NULL;`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1906) **assignment_expression** `pOut->x = pV1->x - pV2->x`
- [L1906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1906) **binary_expression** `pV1->x - pV2->x`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1907) **assignment_expression** `pOut->y = pV1->y - pV2->y`
- [L1907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1907) **binary_expression** `pV1->y - pV2->y`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1908) **assignment_expression** `pOut->z = pV1->z - pV2->z`
- [L1908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1908) **binary_expression** `pV1->z - pV2->z`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1909) **assignment_expression** `pOut->w = pV1->w - pV2->w`
- [L1909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1909) **binary_expression** `pV1->w - pV2->w`
- [L1910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1910) **return_statement** `return pOut;`


### D3DXVECTOR4* D3DXVec4Minimize ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2) — [L1913–1926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1913-L1926)

`D3DXINLINE D3DXVECTOR4* D3DXVec4Minimize ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1917) **binary_expression** `!pOut \|\| !pV1`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1917) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1917) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1917) **unary_expression** `!pOut`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1917) **unary_expression** `!pV1`
- [L1917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1917) **unary_expression** `!pV2`
- [L1918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1918) **return_statement** `return NULL;`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1921) **assignment_expression** `pOut->x = pV1->x < pV2->x ? pV1->x : pV2->x`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1921) **binary_expression** `pV1->x < pV2->x`
- [L1921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1921) **conditional_expression** `pV1->x < pV2->x ? pV1->x : pV2->x`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1922) **assignment_expression** `pOut->y = pV1->y < pV2->y ? pV1->y : pV2->y`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1922) **binary_expression** `pV1->y < pV2->y`
- [L1922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1922) **conditional_expression** `pV1->y < pV2->y ? pV1->y : pV2->y`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1923) **assignment_expression** `pOut->z = pV1->z < pV2->z ? pV1->z : pV2->z`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1923) **binary_expression** `pV1->z < pV2->z`
- [L1923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1923) **conditional_expression** `pV1->z < pV2->z ? pV1->z : pV2->z`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1924) **assignment_expression** `pOut->w = pV1->w < pV2->w ? pV1->w : pV2->w`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1924) **binary_expression** `pV1->w < pV2->w`
- [L1924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1924) **conditional_expression** `pV1->w < pV2->w ? pV1->w : pV2->w`
- [L1925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1925) **return_statement** `return pOut;`


### D3DXVECTOR4* D3DXVec4Maximize ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2) — [L1928–1941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1928-L1941)

`D3DXINLINE D3DXVECTOR4* D3DXVec4Maximize ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1932) **binary_expression** `!pOut \|\| !pV1`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1932) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1932) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1932) **unary_expression** `!pOut`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1932) **unary_expression** `!pV1`
- [L1932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1932) **unary_expression** `!pV2`
- [L1933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1933) **return_statement** `return NULL;`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1936) **assignment_expression** `pOut->x = pV1->x > pV2->x ? pV1->x : pV2->x`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1936) **binary_expression** `pV1->x > pV2->x`
- [L1936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1936) **conditional_expression** `pV1->x > pV2->x ? pV1->x : pV2->x`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1937) **assignment_expression** `pOut->y = pV1->y > pV2->y ? pV1->y : pV2->y`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1937) **binary_expression** `pV1->y > pV2->y`
- [L1937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1937) **conditional_expression** `pV1->y > pV2->y ? pV1->y : pV2->y`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1938) **assignment_expression** `pOut->z = pV1->z > pV2->z ? pV1->z : pV2->z`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1938) **binary_expression** `pV1->z > pV2->z`
- [L1938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1938) **conditional_expression** `pV1->z > pV2->z ? pV1->z : pV2->z`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1939) **assignment_expression** `pOut->w = pV1->w > pV2->w ? pV1->w : pV2->w`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1939) **binary_expression** `pV1->w > pV2->w`
- [L1939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1939) **conditional_expression** `pV1->w > pV2->w ? pV1->w : pV2->w`
- [L1940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1940) **return_statement** `return pOut;`


### D3DXVECTOR4* D3DXVec4Scale ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV, FLOAT s) — [L1943–1956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1943-L1956)

`D3DXINLINE D3DXVECTOR4* D3DXVec4Scale ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV, FLOAT s)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1947) **binary_expression** `!pOut \|\| !pV`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1947) **if_statement** `if(!pOut \|\| !pV)`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1947) **unary_expression** `!pOut`
- [L1947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1947) **unary_expression** `!pV`
- [L1948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1948) **return_statement** `return NULL;`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1951) **assignment_expression** `pOut->x = pV->x * s`
- [L1951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1951) **binary_expression** `pV->x * s`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1952) **assignment_expression** `pOut->y = pV->y * s`
- [L1952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1952) **binary_expression** `pV->y * s`
- [L1953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1953) **assignment_expression** `pOut->z = pV->z * s`
- [L1953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1953) **binary_expression** `pV->z * s`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1954) **assignment_expression** `pOut->w = pV->w * s`
- [L1954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1954) **binary_expression** `pV->w * s`
- [L1955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1955) **return_statement** `return pOut;`


### D3DXVECTOR4* D3DXVec4Lerp ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2, FLOAT s ) — [L1958–1972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1958-L1972)

`D3DXINLINE D3DXVECTOR4* D3DXVec4Lerp ( D3DXVECTOR4 *pOut, CONST D3DXVECTOR4 *pV1, CONST D3DXVECTOR4 *pV2, FLOAT s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1963) **binary_expression** `!pOut \|\| !pV1`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1963) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1963) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1963) **unary_expression** `!pOut`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1963) **unary_expression** `!pV1`
- [L1963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1963) **unary_expression** `!pV2`
- [L1964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1964) **return_statement** `return NULL;`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1967) **assignment_expression** `pOut->x = pV1->x + s * (pV2->x - pV1->x)`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1967) **binary_expression** `pV1->x + s * (pV2->x - pV1->x)`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1967) **binary_expression** `pV2->x - pV1->x`
- [L1967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1967) **binary_expression** `s * (pV2->x - pV1->x)`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1968) **assignment_expression** `pOut->y = pV1->y + s * (pV2->y - pV1->y)`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1968) **binary_expression** `pV1->y + s * (pV2->y - pV1->y)`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1968) **binary_expression** `pV2->y - pV1->y`
- [L1968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1968) **binary_expression** `s * (pV2->y - pV1->y)`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1969) **assignment_expression** `pOut->z = pV1->z + s * (pV2->z - pV1->z)`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1969) **binary_expression** `pV1->z + s * (pV2->z - pV1->z)`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1969) **binary_expression** `pV2->z - pV1->z`
- [L1969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1969) **binary_expression** `s * (pV2->z - pV1->z)`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1970) **assignment_expression** `pOut->w = pV1->w + s * (pV2->w - pV1->w)`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1970) **binary_expression** `pV1->w + s * (pV2->w - pV1->w)`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1970) **binary_expression** `pV2->w - pV1->w`
- [L1970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1970) **binary_expression** `s * (pV2->w - pV1->w)`
- [L1971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1971) **return_statement** `return pOut;`


### D3DXMatrixIdentity — [L1979–1994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1979-L1994)

`D3DXINLINE D3DXMATRIX* D3DXMatrixIdentity ( D3DXMATRIX *pOut )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1983) **if_statement** `if(!pOut)`
- [L1983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1983) **unary_expression** `!pOut`
- [L1984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1984) **return_statement** `return NULL;`
- [L1987–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1987-L1990) **assignment_expression** `pOut->m[0][1] = pOut->m[0][2] = pOut->m[0][3] = pOut->m[1][0] = pOut->m[1][2] = pOut->m[1][3] = pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1987–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1987-L1990) **assignment_expression** `pOut->m[0][2] = pOut->m[0][3] = pOut->m[1][0] = pOut->m[1][2] = pOut->m[1][3] = pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1987–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1987-L1990) **assignment_expression** `pOut->m[0][3] = pOut->m[1][0] = pOut->m[1][2] = pOut->m[1][3] = pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1988–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1988-L1990) **assignment_expression** `pOut->m[1][0] = pOut->m[1][2] = pOut->m[1][3] = pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1988–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1988-L1990) **assignment_expression** `pOut->m[1][2] = pOut->m[1][3] = pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1988–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1988-L1990) **assignment_expression** `pOut->m[1][3] = pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1989–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1989-L1990) **assignment_expression** `pOut->m[2][0] = pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1989–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1989-L1990) **assignment_expression** `pOut->m[2][1] = pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1989–1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1989-L1990) **assignment_expression** `pOut->m[2][3] = pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1990) **assignment_expression** `pOut->m[3][0] = pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1990) **assignment_expression** `pOut->m[3][1] = pOut->m[3][2] = 0.0f`
- [L1990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1990) **assignment_expression** `pOut->m[3][2] = 0.0f`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1992) **assignment_expression** `pOut->m[0][0] = pOut->m[1][1] = pOut->m[2][2] = pOut->m[3][3] = 1.0f`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1992) **assignment_expression** `pOut->m[1][1] = pOut->m[2][2] = pOut->m[3][3] = 1.0f`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1992) **assignment_expression** `pOut->m[2][2] = pOut->m[3][3] = 1.0f`
- [L1992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1992) **assignment_expression** `pOut->m[3][3] = 1.0f`
- [L1993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1993) **return_statement** `return pOut;`


### D3DXMatrixIsIdentity — [L1997–2009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1997-L2009)

`D3DXINLINE BOOL D3DXMatrixIsIdentity ( CONST D3DXMATRIX *pM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2001) **if_statement** `if(!pM)`
- [L2001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2001) **unary_expression** `!pM`
- [L2002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2002) **return_statement** `return FALSE;`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][0] == 1.0f`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][1] == 0.0f`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][2] == 0.0f`
- [L2005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005) **binary_expression** `pM->m[0][3] == 0.0f`
- [L2005–2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2006) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f`
- [L2005–2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2006) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f`
- [L2005–2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2006) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f`
- [L2005–2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2006) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f`
- [L2005–2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2007) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f`
- [L2005–2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2007) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f`
- [L2005–2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2007) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f`
- [L2005–2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2007) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f && pM->m[2][3] == 0.0f`
- [L2005–2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2008) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f && pM->m[2][3] == 0.0f && pM->m[3][0] == 0.0f`
- [L2005–2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2008) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f && pM->m[2][3] == 0.0f && pM->m[3][0] == 0.0f && pM->m[3][1] == 0.0f`
- [L2005–2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2008) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f && pM->m[2][3] == 0.0f && pM->m[3][0] == 0.0f && pM->m[3][1] == 0.0f && pM->m[3][2] == 0.0f`
- [L2005–2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2008) **binary_expression** `pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f && pM->m[2][3] == 0.0f && pM->m[3][0] == 0.0f && pM->m[3][1] == 0.0f && pM->m[3][2] == 0.0f && pM->m[3][3] == 1.0f`
- [L2005–2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2005-L2008) **return_statement** `return pM->m[0][0] == 1.0f && pM->m[0][1] == 0.0f && pM->m[0][2] == 0.0f && pM->m[0][3] == 0.0f && pM->m[1][0] == 0.0f && pM->m[1][1] == 1.0f && pM->m[1][2] == 0.0f && pM->m[1][3] == 0.0f && pM->m[2][0] == 0.0f && pM->m[2][1] == 0.0f && pM->m[2][2] == 1.0f && pM->m[2][3] == 0.0f && pM->m[3][0] == 0.0f && pM->m[3][1] == 0.0f && pM->m[3][2] == 0.0f && pM->m[3][3] == 1.0f;`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2006) **binary_expression** `pM->m[1][0] == 0.0f`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2006) **binary_expression** `pM->m[1][1] == 1.0f`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2006) **binary_expression** `pM->m[1][2] == 0.0f`
- [L2006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2006) **binary_expression** `pM->m[1][3] == 0.0f`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2007) **binary_expression** `pM->m[2][0] == 0.0f`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2007) **binary_expression** `pM->m[2][1] == 0.0f`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2007) **binary_expression** `pM->m[2][2] == 1.0f`
- [L2007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2007) **binary_expression** `pM->m[2][3] == 0.0f`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2008) **binary_expression** `pM->m[3][0] == 0.0f`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2008) **binary_expression** `pM->m[3][1] == 0.0f`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2008) **binary_expression** `pM->m[3][2] == 0.0f`
- [L2008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2008) **binary_expression** `pM->m[3][3] == 1.0f`


### D3DXQuaternionLength — [L2016–2029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2016-L2029)

`D3DXINLINE FLOAT D3DXQuaternionLength ( CONST D3DXQUATERNION *pQ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2020) **if_statement** `if(!pQ)`
- [L2020](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2020) **unary_expression** `!pQ`
- [L2021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2021) **return_statement** `return 0.0f;`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->w * pQ->w`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->x * pQ->x`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->y * pQ->y`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **binary_expression** `pQ->z * pQ->z`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **call_expression** `sqrtf(pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w)`
- [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025) **return_statement** `return sqrtf(pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w);`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->w * pQ->w`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->x * pQ->x`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->y * pQ->y`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **binary_expression** `pQ->z * pQ->z`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **call_expression** `sqrt(pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w)`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **cast_expression** `(FLOAT) sqrt(pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w)`
- [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027) **return_statement** `return (FLOAT) sqrt(pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w);`


### D3DXQuaternionLengthSq — [L2031–2040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2031-L2040)

`D3DXINLINE FLOAT D3DXQuaternionLengthSq ( CONST D3DXQUATERNION *pQ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2035) **if_statement** `if(!pQ)`
- [L2035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2035) **unary_expression** `!pQ`
- [L2036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2036) **return_statement** `return 0.0f;`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->w * pQ->w`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->x * pQ->x`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->y * pQ->y`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **binary_expression** `pQ->z * pQ->z`
- [L2039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2039) **return_statement** `return pQ->x * pQ->x + pQ->y * pQ->y + pQ->z * pQ->z + pQ->w * pQ->w;`


### D3DXQuaternionDot — [L2042–2051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2042-L2051)

`D3DXINLINE FLOAT D3DXQuaternionDot ( CONST D3DXQUATERNION *pQ1, CONST D3DXQUATERNION *pQ2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2046) **binary_expression** `!pQ1 \|\| !pQ2`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2046) **if_statement** `if(!pQ1 \|\| !pQ2)`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2046) **unary_expression** `!pQ1`
- [L2046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2046) **unary_expression** `!pQ2`
- [L2047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2047) **return_statement** `return 0.0f;`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->w * pQ2->w`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->x * pQ2->x`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->x * pQ2->x + pQ1->y * pQ2->y`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->x * pQ2->x + pQ1->y * pQ2->y + pQ1->z * pQ2->z`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->x * pQ2->x + pQ1->y * pQ2->y + pQ1->z * pQ2->z + pQ1->w * pQ2->w`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->y * pQ2->y`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **binary_expression** `pQ1->z * pQ2->z`
- [L2050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2050) **return_statement** `return pQ1->x * pQ2->x + pQ1->y * pQ2->y + pQ1->z * pQ2->z + pQ1->w * pQ2->w;`


### D3DXQUATERNION* D3DXQuaternionIdentity ( D3DXQUATERNION *pOut ) — [L2054–2065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2054-L2065)

`D3DXINLINE D3DXQUATERNION* D3DXQuaternionIdentity ( D3DXQUATERNION *pOut )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2058) **if_statement** `if(!pOut)`
- [L2058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2058) **unary_expression** `!pOut`
- [L2059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2059) **return_statement** `return NULL;`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2062) **assignment_expression** `pOut->x = pOut->y = pOut->z = 0.0f`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2062) **assignment_expression** `pOut->y = pOut->z = 0.0f`
- [L2062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2062) **assignment_expression** `pOut->z = 0.0f`
- [L2063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2063) **assignment_expression** `pOut->w = 1.0f`
- [L2064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2064) **return_statement** `return pOut;`


### D3DXQuaternionIsIdentity — [L2067–2076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2067-L2076)

`D3DXINLINE BOOL D3DXQuaternionIsIdentity ( CONST D3DXQUATERNION *pQ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2071) **if_statement** `if(!pQ)`
- [L2071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2071) **unary_expression** `!pQ`
- [L2072](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2072) **return_statement** `return FALSE;`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->w == 1.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->x == 0.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->x == 0.0f && pQ->y == 0.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->x == 0.0f && pQ->y == 0.0f && pQ->z == 0.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->x == 0.0f && pQ->y == 0.0f && pQ->z == 0.0f && pQ->w == 1.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->y == 0.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **binary_expression** `pQ->z == 0.0f`
- [L2075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2075) **return_statement** `return pQ->x == 0.0f && pQ->y == 0.0f && pQ->z == 0.0f && pQ->w == 1.0f;`


### D3DXQUATERNION* D3DXQuaternionConjugate ( D3DXQUATERNION *pOut, CONST D3DXQUATERNION *pQ ) — [L2079–2092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2079-L2092)

`D3DXINLINE D3DXQUATERNION* D3DXQuaternionConjugate ( D3DXQUATERNION *pOut, CONST D3DXQUATERNION *pQ )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2083) **binary_expression** `!pOut \|\| !pQ`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2083) **if_statement** `if(!pOut \|\| !pQ)`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2083) **unary_expression** `!pOut`
- [L2083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2083) **unary_expression** `!pQ`
- [L2084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2084) **return_statement** `return NULL;`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2087) **assignment_expression** `pOut->x = -pQ->x`
- [L2087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2087) **unary_expression** `-pQ->x`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2088) **assignment_expression** `pOut->y = -pQ->y`
- [L2088](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2088) **unary_expression** `-pQ->y`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2089) **assignment_expression** `pOut->z = -pQ->z`
- [L2089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2089) **unary_expression** `-pQ->z`
- [L2090](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2090) **assignment_expression** `pOut->w = pQ->w`
- [L2091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2091) **return_statement** `return pOut;`


### D3DXPlaneDot — [L2099–2108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2099-L2108)

`D3DXINLINE FLOAT D3DXPlaneDot ( CONST D3DXPLANE *pP, CONST D3DXVECTOR4 *pV)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2103) **binary_expression** `!pP \|\| !pV`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2103) **if_statement** `if(!pP \|\| !pV)`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2103) **unary_expression** `!pP`
- [L2103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2103) **unary_expression** `!pV`
- [L2104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2104) **return_statement** `return 0.0f;`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->a * pV->x`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->a * pV->x + pP->b * pV->y`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->a * pV->x + pP->b * pV->y + pP->c * pV->z`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->a * pV->x + pP->b * pV->y + pP->c * pV->z + pP->d * pV->w`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->b * pV->y`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->c * pV->z`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **binary_expression** `pP->d * pV->w`
- [L2107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2107) **return_statement** `return pP->a * pV->x + pP->b * pV->y + pP->c * pV->z + pP->d * pV->w;`


### D3DXPlaneDotCoord — [L2110–2119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2110-L2119)

`D3DXINLINE FLOAT D3DXPlaneDotCoord ( CONST D3DXPLANE *pP, CONST D3DXVECTOR3 *pV)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2114) **binary_expression** `!pP \|\| !pV`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2114) **if_statement** `if(!pP \|\| !pV)`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2114) **unary_expression** `!pP`
- [L2114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2114) **unary_expression** `!pV`
- [L2115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2115) **return_statement** `return 0.0f;`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **binary_expression** `pP->a * pV->x`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **binary_expression** `pP->a * pV->x + pP->b * pV->y`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **binary_expression** `pP->a * pV->x + pP->b * pV->y + pP->c * pV->z`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **binary_expression** `pP->a * pV->x + pP->b * pV->y + pP->c * pV->z + pP->d`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **binary_expression** `pP->b * pV->y`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **binary_expression** `pP->c * pV->z`
- [L2118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2118) **return_statement** `return pP->a * pV->x + pP->b * pV->y + pP->c * pV->z + pP->d;`


### D3DXPlaneDotNormal — [L2121–2130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2121-L2130)

`D3DXINLINE FLOAT D3DXPlaneDotNormal ( CONST D3DXPLANE *pP, CONST D3DXVECTOR3 *pV)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2125) **binary_expression** `!pP \|\| !pV`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2125) **if_statement** `if(!pP \|\| !pV)`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2125) **unary_expression** `!pP`
- [L2125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2125) **unary_expression** `!pV`
- [L2126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2126) **return_statement** `return 0.0f;`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2129) **binary_expression** `pP->a * pV->x`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2129) **binary_expression** `pP->a * pV->x + pP->b * pV->y`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2129) **binary_expression** `pP->a * pV->x + pP->b * pV->y + pP->c * pV->z`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2129) **binary_expression** `pP->b * pV->y`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2129) **binary_expression** `pP->c * pV->z`
- [L2129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2129) **return_statement** `return pP->a * pV->x + pP->b * pV->y + pP->c * pV->z;`


### D3DXPlaneScale — [L2132–2145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2132-L2145)

`D3DXINLINE D3DXPLANE* D3DXPlaneScale (D3DXPLANE *pOut, CONST D3DXPLANE *pP, FLOAT s)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2136) **binary_expression** `!pOut \|\| !pP`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2136) **if_statement** `if(!pOut \|\| !pP)`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2136) **unary_expression** `!pOut`
- [L2136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2136) **unary_expression** `!pP`
- [L2137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2137) **return_statement** `return NULL;`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2140) **assignment_expression** `pOut->a = pP->a * s`
- [L2140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2140) **binary_expression** `pP->a * s`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2141) **assignment_expression** `pOut->b = pP->b * s`
- [L2141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2141) **binary_expression** `pP->b * s`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2142) **assignment_expression** `pOut->c = pP->c * s`
- [L2142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2142) **binary_expression** `pP->c * s`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2143) **assignment_expression** `pOut->d = pP->d * s`
- [L2143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2143) **binary_expression** `pP->d * s`
- [L2144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2144) **return_statement** `return pOut;`


### D3DXColorNegative — [L2152–2165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2152-L2165)

`D3DXINLINE D3DXCOLOR* D3DXColorNegative (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2156) **binary_expression** `!pOut \|\| !pC`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2156) **if_statement** `if(!pOut \|\| !pC)`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2156) **unary_expression** `!pC`
- [L2156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2156) **unary_expression** `!pOut`
- [L2157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2157) **return_statement** `return NULL;`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2160) **assignment_expression** `pOut->r = 1.0f - pC->r`
- [L2160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2160) **binary_expression** `1.0f - pC->r`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2161) **assignment_expression** `pOut->g = 1.0f - pC->g`
- [L2161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2161) **binary_expression** `1.0f - pC->g`
- [L2162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2162) **assignment_expression** `pOut->b = 1.0f - pC->b`
- [L2162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2162) **binary_expression** `1.0f - pC->b`
- [L2163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2163) **assignment_expression** `pOut->a = pC->a`
- [L2164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2164) **return_statement** `return pOut;`


### D3DXColorAdd — [L2167–2180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2167-L2180)

`D3DXINLINE D3DXCOLOR* D3DXColorAdd (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2171) **binary_expression** `!pOut \|\| !pC1`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2171) **binary_expression** `!pOut \|\| !pC1 \|\| !pC2`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2171) **if_statement** `if(!pOut \|\| !pC1 \|\| !pC2)`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2171) **unary_expression** `!pC1`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2171) **unary_expression** `!pC2`
- [L2171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2171) **unary_expression** `!pOut`
- [L2172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2172) **return_statement** `return NULL;`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2175) **assignment_expression** `pOut->r = pC1->r + pC2->r`
- [L2175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2175) **binary_expression** `pC1->r + pC2->r`
- [L2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2176) **assignment_expression** `pOut->g = pC1->g + pC2->g`
- [L2176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2176) **binary_expression** `pC1->g + pC2->g`
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2177) **assignment_expression** `pOut->b = pC1->b + pC2->b`
- [L2177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2177) **binary_expression** `pC1->b + pC2->b`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2178) **assignment_expression** `pOut->a = pC1->a + pC2->a`
- [L2178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2178) **binary_expression** `pC1->a + pC2->a`
- [L2179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2179) **return_statement** `return pOut;`


### D3DXColorSubtract — [L2182–2195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2182-L2195)

`D3DXINLINE D3DXCOLOR* D3DXColorSubtract (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2186) **binary_expression** `!pOut \|\| !pC1`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2186) **binary_expression** `!pOut \|\| !pC1 \|\| !pC2`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2186) **if_statement** `if(!pOut \|\| !pC1 \|\| !pC2)`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2186) **unary_expression** `!pC1`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2186) **unary_expression** `!pC2`
- [L2186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2186) **unary_expression** `!pOut`
- [L2187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2187) **return_statement** `return NULL;`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2190) **assignment_expression** `pOut->r = pC1->r - pC2->r`
- [L2190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2190) **binary_expression** `pC1->r - pC2->r`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2191) **assignment_expression** `pOut->g = pC1->g - pC2->g`
- [L2191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2191) **binary_expression** `pC1->g - pC2->g`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2192) **assignment_expression** `pOut->b = pC1->b - pC2->b`
- [L2192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2192) **binary_expression** `pC1->b - pC2->b`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2193) **assignment_expression** `pOut->a = pC1->a - pC2->a`
- [L2193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2193) **binary_expression** `pC1->a - pC2->a`
- [L2194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2194) **return_statement** `return pOut;`


### D3DXColorScale — [L2197–2210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2197-L2210)

`D3DXINLINE D3DXCOLOR* D3DXColorScale (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC, FLOAT s)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2201) **binary_expression** `!pOut \|\| !pC`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2201) **if_statement** `if(!pOut \|\| !pC)`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2201) **unary_expression** `!pC`
- [L2201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2201) **unary_expression** `!pOut`
- [L2202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2202) **return_statement** `return NULL;`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2205) **assignment_expression** `pOut->r = pC->r * s`
- [L2205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2205) **binary_expression** `pC->r * s`
- [L2206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2206) **assignment_expression** `pOut->g = pC->g * s`
- [L2206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2206) **binary_expression** `pC->g * s`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2207) **assignment_expression** `pOut->b = pC->b * s`
- [L2207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2207) **binary_expression** `pC->b * s`
- [L2208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2208) **assignment_expression** `pOut->a = pC->a * s`
- [L2208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2208) **binary_expression** `pC->a * s`
- [L2209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2209) **return_statement** `return pOut;`


### D3DXColorModulate — [L2212–2225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2212-L2225)

`D3DXINLINE D3DXCOLOR* D3DXColorModulate (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2216) **binary_expression** `!pOut \|\| !pC1`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2216) **binary_expression** `!pOut \|\| !pC1 \|\| !pC2`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2216) **if_statement** `if(!pOut \|\| !pC1 \|\| !pC2)`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2216) **unary_expression** `!pC1`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2216) **unary_expression** `!pC2`
- [L2216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2216) **unary_expression** `!pOut`
- [L2217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2217) **return_statement** `return NULL;`
- [L2220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2220) **assignment_expression** `pOut->r = pC1->r * pC2->r`
- [L2220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2220) **binary_expression** `pC1->r * pC2->r`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2221) **assignment_expression** `pOut->g = pC1->g * pC2->g`
- [L2221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2221) **binary_expression** `pC1->g * pC2->g`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2222) **assignment_expression** `pOut->b = pC1->b * pC2->b`
- [L2222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2222) **binary_expression** `pC1->b * pC2->b`
- [L2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2223) **assignment_expression** `pOut->a = pC1->a * pC2->a`
- [L2223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2223) **binary_expression** `pC1->a * pC2->a`
- [L2224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2224) **return_statement** `return pOut;`


### D3DXColorLerp — [L2227–2240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2227-L2240)

`D3DXINLINE D3DXCOLOR* D3DXColorLerp (D3DXCOLOR *pOut, CONST D3DXCOLOR *pC1, CONST D3DXCOLOR *pC2, FLOAT s)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2231) **binary_expression** `!pOut \|\| !pC1`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2231) **binary_expression** `!pOut \|\| !pC1 \|\| !pC2`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2231) **if_statement** `if(!pOut \|\| !pC1 \|\| !pC2)`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2231) **unary_expression** `!pC1`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2231) **unary_expression** `!pC2`
- [L2231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2231) **unary_expression** `!pOut`
- [L2232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2232) **return_statement** `return NULL;`
- [L2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2235) **assignment_expression** `pOut->r = pC1->r + s * (pC2->r - pC1->r)`
- [L2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2235) **binary_expression** `pC1->r + s * (pC2->r - pC1->r)`
- [L2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2235) **binary_expression** `pC2->r - pC1->r`
- [L2235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2235) **binary_expression** `s * (pC2->r - pC1->r)`
- [L2236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2236) **assignment_expression** `pOut->g = pC1->g + s * (pC2->g - pC1->g)`
- [L2236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2236) **binary_expression** `pC1->g + s * (pC2->g - pC1->g)`
- [L2236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2236) **binary_expression** `pC2->g - pC1->g`
- [L2236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2236) **binary_expression** `s * (pC2->g - pC1->g)`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2237) **assignment_expression** `pOut->b = pC1->b + s * (pC2->b - pC1->b)`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2237) **binary_expression** `pC1->b + s * (pC2->b - pC1->b)`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2237) **binary_expression** `pC2->b - pC1->b`
- [L2237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2237) **binary_expression** `s * (pC2->b - pC1->b)`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2238) **assignment_expression** `pOut->a = pC1->a + s * (pC2->a - pC1->a)`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2238) **binary_expression** `pC1->a + s * (pC2->a - pC1->a)`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2238) **binary_expression** `pC2->a - pC1->a`
- [L2238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2238) **binary_expression** `s * (pC2->a - pC1->a)`
- [L2239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2239) **return_statement** `return pOut;`


## Global, member initializer and inline expression evidence
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L114) **assignment_expression** `x += v.x`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L115) **assignment_expression** `y += v.y`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L116) **return_statement** `return *this;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L122) **assignment_expression** `x -= v.x`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L123) **assignment_expression** `y -= v.y`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L124) **return_statement** `return *this;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L329) **assignment_expression** `x += v.x`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L330) **assignment_expression** `y += v.y`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L331) **assignment_expression** `z += v.z`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L332) **return_statement** `return *this;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L338) **assignment_expression** `x -= v.x`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L339) **assignment_expression** `y -= v.y`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L340) **assignment_expression** `z -= v.z`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L341) **return_statement** `return *this;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L565) **assignment_expression** `x += v.x`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L566) **assignment_expression** `y += v.y`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L567) **assignment_expression** `z += v.z`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L568) **assignment_expression** `w += v.w`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L569) **return_statement** `return *this;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L575) **assignment_expression** `x -= v.x`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L576) **assignment_expression** `y -= v.y`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L577) **assignment_expression** `z -= v.z`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L578) **assignment_expression** `w -= v.w`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L579) **return_statement** `return *this;`
- [L982–984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L982-L984) **init_declarator** `_44) { }`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1037) **call_expression** `memcpy(&_11, &rhs, sizeof(D3DXMATRIX))`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1037) **sizeof_expression** `sizeof(D3DXMATRIX)`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1038) **return_statement** `return *this;`
- [L1099](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1099) **assignment_expression** `x += q.x`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1100) **assignment_expression** `y += q.y`
- [L1101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1101) **assignment_expression** `z += q.z`
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1102) **assignment_expression** `w += q.w`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1103) **return_statement** `return *this;`
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1109) **assignment_expression** `x -= q.x`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1110) **assignment_expression** `y -= q.y`
- [L1111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1111) **assignment_expression** `z -= q.z`
- [L1112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1112) **assignment_expression** `w -= q.w`
- [L1113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1113) **return_statement** `return *this;`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1119) **call_expression** `D3DXQuaternionMultiply(this, this, &q)`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1120) **return_statement** `return *this;`


## Call-name cross-reference candidates
- [`BYTE`](../../../symbols/1d.md#sym-1d7caa593761d5e9b3a933c7c28bf276e5fe0725): [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L992), [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1005)
- [`D3DXCOLOR`](../../../symbols/9d.md#sym-9d682ec1d0cffaa7e2871bf6a157726a4df7e547): [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503), [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511), [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517), [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523), [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530), [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537)
- [`D3DXFloat16To32Array`](../../../symbols/ce.md#sym-ce35fc6eb62de4b86cc9c977c1418a485f3a1fda): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L43), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L85), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L299), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L525), [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L769), [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1068), [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1241), [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1376)
- [`D3DXFloat32To16Array`](../../../symbols/16.md#sym-165e8044621946d9ab06f1a87ee4ef1317cef79a): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L29), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L217), [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L438), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L444), [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L445), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L446), [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L677)
- [`D3DXMATRIX`](../../../symbols/b6.md#sym-b6ee48f065713d4033c9008ec02b55c8c88aa60e): [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874), [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893), [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902), [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911), [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921), [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931)
- [`D3DXMatrixMultiply`](../../../symbols/24.md#sym-249bdaa27ba4d76a1094804d2dd509339bb0fc29): [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L818), [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L886)
- [`D3DXPLANE`](../../../symbols/3e.md#sym-3ed3d215983a5ac4c52be94be2a5ea55a2b0aae4): [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301), [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309), [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316), [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322)
- [`D3DXQUATERNION`](../../../symbols/ee.md#sym-ee3bd9258b4efaebc94baa7f4de8046e93de9b01): [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155), [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163), [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169), [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183), [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190), [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197)
- [`D3DXQuaternionMultiply`](../../../symbols/d1.md#sym-d172fed27fe79a62e2fc799c61aa6c6e8bcb0f43): [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1119), [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1176)
- [`D3DXVECTOR2`](../../../symbols/51.md#sym-51f8e8bad3457f6d711d00bd94b2473dc6ff6b18): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L155), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L163), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L169), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L175), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L182), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L188)
- [`D3DXVECTOR3`](../../../symbols/e4.md#sym-e461270ea9c28dcf7b1678cafebe413972ea086e): [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L374), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L382), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L388), [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L394), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L401), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L408)
- [`D3DXVECTOR4`](../../../symbols/4a.md#sym-4afa83b71c434eaf6234b020c1ba5fff37b3918d): [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L614), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L622), [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L628), [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L634), [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L641), [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L647)
- [`DWORD`](../../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402), [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403), [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404), [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405)
- [`memcmp`](../../../symbols/f7.md#sym-f7d1d081ce689f65415b0bb7b2c869f919d84e2f): [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L941), [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L947)
- [`memcpy`](../../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L752), [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L758), [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1037)
- [`sqrt`](../../../symbols/72.md#sym-72f3153cdbbfbaaca9285b4d7d97df1c90194172): [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580), [L1712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1712), [L1857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1857), [L2027](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2027)
- [`sqrtf`](../../../symbols/1e.md#sym-1e94f509d29a6859bb305fc501b80fc5b3df4b6c): [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1578), [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710), [L1855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1855), [L2025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L2025)
- [`static_cast`](../../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1017), [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1028)


## Lexical fallback (review macro or parser coverage)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L49) `D3DXFLOAT16::operator == ( CONST D3DXFLOAT16& f ) const`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L55) `D3DXFLOAT16::operator != ( CONST D3DXFLOAT16& f ) const`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L66) `D3DXVECTOR2::D3DXVECTOR2( CONST FLOAT *pf )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L78) `D3DXVECTOR2::D3DXVECTOR2( CONST D3DXFLOAT16 *pf )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L98) `D3DXVECTOR2::operator FLOAT* ()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L104) `D3DXVECTOR2::operator CONST FLOAT* () const`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L112) `D3DXVECTOR2::operator += ( CONST D3DXVECTOR2& v )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L120) `D3DXVECTOR2::operator -= ( CONST D3DXVECTOR2& v )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L128) `D3DXVECTOR2::operator *= ( FLOAT f )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L136) `D3DXVECTOR2::operator /= ( FLOAT f )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L147) `D3DXVECTOR2::operator + () const`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L153) `D3DXVECTOR2::operator - () const`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L161) `D3DXVECTOR2::operator + ( CONST D3DXVECTOR2& v ) const`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L167) `D3DXVECTOR2::operator - ( CONST D3DXVECTOR2& v ) const`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L173) `D3DXVECTOR2::operator * ( FLOAT f ) const`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L179) `D3DXVECTOR2::operator / ( FLOAT f ) const`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L186) `operator * ( FLOAT f, CONST D3DXVECTOR2& v )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L192) `D3DXVECTOR2::operator == ( CONST D3DXVECTOR2& v ) const`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L198) `D3DXVECTOR2::operator != ( CONST D3DXVECTOR2& v ) const`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L210) `D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST FLOAT *pf )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L221) `D3DXVECTOR2_16F::D3DXVECTOR2_16F( CONST D3DXFLOAT16 *pf )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L241) `D3DXVECTOR2_16F::operator D3DXFLOAT16* ()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L247) `D3DXVECTOR2_16F::operator CONST D3DXFLOAT16* () const`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L255) `D3DXVECTOR2_16F::operator == ( CONST D3DXVECTOR2_16F &v ) const`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L261) `D3DXVECTOR2_16F::operator != ( CONST D3DXVECTOR2_16F &v ) const`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L271) `D3DXVECTOR3::D3DXVECTOR3( CONST FLOAT *pf )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L292) `D3DXVECTOR3::D3DXVECTOR3( CONST D3DXFLOAT16 *pf )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L313) `D3DXVECTOR3::operator FLOAT* ()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L319) `D3DXVECTOR3::operator CONST FLOAT* () const`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L327) `D3DXVECTOR3::operator += ( CONST D3DXVECTOR3& v )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L336) `D3DXVECTOR3::operator -= ( CONST D3DXVECTOR3& v )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L345) `D3DXVECTOR3::operator *= ( FLOAT f )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L354) `D3DXVECTOR3::operator /= ( FLOAT f )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L366) `D3DXVECTOR3::operator + () const`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L372) `D3DXVECTOR3::operator - () const`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L380) `D3DXVECTOR3::operator + ( CONST D3DXVECTOR3& v ) const`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L386) `D3DXVECTOR3::operator - ( CONST D3DXVECTOR3& v ) const`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L392) `D3DXVECTOR3::operator * ( FLOAT f ) const`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L398) `D3DXVECTOR3::operator / ( FLOAT f ) const`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L406) `operator * ( FLOAT f, CONST struct D3DXVECTOR3& v )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L413) `D3DXVECTOR3::operator == ( CONST D3DXVECTOR3& v ) const`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L419) `D3DXVECTOR3::operator != ( CONST D3DXVECTOR3& v ) const`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L431) `D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST FLOAT *pf )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L450) `D3DXVECTOR3_16F::D3DXVECTOR3_16F( CONST D3DXFLOAT16 *pf )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L472) `D3DXVECTOR3_16F::operator D3DXFLOAT16* ()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L478) `D3DXVECTOR3_16F::operator CONST D3DXFLOAT16* () const`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L486) `D3DXVECTOR3_16F::operator == ( CONST D3DXVECTOR3_16F &v ) const`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L493) `D3DXVECTOR3_16F::operator != ( CONST D3DXVECTOR3_16F &v ) const`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L504) `D3DXVECTOR4::D3DXVECTOR4( CONST FLOAT *pf )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L518) `D3DXVECTOR4::D3DXVECTOR4( CONST D3DXFLOAT16 *pf )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L549) `D3DXVECTOR4::operator FLOAT* ()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L555) `D3DXVECTOR4::operator CONST FLOAT* () const`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L563) `D3DXVECTOR4::operator += ( CONST D3DXVECTOR4& v )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L573) `D3DXVECTOR4::operator -= ( CONST D3DXVECTOR4& v )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L583) `D3DXVECTOR4::operator *= ( FLOAT f )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L593) `D3DXVECTOR4::operator /= ( FLOAT f )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L606) `D3DXVECTOR4::operator + () const`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L612) `D3DXVECTOR4::operator - () const`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L620) `D3DXVECTOR4::operator + ( CONST D3DXVECTOR4& v ) const`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L626) `D3DXVECTOR4::operator - ( CONST D3DXVECTOR4& v ) const`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L632) `D3DXVECTOR4::operator * ( FLOAT f ) const`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L638) `D3DXVECTOR4::operator / ( FLOAT f ) const`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L645) `operator * ( FLOAT f, CONST D3DXVECTOR4& v )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L652) `D3DXVECTOR4::operator == ( CONST D3DXVECTOR4& v ) const`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L658) `D3DXVECTOR4::operator != ( CONST D3DXVECTOR4& v ) const`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L670) `D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST FLOAT *pf )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L681) `D3DXVECTOR4_16F::D3DXVECTOR4_16F( CONST D3DXFLOAT16 *pf )`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L713) `D3DXVECTOR4_16F::operator D3DXFLOAT16* ()`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L719) `D3DXVECTOR4_16F::operator CONST D3DXFLOAT16* () const`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L727) `D3DXVECTOR4_16F::operator == ( CONST D3DXVECTOR4_16F &v ) const`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L734) `D3DXVECTOR4_16F::operator != ( CONST D3DXVECTOR4_16F &v ) const`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L745) `D3DXMATRIX::D3DXMATRIX( CONST FLOAT* pf )`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L762) `D3DXMATRIX::D3DXMATRIX( CONST D3DXFLOAT16* pf )`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L802) `D3DXMATRIX::operator FLOAT* ()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L808) `D3DXMATRIX::operator CONST FLOAT* () const`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L816) `D3DXMATRIX::operator *= ( CONST D3DXMATRIX& mat )`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L823) `D3DXMATRIX::operator += ( CONST D3DXMATRIX& mat )`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L833) `D3DXMATRIX::operator -= ( CONST D3DXMATRIX& mat )`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L843) `D3DXMATRIX::operator *= ( FLOAT f )`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L853) `D3DXMATRIX::operator /= ( FLOAT f )`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L866) `D3DXMATRIX::operator + () const`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L872) `D3DXMATRIX::operator - () const`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L883) `D3DXMATRIX::operator * ( CONST D3DXMATRIX& mat ) const`
- [L891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L891) `D3DXMATRIX::operator + ( CONST D3DXMATRIX& mat ) const`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L900) `D3DXMATRIX::operator - ( CONST D3DXMATRIX& mat ) const`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L909) `D3DXMATRIX::operator * ( FLOAT f ) const`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L918) `D3DXMATRIX::operator / ( FLOAT f ) const`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L929) `operator * ( FLOAT f, CONST D3DXMATRIX& mat )`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L939) `D3DXMATRIX::operator == ( CONST D3DXMATRIX& mat ) const`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L945) `D3DXMATRIX::operator != ( CONST D3DXMATRIX& mat ) const`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L957) `_D3DXMATRIXA16::_D3DXMATRIXA16( CONST FLOAT* f ) :`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L969) `_D3DXMATRIXA16::_D3DXMATRIXA16( CONST D3DXFLOAT16* f ) :`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L986) `D3DXINLINE void*`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L999) `D3DXINLINE void*`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1013) `_D3DXMATRIXA16::operator delete(void* p)`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1024) `_D3DXMATRIXA16::operator delete[](void* p)`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1047) `D3DXQUATERNION::D3DXQUATERNION( CONST FLOAT* pf )`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1061) `D3DXQUATERNION::D3DXQUATERNION( CONST D3DXFLOAT16* pf )`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1083) `D3DXQUATERNION::operator FLOAT* ()`
- [L1089](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1089) `D3DXQUATERNION::operator CONST FLOAT* () const`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1097) `D3DXQUATERNION::operator += ( CONST D3DXQUATERNION& q )`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1107) `D3DXQUATERNION::operator -= ( CONST D3DXQUATERNION& q )`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1117) `D3DXQUATERNION::operator *= ( CONST D3DXQUATERNION& q )`
- [L1124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1124) `D3DXQUATERNION::operator *= ( FLOAT f )`
- [L1134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1134) `D3DXQUATERNION::operator /= ( FLOAT f )`
- [L1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1147) `D3DXQUATERNION::operator + () const`
- [L1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1153) `D3DXQUATERNION::operator - () const`
- [L1161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1161) `D3DXQUATERNION::operator + ( CONST D3DXQUATERNION& q ) const`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1167) `D3DXQUATERNION::operator - ( CONST D3DXQUATERNION& q ) const`
- [L1173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1173) `D3DXQUATERNION::operator * ( CONST D3DXQUATERNION& q ) const`
- [L1181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1181) `D3DXQUATERNION::operator * ( FLOAT f ) const`
- [L1187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1187) `D3DXQUATERNION::operator / ( FLOAT f ) const`
- [L1195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1195) `operator * (FLOAT f, CONST D3DXQUATERNION& q )`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1202) `D3DXQUATERNION::operator == ( CONST D3DXQUATERNION& q ) const`
- [L1208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1208) `D3DXQUATERNION::operator != ( CONST D3DXQUATERNION& q ) const`
- [L1220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1220) `D3DXPLANE::D3DXPLANE( CONST FLOAT* pf )`
- [L1234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1234) `D3DXPLANE::D3DXPLANE( CONST D3DXFLOAT16* pf )`
- [L1256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1256) `D3DXPLANE::operator FLOAT* ()`
- [L1262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1262) `D3DXPLANE::operator CONST FLOAT* () const`
- [L1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1270) `D3DXPLANE::operator *= ( FLOAT f )`
- [L1280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1280) `D3DXPLANE::operator /= ( FLOAT f )`
- [L1293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1293) `D3DXPLANE::operator + () const`
- [L1299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1299) `D3DXPLANE::operator - () const`
- [L1307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1307) `D3DXPLANE::operator * ( FLOAT f ) const`
- [L1313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1313) `D3DXPLANE::operator / ( FLOAT f ) const`
- [L1320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1320) `operator * (FLOAT f, CONST D3DXPLANE& p )`
- [L1326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1326) `D3DXPLANE::operator == ( CONST D3DXPLANE& p ) const`
- [L1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1332) `D3DXPLANE::operator != ( CONST D3DXPLANE& p ) const`
- [L1355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1355) `D3DXCOLOR::D3DXCOLOR( CONST FLOAT* pf )`
- [L1369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1369) `D3DXCOLOR::D3DXCOLOR( CONST D3DXFLOAT16* pf )`
- [L1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1412) `D3DXCOLOR::operator FLOAT * ()`
