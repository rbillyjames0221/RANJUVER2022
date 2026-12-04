# RanSource/Tik/DXInclude/d3dx9math.inl — part 2

[Back to file index](d3dx9math.inl.md)

- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L707) **assignment_expression** `w = fw`


### D3DXVECTOR4_16F::operator D3DXFLOAT16* — [L712–716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L712-L716)

`D3DXINLINE D3DXVECTOR4_16F::operator D3DXFLOAT16* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L715) **cast_expression** `(D3DXFLOAT16*) &x`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L715) **return_statement** `return (D3DXFLOAT16*) &x;`


### D3DXVECTOR4_16F::operator CONST D3DXFLOAT16 — [L718–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L718-L722)

`D3DXINLINE D3DXVECTOR4_16F::operator CONST D3DXFLOAT16* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L721) **cast_expression** `(CONST D3DXFLOAT16*) &x`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L721) **return_statement** `return (CONST D3DXFLOAT16*) &x;`


### D3DXVECTOR4_16F::operator == — [L726–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L726-L731)

`D3DXINLINE BOOL D3DXVECTOR4_16F::operator == ( CONST D3DXVECTOR4_16F &v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L729) **binary_expression** `*((DWORD *) &x) == *((DWORD *) &v.x)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L729) **cast_expression** `(DWORD *) &v.x`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L729) **cast_expression** `(DWORD *) &x`
- [L729–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L729-L730) **binary_expression** `*((DWORD *) &x) == *((DWORD *) &v.x) && *((DWORD *) &z) == *((DWORD *) &v.z)`
- [L729–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L729-L730) **return_statement** `return *((DWORD *) &x) == *((DWORD *) &v.x) && *((DWORD *) &z) == *((DWORD *) &v.z);`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L730) **binary_expression** `*((DWORD *) &z) == *((DWORD *) &v.z)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L730) **cast_expression** `(DWORD *) &v.z`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L730) **cast_expression** `(DWORD *) &z`


### D3DXVECTOR4_16F::operator != — [L733–738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L733-L738)

`D3DXINLINE BOOL D3DXVECTOR4_16F::operator != ( CONST D3DXVECTOR4_16F &v ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L736) **binary_expression** `*((DWORD *) &x) != *((DWORD *) &v.x)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L736) **cast_expression** `(DWORD *) &v.x`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L736) **cast_expression** `(DWORD *) &x`
- [L736–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L736-L737) **binary_expression** `*((DWORD *) &x) != *((DWORD *) &v.x) \|\| *((DWORD *) &z) != *((DWORD *) &v.z)`
- [L736–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L736-L737) **return_statement** `return *((DWORD *) &x) != *((DWORD *) &v.x) \|\| *((DWORD *) &z) != *((DWORD *) &v.z);`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L737) **binary_expression** `*((DWORD *) &z) != *((DWORD *) &v.z)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L737) **cast_expression** `(DWORD *) &v.z`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L737) **cast_expression** `(DWORD *) &z`


### D3DXMATRIX::D3DXMATRIX — [L744–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L744-L753)

`D3DXINLINE D3DXMATRIX::D3DXMATRIX( CONST FLOAT* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L748) **if_statement** `if(!pf)`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L748) **unary_expression** `!pf`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L749) **return_statement** `return;`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L752) **call_expression** `memcpy(&_11, pf, sizeof(D3DXMATRIX))`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L752) **sizeof_expression** `sizeof(D3DXMATRIX)`


### D3DXMATRIX::D3DXMATRIX — [L755–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L755-L759)

`D3DXINLINE D3DXMATRIX::D3DXMATRIX( CONST D3DMATRIX& mat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L758) **call_expression** `memcpy(&_11, &mat, sizeof(D3DXMATRIX))`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L758) **sizeof_expression** `sizeof(D3DXMATRIX)`


### D3DXMATRIX::D3DXMATRIX — [L761–770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L761-L770)

`D3DXINLINE D3DXMATRIX::D3DXMATRIX( CONST D3DXFLOAT16* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L765) **if_statement** `if(!pf)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L765) **unary_expression** `!pf`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L766) **return_statement** `return;`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L769) **call_expression** `D3DXFloat16To32Array(&_11, pf, 16)`


### D3DXMATRIX::D3DXMATRIX — [L772–782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L772-L782)

`D3DXINLINE D3DXMATRIX::D3DXMATRIX( FLOAT f11, FLOAT f12, FLOAT f13, FLOAT f14, FLOAT f21, FLOAT f22, FLOAT f23, FLOAT f24, FLOAT f31, FLOAT f32, FLOAT f33, FLOAT f34, FLOAT f41, FLOAT f42, FLOAT f43, FLOAT f44 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L778) **assignment_expression** `_11 = f11`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L778) **assignment_expression** `_12 = f12`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L778) **assignment_expression** `_13 = f13`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L778) **assignment_expression** `_14 = f14`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L779) **assignment_expression** `_21 = f21`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L779) **assignment_expression** `_22 = f22`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L779) **assignment_expression** `_23 = f23`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L779) **assignment_expression** `_24 = f24`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L780) **assignment_expression** `_31 = f31`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L780) **assignment_expression** `_32 = f32`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L780) **assignment_expression** `_33 = f33`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L780) **assignment_expression** `_34 = f34`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L781) **assignment_expression** `_41 = f41`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L781) **assignment_expression** `_42 = f42`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L781) **assignment_expression** `_43 = f43`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L781) **assignment_expression** `_44 = f44`


### D3DXMATRIX::operator () — [L787–791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L787-L791)

`D3DXINLINE FLOAT& D3DXMATRIX::operator () ( UINT iRow, UINT iCol )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L790) **return_statement** `return m[iRow][iCol];`


### D3DXMATRIX::operator () — [L793–797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L793-L797)

`D3DXINLINE FLOAT D3DXMATRIX::operator () ( UINT iRow, UINT iCol ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L796) **return_statement** `return m[iRow][iCol];`


### D3DXMATRIX::operator FLOAT* — [L801–805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L801-L805)

`D3DXINLINE D3DXMATRIX::operator FLOAT* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L804) **cast_expression** `(FLOAT *) &_11`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L804) **return_statement** `return (FLOAT *) &_11;`


### D3DXMATRIX::operator CONST FLOAT* — [L807–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L807-L811)

`D3DXINLINE D3DXMATRIX::operator CONST FLOAT* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L810) **cast_expression** `(CONST FLOAT *) &_11`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L810) **return_statement** `return (CONST FLOAT *) &_11;`


### D3DXMATRIX::operator *= — [L815–820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L815-L820)

`D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator *= ( CONST D3DXMATRIX& mat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L818) **call_expression** `D3DXMatrixMultiply(this, this, &mat)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L819) **return_statement** `return *this;`


### D3DXMATRIX::operator += — [L822–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L822-L830)

`D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator += ( CONST D3DXMATRIX& mat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L825) **assignment_expression** `_11 += mat._11`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L825) **assignment_expression** `_12 += mat._12`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L825) **assignment_expression** `_13 += mat._13`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L825) **assignment_expression** `_14 += mat._14`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L826) **assignment_expression** `_21 += mat._21`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L826) **assignment_expression** `_22 += mat._22`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L826) **assignment_expression** `_23 += mat._23`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L826) **assignment_expression** `_24 += mat._24`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L827) **assignment_expression** `_31 += mat._31`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L827) **assignment_expression** `_32 += mat._32`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L827) **assignment_expression** `_33 += mat._33`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L827) **assignment_expression** `_34 += mat._34`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L828) **assignment_expression** `_41 += mat._41`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L828) **assignment_expression** `_42 += mat._42`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L828) **assignment_expression** `_43 += mat._43`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L828) **assignment_expression** `_44 += mat._44`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L829) **return_statement** `return *this;`


### D3DXMATRIX::operator -= — [L832–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L832-L840)

`D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator -= ( CONST D3DXMATRIX& mat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L835) **assignment_expression** `_11 -= mat._11`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L835) **assignment_expression** `_12 -= mat._12`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L835) **assignment_expression** `_13 -= mat._13`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L835) **assignment_expression** `_14 -= mat._14`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L836) **assignment_expression** `_21 -= mat._21`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L836) **assignment_expression** `_22 -= mat._22`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L836) **assignment_expression** `_23 -= mat._23`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L836) **assignment_expression** `_24 -= mat._24`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L837) **assignment_expression** `_31 -= mat._31`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L837) **assignment_expression** `_32 -= mat._32`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L837) **assignment_expression** `_33 -= mat._33`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L837) **assignment_expression** `_34 -= mat._34`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L838) **assignment_expression** `_41 -= mat._41`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L838) **assignment_expression** `_42 -= mat._42`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L838) **assignment_expression** `_43 -= mat._43`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L838) **assignment_expression** `_44 -= mat._44`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L839) **return_statement** `return *this;`


### D3DXMATRIX::operator *= — [L842–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L842-L850)

`D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L845) **assignment_expression** `_11 *= f`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L845) **assignment_expression** `_12 *= f`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L845) **assignment_expression** `_13 *= f`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L845) **assignment_expression** `_14 *= f`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L846) **assignment_expression** `_21 *= f`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L846) **assignment_expression** `_22 *= f`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L846) **assignment_expression** `_23 *= f`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L846) **assignment_expression** `_24 *= f`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L847) **assignment_expression** `_31 *= f`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L847) **assignment_expression** `_32 *= f`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L847) **assignment_expression** `_33 *= f`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L847) **assignment_expression** `_34 *= f`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L848) **assignment_expression** `_41 *= f`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L848) **assignment_expression** `_42 *= f`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L848) **assignment_expression** `_43 *= f`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L848) **assignment_expression** `_44 *= f`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L849) **return_statement** `return *this;`


### D3DXMATRIX::operator /= — [L852–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L852-L861)

`D3DXINLINE D3DXMATRIX& D3DXMATRIX::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L855) **binary_expression** `1.0f / f`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L855) **init_declarator** `fInv = 1.0f / f`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L856) **assignment_expression** `_11 *= fInv`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L856) **assignment_expression** `_12 *= fInv`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L856) **assignment_expression** `_13 *= fInv`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L856) **assignment_expression** `_14 *= fInv`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L857) **assignment_expression** `_21 *= fInv`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L857) **assignment_expression** `_22 *= fInv`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L857) **assignment_expression** `_23 *= fInv`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L857) **assignment_expression** `_24 *= fInv`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L858) **assignment_expression** `_31 *= fInv`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L858) **assignment_expression** `_32 *= fInv`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L858) **assignment_expression** `_33 *= fInv`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L858) **assignment_expression** `_34 *= fInv`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L859) **assignment_expression** `_41 *= fInv`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L859) **assignment_expression** `_42 *= fInv`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L859) **assignment_expression** `_43 *= fInv`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L859) **assignment_expression** `_44 *= fInv`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L860) **return_statement** `return *this;`


### D3DXMATRIX::operator + — [L865–869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L865-L869)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L868) **return_statement** `return *this;`


### D3DXMATRIX::operator - — [L871–878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L871-L878)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874) **unary_expression** `-_11`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874) **unary_expression** `-_12`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874) **unary_expression** `-_13`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874) **unary_expression** `-_14`
- [L874–877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874-L877) **call_expression** `D3DXMATRIX(-_11, -_12, -_13, -_14, -_21, -_22, -_23, -_24, -_31, -_32, -_33, -_34, -_41, -_42, -_43, -_44)`
- [L874–877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L874-L877) **return_statement** `return D3DXMATRIX(-_11, -_12, -_13, -_14, -_21, -_22, -_23, -_24, -_31, -_32, -_33, -_34, -_41, -_42, -_43, -_44);`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L875) **unary_expression** `-_21`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L875) **unary_expression** `-_22`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L875) **unary_expression** `-_23`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L875) **unary_expression** `-_24`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L876) **unary_expression** `-_31`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L876) **unary_expression** `-_32`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L876) **unary_expression** `-_33`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L876) **unary_expression** `-_34`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L877) **unary_expression** `-_41`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L877) **unary_expression** `-_42`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L877) **unary_expression** `-_43`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L877) **unary_expression** `-_44`


### D3DXMATRIX::operator * — [L882–888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L882-L888)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator * ( CONST D3DXMATRIX& mat ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L886) **call_expression** `D3DXMatrixMultiply(&matT, this, &mat)`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L887) **return_statement** `return matT;`


### D3DXMATRIX::operator + — [L890–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L890-L897)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator + ( CONST D3DXMATRIX& mat ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893) **binary_expression** `_11 + mat._11`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893) **binary_expression** `_12 + mat._12`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893) **binary_expression** `_13 + mat._13`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893) **binary_expression** `_14 + mat._14`
- [L893–896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893-L896) **call_expression** `D3DXMATRIX(_11 + mat._11, _12 + mat._12, _13 + mat._13, _14 + mat._14, _21 + mat._21, _22 + mat._22, _23 + mat._23, _24 + mat._24, _31 + mat._31, _32 + mat._32, _33 + mat._33, _34 + mat._34, _41 + mat._41, _42 + mat._42, _43 + mat._43, _44 + mat._44)`
- [L893–896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L893-L896) **return_statement** `return D3DXMATRIX(_11 + mat._11, _12 + mat._12, _13 + mat._13, _14 + mat._14, _21 + mat._21, _22 + mat._22, _23 + mat._23, _24 + mat._24, _31 + mat._31, _32 + mat._32, _33 + mat._33, _34 + mat._34, _41 + mat._41, _42 + mat._42, _43 + mat._43, _44 + mat._44);`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L894) **binary_expression** `_21 + mat._21`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L894) **binary_expression** `_22 + mat._22`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L894) **binary_expression** `_23 + mat._23`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L894) **binary_expression** `_24 + mat._24`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L895) **binary_expression** `_31 + mat._31`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L895) **binary_expression** `_32 + mat._32`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L895) **binary_expression** `_33 + mat._33`
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L895) **binary_expression** `_34 + mat._34`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L896) **binary_expression** `_41 + mat._41`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L896) **binary_expression** `_42 + mat._42`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L896) **binary_expression** `_43 + mat._43`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L896) **binary_expression** `_44 + mat._44`


### D3DXMATRIX::operator - — [L899–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L899-L906)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator - ( CONST D3DXMATRIX& mat ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902) **binary_expression** `_11 - mat._11`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902) **binary_expression** `_12 - mat._12`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902) **binary_expression** `_13 - mat._13`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902) **binary_expression** `_14 - mat._14`
- [L902–905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902-L905) **call_expression** `D3DXMATRIX(_11 - mat._11, _12 - mat._12, _13 - mat._13, _14 - mat._14, _21 - mat._21, _22 - mat._22, _23 - mat._23, _24 - mat._24, _31 - mat._31, _32 - mat._32, _33 - mat._33, _34 - mat._34, _41 - mat._41, _42 - mat._42, _43 - mat._43, _44 - mat._44)`
- [L902–905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L902-L905) **return_statement** `return D3DXMATRIX(_11 - mat._11, _12 - mat._12, _13 - mat._13, _14 - mat._14, _21 - mat._21, _22 - mat._22, _23 - mat._23, _24 - mat._24, _31 - mat._31, _32 - mat._32, _33 - mat._33, _34 - mat._34, _41 - mat._41, _42 - mat._42, _43 - mat._43, _44 - mat._44);`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L903) **binary_expression** `_21 - mat._21`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L903) **binary_expression** `_22 - mat._22`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L903) **binary_expression** `_23 - mat._23`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L903) **binary_expression** `_24 - mat._24`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L904) **binary_expression** `_31 - mat._31`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L904) **binary_expression** `_32 - mat._32`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L904) **binary_expression** `_33 - mat._33`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L904) **binary_expression** `_34 - mat._34`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L905) **binary_expression** `_41 - mat._41`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L905) **binary_expression** `_42 - mat._42`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L905) **binary_expression** `_43 - mat._43`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L905) **binary_expression** `_44 - mat._44`


### D3DXMATRIX::operator * — [L908–915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L908-L915)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911) **binary_expression** `_11 * f`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911) **binary_expression** `_12 * f`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911) **binary_expression** `_13 * f`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911) **binary_expression** `_14 * f`
- [L911–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911-L914) **call_expression** `D3DXMATRIX(_11 * f, _12 * f, _13 * f, _14 * f, _21 * f, _22 * f, _23 * f, _24 * f, _31 * f, _32 * f, _33 * f, _34 * f, _41 * f, _42 * f, _43 * f, _44 * f)`
- [L911–914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L911-L914) **return_statement** `return D3DXMATRIX(_11 * f, _12 * f, _13 * f, _14 * f, _21 * f, _22 * f, _23 * f, _24 * f, _31 * f, _32 * f, _33 * f, _34 * f, _41 * f, _42 * f, _43 * f, _44 * f);`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L912) **binary_expression** `_21 * f`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L912) **binary_expression** `_22 * f`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L912) **binary_expression** `_23 * f`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L912) **binary_expression** `_24 * f`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L913) **binary_expression** `_31 * f`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L913) **binary_expression** `_32 * f`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L913) **binary_expression** `_33 * f`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L913) **binary_expression** `_34 * f`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L914) **binary_expression** `_41 * f`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L914) **binary_expression** `_42 * f`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L914) **binary_expression** `_43 * f`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L914) **binary_expression** `_44 * f`


### D3DXMATRIX::operator / — [L917–925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L917-L925)

`D3DXINLINE D3DXMATRIX D3DXMATRIX::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L920) **binary_expression** `1.0f / f`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L920) **init_declarator** `fInv = 1.0f / f`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921) **binary_expression** `_11 * fInv`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921) **binary_expression** `_12 * fInv`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921) **binary_expression** `_13 * fInv`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921) **binary_expression** `_14 * fInv`
- [L921–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921-L924) **call_expression** `D3DXMATRIX(_11 * fInv, _12 * fInv, _13 * fInv, _14 * fInv, _21 * fInv, _22 * fInv, _23 * fInv, _24 * fInv, _31 * fInv, _32 * fInv, _33 * fInv, _34 * fInv, _41 * fInv, _42 * fInv, _43 * fInv, _44 * fInv)`
- [L921–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L921-L924) **return_statement** `return D3DXMATRIX(_11 * fInv, _12 * fInv, _13 * fInv, _14 * fInv, _21 * fInv, _22 * fInv, _23 * fInv, _24 * fInv, _31 * fInv, _32 * fInv, _33 * fInv, _34 * fInv, _41 * fInv, _42 * fInv, _43 * fInv, _44 * fInv);`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L922) **binary_expression** `_21 * fInv`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L922) **binary_expression** `_22 * fInv`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L922) **binary_expression** `_23 * fInv`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L922) **binary_expression** `_24 * fInv`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L923) **binary_expression** `_31 * fInv`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L923) **binary_expression** `_32 * fInv`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L923) **binary_expression** `_33 * fInv`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L923) **binary_expression** `_34 * fInv`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L924) **binary_expression** `_41 * fInv`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L924) **binary_expression** `_42 * fInv`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L924) **binary_expression** `_43 * fInv`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L924) **binary_expression** `_44 * fInv`


### operator * — [L928–935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L928-L935)

`D3DXINLINE D3DXMATRIX operator * ( FLOAT f, CONST D3DXMATRIX& mat )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931) **binary_expression** `f * mat._11`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931) **binary_expression** `f * mat._12`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931) **binary_expression** `f * mat._13`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931) **binary_expression** `f * mat._14`
- [L931–934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931-L934) **call_expression** `D3DXMATRIX(f * mat._11, f * mat._12, f * mat._13, f * mat._14, f * mat._21, f * mat._22, f * mat._23, f * mat._24, f * mat._31, f * mat._32, f * mat._33, f * mat._34, f * mat._41, f * mat._42, f * mat._43, f * mat._44)`
- [L931–934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L931-L934) **return_statement** `return D3DXMATRIX(f * mat._11, f * mat._12, f * mat._13, f * mat._14, f * mat._21, f * mat._22, f * mat._23, f * mat._24, f * mat._31, f * mat._32, f * mat._33, f * mat._34, f * mat._41, f * mat._42, f * mat._43, f * mat._44);`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L932) **binary_expression** `f * mat._21`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L932) **binary_expression** `f * mat._22`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L932) **binary_expression** `f * mat._23`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L932) **binary_expression** `f * mat._24`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L933) **binary_expression** `f * mat._31`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L933) **binary_expression** `f * mat._32`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L933) **binary_expression** `f * mat._33`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L933) **binary_expression** `f * mat._34`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L934) **binary_expression** `f * mat._41`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L934) **binary_expression** `f * mat._42`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L934) **binary_expression** `f * mat._43`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L934) **binary_expression** `f * mat._44`


### D3DXMATRIX::operator == — [L938–942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L938-L942)

`D3DXINLINE BOOL D3DXMATRIX::operator == ( CONST D3DXMATRIX& mat ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L941) **binary_expression** `0 == memcmp(this, &mat, sizeof(D3DXMATRIX))`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L941) **call_expression** `memcmp(this, &mat, sizeof(D3DXMATRIX))`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L941) **return_statement** `return 0 == memcmp(this, &mat, sizeof(D3DXMATRIX));`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L941) **sizeof_expression** `sizeof(D3DXMATRIX)`


### D3DXMATRIX::operator != — [L944–948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L944-L948)

`D3DXINLINE BOOL D3DXMATRIX::operator != ( CONST D3DXMATRIX& mat ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L947) **binary_expression** `0 != memcmp(this, &mat, sizeof(D3DXMATRIX))`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L947) **call_expression** `memcmp(this, &mat, sizeof(D3DXMATRIX))`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L947) **return_statement** `return 0 != memcmp(this, &mat, sizeof(D3DXMATRIX));`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L947) **sizeof_expression** `sizeof(D3DXMATRIX)`


### D3DXMATRIX — [L956–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L956-L960)

`D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( CONST FLOAT* f ) : D3DXMATRIX( f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### D3DXMATRIX — [L962–966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L962-L966)

`D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( CONST D3DMATRIX& m ) : D3DXMATRIX( m )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### D3DXMATRIX — [L968–972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L968-L972)

`D3DXINLINE _D3DXMATRIXA16::_D3DXMATRIXA16( CONST D3DXFLOAT16* f ) : D3DXMATRIX( f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### _D3DXMATRIXA16::operator new — [L986–997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L986-L997)

`D3DXINLINE void* _D3DXMATRIXA16::operator new( size_t s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L989) **binary_expression** `s + 16`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L989) **init_declarator** `p = ::new BYTE[s + 16]`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L989) **new_expression** `::new BYTE[s + 16]`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L990) **if_statement** `if (p)`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L992) **binary_expression** `(UINT_PTR)p & 15`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L992) **binary_expression** `16 - ((UINT_PTR)p & 15)`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L992) **call_expression** `(BYTE)(16 - ((UINT_PTR)p & 15))`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L992) **cast_expression** `(UINT_PTR)p`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L992) **init_declarator** `offset = (BYTE)(16 - ((UINT_PTR)p & 15))`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L993) **assignment_expression** `p += offset`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L994) **assignment_expression** `p[-1] = offset`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L996) **return_statement** `return p;`


### _D3DXMATRIXA16::operator new[] — [L999–1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L999-L1010)

`D3DXINLINE void* _D3DXMATRIXA16::operator new[]( size_t s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1002) **binary_expression** `s + 16`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1002) **init_declarator** `p = ::new BYTE[s + 16]`
- [L1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1002) **new_expression** `::new BYTE[s + 16]`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1003) **if_statement** `if (p)`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1005) **binary_expression** `(UINT_PTR)p & 15`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1005) **binary_expression** `16 - ((UINT_PTR)p & 15)`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1005) **call_expression** `(BYTE)(16 - ((UINT_PTR)p & 15))`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1005) **cast_expression** `(UINT_PTR)p`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1005) **init_declarator** `offset = (BYTE)(16 - ((UINT_PTR)p & 15))`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1006) **assignment_expression** `p += offset`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1007) **assignment_expression** `p[-1] = offset`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1009) **return_statement** `return p;`


### _D3DXMATRIXA16::operator delete — [L1012–1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1012-L1021)

`D3DXINLINE void _D3DXMATRIXA16::operator delete(void* p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1015) **if_statement** `if(p)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1017) **call_expression** `static_cast<BYTE*>(p)`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1017) **init_declarator** `* pb = static_cast<BYTE*>(p)`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1018) **assignment_expression** `pb -= pb[-1]`
- [L1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1019) **delete_expression** `::delete [] pb`


### _D3DXMATRIXA16::operator delete[] — [L1023–1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1023-L1032)

`D3DXINLINE void _D3DXMATRIXA16::operator delete[](void* p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1026) **if_statement** `if(p)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1028) **call_expression** `static_cast<BYTE*>(p)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1028) **init_declarator** `* pb = static_cast<BYTE*>(p)`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1029) **assignment_expression** `pb -= pb[-1]`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1030) **delete_expression** `::delete [] pb`


### D3DXQUATERNION::D3DXQUATERNION — [L1046–1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1046-L1058)

`D3DXINLINE D3DXQUATERNION::D3DXQUATERNION( CONST FLOAT* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1050) **if_statement** `if(!pf)`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1050) **unary_expression** `!pf`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1051) **return_statement** `return;`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1054) **assignment_expression** `x = pf[0]`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1055) **assignment_expression** `y = pf[1]`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1056) **assignment_expression** `z = pf[2]`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1057) **assignment_expression** `w = pf[3]`


### D3DXQUATERNION::D3DXQUATERNION — [L1060–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1060-L1069)

`D3DXINLINE D3DXQUATERNION::D3DXQUATERNION( CONST D3DXFLOAT16* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1064) **if_statement** `if(!pf)`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1064) **unary_expression** `!pf`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1065) **return_statement** `return;`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1068) **call_expression** `D3DXFloat16To32Array(&x, pf, 4)`


### D3DXQUATERNION::D3DXQUATERNION — [L1071–1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1071-L1078)

`D3DXINLINE D3DXQUATERNION::D3DXQUATERNION( FLOAT fx, FLOAT fy, FLOAT fz, FLOAT fw )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1074) **assignment_expression** `x = fx`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1075) **assignment_expression** `y = fy`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1076) **assignment_expression** `z = fz`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1077) **assignment_expression** `w = fw`


### D3DXQUATERNION::operator FLOAT* — [L1082–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1082-L1086)

`D3DXINLINE D3DXQUATERNION::operator FLOAT* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1085) **cast_expression** `(FLOAT *) &x`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1085) **return_statement** `return (FLOAT *) &x;`


### D3DXQUATERNION::operator CONST FLOAT* — [L1088–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1088-L1092)

`D3DXINLINE D3DXQUATERNION::operator CONST FLOAT* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1091) **cast_expression** `(CONST FLOAT *) &x`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1091) **return_statement** `return (CONST FLOAT *) &x;`


### D3DXQUATERNION::operator *= — [L1123–1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1123-L1131)

`D3DXINLINE D3DXQUATERNION& D3DXQUATERNION::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1126) **assignment_expression** `x *= f`
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1127) **assignment_expression** `y *= f`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1128) **assignment_expression** `z *= f`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1129) **assignment_expression** `w *= f`
- [L1130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1130) **return_statement** `return *this;`


### D3DXQUATERNION::operator /= — [L1133–1142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1133-L1142)

`D3DXINLINE D3DXQUATERNION& D3DXQUATERNION::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1136) **binary_expression** `1.0f / f`
- [L1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1136) **init_declarator** `fInv = 1.0f / f`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1137) **assignment_expression** `x *= fInv`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1138) **assignment_expression** `y *= fInv`
- [L1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1139) **assignment_expression** `z *= fInv`
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1140) **assignment_expression** `w *= fInv`
- [L1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1141) **return_statement** `return *this;`


### D3DXQUATERNION D3DXQUATERNION::operator + — [L1146–1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1146-L1150)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1149) **return_statement** `return *this;`


### D3DXQUATERNION D3DXQUATERNION::operator - — [L1152–1156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1152-L1156)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155) **call_expression** `D3DXQUATERNION(-x, -y, -z, -w)`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155) **return_statement** `return D3DXQUATERNION(-x, -y, -z, -w);`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155) **unary_expression** `-w`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155) **unary_expression** `-x`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155) **unary_expression** `-y`
- [L1155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1155) **unary_expression** `-z`


### D3DXQUATERNION D3DXQUATERNION::operator + — [L1160–1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1160-L1164)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator + ( CONST D3DXQUATERNION& q ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163) **binary_expression** `w + q.w`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163) **binary_expression** `x + q.x`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163) **binary_expression** `y + q.y`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163) **binary_expression** `z + q.z`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163) **call_expression** `D3DXQUATERNION(x + q.x, y + q.y, z + q.z, w + q.w)`
- [L1163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1163) **return_statement** `return D3DXQUATERNION(x + q.x, y + q.y, z + q.z, w + q.w);`


### D3DXQUATERNION D3DXQUATERNION::operator - — [L1166–1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1166-L1170)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator - ( CONST D3DXQUATERNION& q ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169) **binary_expression** `w - q.w`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169) **binary_expression** `x - q.x`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169) **binary_expression** `y - q.y`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169) **binary_expression** `z - q.z`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169) **call_expression** `D3DXQUATERNION(x - q.x, y - q.y, z - q.z, w - q.w)`
- [L1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1169) **return_statement** `return D3DXQUATERNION(x - q.x, y - q.y, z - q.z, w - q.w);`


### D3DXQUATERNION D3DXQUATERNION::operator * — [L1172–1178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1172-L1178)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator * ( CONST D3DXQUATERNION& q ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1176) **call_expression** `D3DXQuaternionMultiply(&qT, this, &q)`
- [L1177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1177) **return_statement** `return qT;`


### D3DXQUATERNION D3DXQUATERNION::operator * — [L1180–1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1180-L1184)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183) **binary_expression** `w * f`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183) **binary_expression** `x * f`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183) **binary_expression** `y * f`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183) **binary_expression** `z * f`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183) **call_expression** `D3DXQUATERNION(x * f, y * f, z * f, w * f)`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1183) **return_statement** `return D3DXQUATERNION(x * f, y * f, z * f, w * f);`


### D3DXQUATERNION D3DXQUATERNION::operator / — [L1186–1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1186-L1191)

`D3DXINLINE D3DXQUATERNION D3DXQUATERNION::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1189) **binary_expression** `1.0f / f`
- [L1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1189) **init_declarator** `fInv = 1.0f / f`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190) **binary_expression** `w * fInv`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190) **binary_expression** `x * fInv`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190) **binary_expression** `y * fInv`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190) **binary_expression** `z * fInv`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190) **call_expression** `D3DXQUATERNION(x * fInv, y * fInv, z * fInv, w * fInv)`
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1190) **return_statement** `return D3DXQUATERNION(x * fInv, y * fInv, z * fInv, w * fInv);`


### D3DXQUATERNION operator * — [L1194–1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1194-L1198)

`D3DXINLINE D3DXQUATERNION operator * (FLOAT f, CONST D3DXQUATERNION& q )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197) **binary_expression** `f * q.w`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197) **binary_expression** `f * q.x`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197) **binary_expression** `f * q.y`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197) **binary_expression** `f * q.z`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197) **call_expression** `D3DXQUATERNION(f * q.x, f * q.y, f * q.z, f * q.w)`
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1197) **return_statement** `return D3DXQUATERNION(f * q.x, f * q.y, f * q.z, f * q.w);`


### D3DXQUATERNION::operator == — [L1201–1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1201-L1205)

`D3DXINLINE BOOL D3DXQUATERNION::operator == ( CONST D3DXQUATERNION& q ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `w == q.w`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `x == q.x`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `x == q.x && y == q.y`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `x == q.x && y == q.y && z == q.z`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `x == q.x && y == q.y && z == q.z && w == q.w`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `y == q.y`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **binary_expression** `z == q.z`
- [L1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1204) **return_statement** `return x == q.x && y == q.y && z == q.z && w == q.w;`


### D3DXQUATERNION::operator != — [L1207–1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1207-L1211)

`D3DXINLINE BOOL D3DXQUATERNION::operator != ( CONST D3DXQUATERNION& q ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `w != q.w`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `x != q.x`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `x != q.x \|\| y != q.y`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `x != q.x \|\| y != q.y \|\| z != q.z`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `x != q.x \|\| y != q.y \|\| z != q.z \|\| w != q.w`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `y != q.y`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **binary_expression** `z != q.z`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1210) **return_statement** `return x != q.x \|\| y != q.y \|\| z != q.z \|\| w != q.w;`


### D3DXPLANE::D3DXPLANE — [L1219–1231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1219-L1231)

`D3DXINLINE D3DXPLANE::D3DXPLANE( CONST FLOAT* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1223) **if_statement** `if(!pf)`
- [L1223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1223) **unary_expression** `!pf`
- [L1224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1224) **return_statement** `return;`
- [L1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1227) **assignment_expression** `a = pf[0]`
- [L1228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1228) **assignment_expression** `b = pf[1]`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1229) **assignment_expression** `c = pf[2]`
- [L1230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1230) **assignment_expression** `d = pf[3]`


### D3DXPLANE::D3DXPLANE — [L1233–1242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1233-L1242)

`D3DXINLINE D3DXPLANE::D3DXPLANE( CONST D3DXFLOAT16* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1237) **if_statement** `if(!pf)`
- [L1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1237) **unary_expression** `!pf`
- [L1238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1238) **return_statement** `return;`
- [L1241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1241) **call_expression** `D3DXFloat16To32Array(&a, pf, 4)`


### D3DXPLANE::D3DXPLANE — [L1244–1251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1244-L1251)

`D3DXINLINE D3DXPLANE::D3DXPLANE( FLOAT fa, FLOAT fb, FLOAT fc, FLOAT fd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1247) **assignment_expression** `a = fa`
- [L1248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1248) **assignment_expression** `b = fb`
- [L1249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1249) **assignment_expression** `c = fc`
- [L1250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1250) **assignment_expression** `d = fd`


### D3DXPLANE::operator FLOAT* — [L1255–1259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1255-L1259)

`D3DXINLINE D3DXPLANE::operator FLOAT* ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1258) **cast_expression** `(FLOAT *) &a`
- [L1258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1258) **return_statement** `return (FLOAT *) &a;`


### D3DXPLANE::operator CONST FLOAT* — [L1261–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1261-L1265)

`D3DXINLINE D3DXPLANE::operator CONST FLOAT* () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1264) **cast_expression** `(CONST FLOAT *) &a`
- [L1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1264) **return_statement** `return (CONST FLOAT *) &a;`


### D3DXPLANE::operator *= — [L1269–1277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1269-L1277)

`D3DXINLINE D3DXPLANE& D3DXPLANE::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1272) **assignment_expression** `a *= f`
- [L1273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1273) **assignment_expression** `b *= f`
- [L1274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1274) **assignment_expression** `c *= f`
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1275) **assignment_expression** `d *= f`
- [L1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1276) **return_statement** `return *this;`


### D3DXPLANE::operator /= — [L1279–1288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1279-L1288)

`D3DXINLINE D3DXPLANE& D3DXPLANE::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1282) **binary_expression** `1.0f / f`
- [L1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1282) **init_declarator** `fInv = 1.0f / f`
- [L1283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1283) **assignment_expression** `a *= fInv`
- [L1284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1284) **assignment_expression** `b *= fInv`
- [L1285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1285) **assignment_expression** `c *= fInv`
- [L1286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1286) **assignment_expression** `d *= fInv`
- [L1287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1287) **return_statement** `return *this;`


### D3DXPLANE::operator + — [L1292–1296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1292-L1296)

`D3DXINLINE D3DXPLANE D3DXPLANE::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1295) **return_statement** `return *this;`


### D3DXPLANE::operator - — [L1298–1302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1298-L1302)

`D3DXINLINE D3DXPLANE D3DXPLANE::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301) **call_expression** `D3DXPLANE(-a, -b, -c, -d)`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301) **return_statement** `return D3DXPLANE(-a, -b, -c, -d);`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301) **unary_expression** `-a`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301) **unary_expression** `-b`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301) **unary_expression** `-c`
- [L1301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1301) **unary_expression** `-d`


### D3DXPLANE::operator * — [L1306–1310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1306-L1310)

`D3DXINLINE D3DXPLANE D3DXPLANE::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309) **binary_expression** `a * f`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309) **binary_expression** `b * f`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309) **binary_expression** `c * f`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309) **binary_expression** `d * f`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309) **call_expression** `D3DXPLANE(a * f, b * f, c * f, d * f)`
- [L1309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1309) **return_statement** `return D3DXPLANE(a * f, b * f, c * f, d * f);`


### D3DXPLANE::operator / — [L1312–1317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1312-L1317)

`D3DXINLINE D3DXPLANE D3DXPLANE::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1315) **binary_expression** `1.0f / f`
- [L1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1315) **init_declarator** `fInv = 1.0f / f`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316) **binary_expression** `a * fInv`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316) **binary_expression** `b * fInv`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316) **binary_expression** `c * fInv`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316) **binary_expression** `d * fInv`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316) **call_expression** `D3DXPLANE(a * fInv, b * fInv, c * fInv, d * fInv)`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1316) **return_statement** `return D3DXPLANE(a * fInv, b * fInv, c * fInv, d * fInv);`


### operator * — [L1319–1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1319-L1323)

`D3DXINLINE D3DXPLANE operator * (FLOAT f, CONST D3DXPLANE& p )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322) **binary_expression** `f * p.a`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322) **binary_expression** `f * p.b`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322) **binary_expression** `f * p.c`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322) **binary_expression** `f * p.d`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322) **call_expression** `D3DXPLANE(f * p.a, f * p.b, f * p.c, f * p.d)`
- [L1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1322) **return_statement** `return D3DXPLANE(f * p.a, f * p.b, f * p.c, f * p.d);`


### D3DXPLANE::operator == — [L1325–1329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1325-L1329)

`D3DXINLINE BOOL D3DXPLANE::operator == ( CONST D3DXPLANE& p ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `a == p.a`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `a == p.a && b == p.b`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `a == p.a && b == p.b && c == p.c`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `a == p.a && b == p.b && c == p.c && d == p.d`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `b == p.b`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `c == p.c`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **binary_expression** `d == p.d`
- [L1328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1328) **return_statement** `return a == p.a && b == p.b && c == p.c && d == p.d;`


### D3DXPLANE::operator != — [L1331–1335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1331-L1335)

`D3DXINLINE BOOL D3DXPLANE::operator != ( CONST D3DXPLANE& p ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `a != p.a`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `a != p.a \|\| b != p.b`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `a != p.a \|\| b != p.b \|\| c != p.c`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `a != p.a \|\| b != p.b \|\| c != p.c \|\| d != p.d`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `b != p.b`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `c != p.c`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **binary_expression** `d != p.d`
- [L1334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1334) **return_statement** `return a != p.a \|\| b != p.b \|\| c != p.c \|\| d != p.d;`


### D3DXCOLOR::D3DXCOLOR — [L1344–1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1344-L1352)

`D3DXINLINE D3DXCOLOR::D3DXCOLOR( DWORD dw )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1347) **binary_expression** `1.0f / 255.0f`
- [L1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1347) **init_declarator** `FLOAT f = 1.0f / 255.0f`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1348) **assignment_expression** `r = f * (FLOAT) (unsigned char) (dw >> 16)`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1348) **binary_expression** `dw >> 16`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1348) **binary_expression** `f * (FLOAT) (unsigned char) (dw >> 16)`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1348) **cast_expression** `(FLOAT) (unsigned char) (dw >> 16)`
- [L1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1348) **cast_expression** `(unsigned char) (dw >> 16)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1349) **assignment_expression** `g = f * (FLOAT) (unsigned char) (dw >> 8)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1349) **binary_expression** `dw >> 8`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1349) **binary_expression** `f * (FLOAT) (unsigned char) (dw >> 8)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1349) **cast_expression** `(FLOAT) (unsigned char) (dw >> 8)`
- [L1349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1349) **cast_expression** `(unsigned char) (dw >> 8)`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1350) **assignment_expression** `b = f * (FLOAT) (unsigned char) (dw >> 0)`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1350) **binary_expression** `dw >> 0`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1350) **binary_expression** `f * (FLOAT) (unsigned char) (dw >> 0)`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1350) **cast_expression** `(FLOAT) (unsigned char) (dw >> 0)`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1350) **cast_expression** `(unsigned char) (dw >> 0)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1351) **assignment_expression** `a = f * (FLOAT) (unsigned char) (dw >> 24)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1351) **binary_expression** `dw >> 24`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1351) **binary_expression** `f * (FLOAT) (unsigned char) (dw >> 24)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1351) **cast_expression** `(FLOAT) (unsigned char) (dw >> 24)`
- [L1351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1351) **cast_expression** `(unsigned char) (dw >> 24)`


### D3DXCOLOR::D3DXCOLOR — [L1354–1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1354-L1366)

`D3DXINLINE D3DXCOLOR::D3DXCOLOR( CONST FLOAT* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1358) **if_statement** `if(!pf)`
- [L1358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1358) **unary_expression** `!pf`
- [L1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1359) **return_statement** `return;`
- [L1362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1362) **assignment_expression** `r = pf[0]`
- [L1363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1363) **assignment_expression** `g = pf[1]`
- [L1364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1364) **assignment_expression** `b = pf[2]`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1365) **assignment_expression** `a = pf[3]`


### D3DXCOLOR::D3DXCOLOR — [L1368–1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1368-L1377)

`D3DXINLINE D3DXCOLOR::D3DXCOLOR( CONST D3DXFLOAT16* pf )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1372) **if_statement** `if(!pf)`
- [L1372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1372) **unary_expression** `!pf`
- [L1373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1373) **return_statement** `return;`
- [L1376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1376) **call_expression** `D3DXFloat16To32Array(&r, pf, 4)`


### D3DXCOLOR::D3DXCOLOR — [L1379–1386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1379-L1386)

`D3DXINLINE D3DXCOLOR::D3DXCOLOR( CONST D3DCOLORVALUE& c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1382) **assignment_expression** `r = c.r`
- [L1383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1383) **assignment_expression** `g = c.g`
- [L1384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1384) **assignment_expression** `b = c.b`
- [L1385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1385) **assignment_expression** `a = c.a`


### D3DXCOLOR::D3DXCOLOR — [L1388–1395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1388-L1395)

`D3DXINLINE D3DXCOLOR::D3DXCOLOR( FLOAT fr, FLOAT fg, FLOAT fb, FLOAT fa )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1391) **assignment_expression** `r = fr`
- [L1392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1392) **assignment_expression** `g = fg`
- [L1393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1393) **assignment_expression** `b = fb`
- [L1394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1394) **assignment_expression** `a = fa`


### D3DXCOLOR::operator DWORD — [L1399–1408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1399-L1408)

`D3DXINLINE D3DXCOLOR::operator DWORD () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **binary_expression** `r * 255.0f`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **binary_expression** `r * 255.0f + 0.5f`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **binary_expression** `r <= 0.0f`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **binary_expression** `r >= 1.0f`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **call_expression** `(DWORD) (r * 255.0f + 0.5f)`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **conditional_expression** `r <= 0.0f ? 0x00 : (DWORD) (r * 255.0f + 0.5f)`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **conditional_expression** `r >= 1.0f ? 0xff : r <= 0.0f ? 0x00 : (DWORD) (r * 255.0f + 0.5f)`
- [L1402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1402) **init_declarator** `dwR = r >= 1.0f ? 0xff : r <= 0.0f ? 0x00 : (DWORD) (r * 255.0f + 0.5f)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **binary_expression** `g * 255.0f`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **binary_expression** `g * 255.0f + 0.5f`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **binary_expression** `g <= 0.0f`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **binary_expression** `g >= 1.0f`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **call_expression** `(DWORD) (g * 255.0f + 0.5f)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **conditional_expression** `g <= 0.0f ? 0x00 : (DWORD) (g * 255.0f + 0.5f)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **conditional_expression** `g >= 1.0f ? 0xff : g <= 0.0f ? 0x00 : (DWORD) (g * 255.0f + 0.5f)`
- [L1403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1403) **init_declarator** `dwG = g >= 1.0f ? 0xff : g <= 0.0f ? 0x00 : (DWORD) (g * 255.0f + 0.5f)`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **binary_expression** `b * 255.0f`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **binary_expression** `b * 255.0f + 0.5f`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **binary_expression** `b <= 0.0f`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **binary_expression** `b >= 1.0f`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **call_expression** `(DWORD) (b * 255.0f + 0.5f)`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **conditional_expression** `b <= 0.0f ? 0x00 : (DWORD) (b * 255.0f + 0.5f)`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **conditional_expression** `b >= 1.0f ? 0xff : b <= 0.0f ? 0x00 : (DWORD) (b * 255.0f + 0.5f)`
- [L1404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1404) **init_declarator** `dwB = b >= 1.0f ? 0xff : b <= 0.0f ? 0x00 : (DWORD) (b * 255.0f + 0.5f)`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **binary_expression** `a * 255.0f`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **binary_expression** `a * 255.0f + 0.5f`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **binary_expression** `a <= 0.0f`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **binary_expression** `a >= 1.0f`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **call_expression** `(DWORD) (a * 255.0f + 0.5f)`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **conditional_expression** `a <= 0.0f ? 0x00 : (DWORD) (a * 255.0f + 0.5f)`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **conditional_expression** `a >= 1.0f ? 0xff : a <= 0.0f ? 0x00 : (DWORD) (a * 255.0f + 0.5f)`
- [L1405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1405) **init_declarator** `dwA = a >= 1.0f ? 0xff : a <= 0.0f ? 0x00 : (DWORD) (a * 255.0f + 0.5f)`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **binary_expression** `(dwA << 24) \| (dwR << 16)`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **binary_expression** `(dwA << 24) \| (dwR << 16) \| (dwG << 8)`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **binary_expression** `(dwA << 24) \| (dwR << 16) \| (dwG << 8) \| dwB`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **binary_expression** `dwA << 24`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **binary_expression** `dwG << 8`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **binary_expression** `dwR << 16`
- [L1407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1407) **return_statement** `return (dwA << 24) \| (dwR << 16) \| (dwG << 8) \| dwB;`


### D3DXCOLOR::operator FLOAT * — [L1411–1415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1411-L1415)

`D3DXINLINE D3DXCOLOR::operator FLOAT * ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1414) **cast_expression** `(FLOAT *) &r`
- [L1414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1414) **return_statement** `return (FLOAT *) &r;`


### D3DXCOLOR::operator CONST FLOAT * — [L1417–1421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1417-L1421)

`D3DXINLINE D3DXCOLOR::operator CONST FLOAT * () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1420) **cast_expression** `(CONST FLOAT *) &r`
- [L1420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1420) **return_statement** `return (CONST FLOAT *) &r;`


### D3DXCOLOR::operator D3DCOLORVALUE * — [L1424–1428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1424-L1428)

`D3DXINLINE D3DXCOLOR::operator D3DCOLORVALUE * ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1427) **cast_expression** `(D3DCOLORVALUE *) &r`
- [L1427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1427) **return_statement** `return (D3DCOLORVALUE *) &r;`


### D3DXCOLOR::operator CONST D3DCOLORVALUE — [L1430–1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1430-L1434)

`D3DXINLINE D3DXCOLOR::operator CONST D3DCOLORVALUE * () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1433) **cast_expression** `(CONST D3DCOLORVALUE *) &r`
- [L1433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1433) **return_statement** `return (CONST D3DCOLORVALUE *) &r;`


### D3DXCOLOR::operator D3DCOLORVALUE& — [L1437–1441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1437-L1441)

`D3DXINLINE D3DXCOLOR::operator D3DCOLORVALUE& ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1440) **cast_expression** `(D3DCOLORVALUE *) &r`
- [L1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1440) **return_statement** `return *((D3DCOLORVALUE *) &r);`


### D3DXCOLOR::operator CONST D3DCOLORVALUE — [L1443–1447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1443-L1447)

`D3DXINLINE D3DXCOLOR::operator CONST D3DCOLORVALUE& () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1446) **cast_expression** `(CONST D3DCOLORVALUE *) &r`
- [L1446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1446) **return_statement** `return *((CONST D3DCOLORVALUE *) &r);`


### D3DXCOLOR::operator += — [L1451–1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1451-L1459)

`D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator += ( CONST D3DXCOLOR& c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1454) **assignment_expression** `r += c.r`
- [L1455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1455) **assignment_expression** `g += c.g`
- [L1456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1456) **assignment_expression** `b += c.b`
- [L1457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1457) **assignment_expression** `a += c.a`
- [L1458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1458) **return_statement** `return *this;`


### D3DXCOLOR::operator -= — [L1461–1469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1461-L1469)

`D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator -= ( CONST D3DXCOLOR& c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1464) **assignment_expression** `r -= c.r`
- [L1465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1465) **assignment_expression** `g -= c.g`
- [L1466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1466) **assignment_expression** `b -= c.b`
- [L1467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1467) **assignment_expression** `a -= c.a`
- [L1468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1468) **return_statement** `return *this;`


### D3DXCOLOR::operator *= — [L1471–1479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1471-L1479)

`D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator *= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1474) **assignment_expression** `r *= f`
- [L1475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1475) **assignment_expression** `g *= f`
- [L1476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1476) **assignment_expression** `b *= f`
- [L1477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1477) **assignment_expression** `a *= f`
- [L1478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1478) **return_statement** `return *this;`


### D3DXCOLOR::operator /= — [L1481–1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1481-L1490)

`D3DXINLINE D3DXCOLOR& D3DXCOLOR::operator /= ( FLOAT f )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1484) **binary_expression** `1.0f / f`
- [L1484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1484) **init_declarator** `fInv = 1.0f / f`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1485) **assignment_expression** `r *= fInv`
- [L1486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1486) **assignment_expression** `g *= fInv`
- [L1487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1487) **assignment_expression** `b *= fInv`
- [L1488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1488) **assignment_expression** `a *= fInv`
- [L1489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1489) **return_statement** `return *this;`


### D3DXCOLOR::operator + — [L1494–1498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1494-L1498)

`D3DXINLINE D3DXCOLOR D3DXCOLOR::operator + () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1497) **return_statement** `return *this;`


### D3DXCOLOR::operator - — [L1500–1504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1500-L1504)

`D3DXINLINE D3DXCOLOR D3DXCOLOR::operator - () const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503) **call_expression** `D3DXCOLOR(-r, -g, -b, -a)`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503) **return_statement** `return D3DXCOLOR(-r, -g, -b, -a);`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503) **unary_expression** `-a`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503) **unary_expression** `-b`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503) **unary_expression** `-g`
- [L1503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1503) **unary_expression** `-r`


### D3DXCOLOR::operator + — [L1508–1512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1508-L1512)

`D3DXINLINE D3DXCOLOR D3DXCOLOR::operator + ( CONST D3DXCOLOR& c ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511) **binary_expression** `a + c.a`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511) **binary_expression** `b + c.b`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511) **binary_expression** `g + c.g`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511) **binary_expression** `r + c.r`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511) **call_expression** `D3DXCOLOR(r + c.r, g + c.g, b + c.b, a + c.a)`
- [L1511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1511) **return_statement** `return D3DXCOLOR(r + c.r, g + c.g, b + c.b, a + c.a);`


### D3DXCOLOR::operator - — [L1514–1518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1514-L1518)

`D3DXINLINE D3DXCOLOR D3DXCOLOR::operator - ( CONST D3DXCOLOR& c ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517) **binary_expression** `a - c.a`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517) **binary_expression** `b - c.b`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517) **binary_expression** `g - c.g`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517) **binary_expression** `r - c.r`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517) **call_expression** `D3DXCOLOR(r - c.r, g - c.g, b - c.b, a - c.a)`
- [L1517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1517) **return_statement** `return D3DXCOLOR(r - c.r, g - c.g, b - c.b, a - c.a);`


### D3DXCOLOR::operator * — [L1520–1524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1520-L1524)

`D3DXINLINE D3DXCOLOR D3DXCOLOR::operator * ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523) **binary_expression** `a * f`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523) **binary_expression** `b * f`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523) **binary_expression** `g * f`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523) **binary_expression** `r * f`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523) **call_expression** `D3DXCOLOR(r * f, g * f, b * f, a * f)`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1523) **return_statement** `return D3DXCOLOR(r * f, g * f, b * f, a * f);`


### D3DXCOLOR::operator / — [L1526–1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1526-L1531)

`D3DXINLINE D3DXCOLOR D3DXCOLOR::operator / ( FLOAT f ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1529) **binary_expression** `1.0f / f`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1529) **init_declarator** `fInv = 1.0f / f`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530) **binary_expression** `a * fInv`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530) **binary_expression** `b * fInv`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530) **binary_expression** `g * fInv`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530) **binary_expression** `r * fInv`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530) **call_expression** `D3DXCOLOR(r * fInv, g * fInv, b * fInv, a * fInv)`
- [L1530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1530) **return_statement** `return D3DXCOLOR(r * fInv, g * fInv, b * fInv, a * fInv);`


### operator * — [L1534–1538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1534-L1538)

`D3DXINLINE D3DXCOLOR operator * (FLOAT f, CONST D3DXCOLOR& c )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537) **binary_expression** `f * c.a`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537) **binary_expression** `f * c.b`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537) **binary_expression** `f * c.g`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537) **binary_expression** `f * c.r`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537) **call_expression** `D3DXCOLOR(f * c.r, f * c.g, f * c.b, f * c.a)`
- [L1537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1537) **return_statement** `return D3DXCOLOR(f * c.r, f * c.g, f * c.b, f * c.a);`


### D3DXCOLOR::operator == — [L1541–1545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1541-L1545)

`D3DXINLINE BOOL D3DXCOLOR::operator == ( CONST D3DXCOLOR& c ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `a == c.a`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `b == c.b`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `g == c.g`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `r == c.r`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `r == c.r && g == c.g`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `r == c.r && g == c.g && b == c.b`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **binary_expression** `r == c.r && g == c.g && b == c.b && a == c.a`
- [L1544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1544) **return_statement** `return r == c.r && g == c.g && b == c.b && a == c.a;`


### D3DXCOLOR::operator != — [L1547–1551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1547-L1551)

`D3DXINLINE BOOL D3DXCOLOR::operator != ( CONST D3DXCOLOR& c ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `a != c.a`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `b != c.b`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `g != c.g`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `r != c.r`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `r != c.r \|\| g != c.g`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `r != c.r \|\| g != c.g \|\| b != c.b`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **binary_expression** `r != c.r \|\| g != c.g \|\| b != c.b \|\| a != c.a`
- [L1550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1550) **return_statement** `return r != c.r \|\| g != c.g \|\| b != c.b \|\| a != c.a;`


### D3DXVec2Length — [L1569–1582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1569-L1582)

`D3DXINLINE FLOAT D3DXVec2Length ( CONST D3DXVECTOR2 *pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1573) **if_statement** `if(!pV)`
- [L1573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1573) **unary_expression** `!pV`
- [L1574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1574) **return_statement** `return 0.0f;`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1578) **binary_expression** `pV->x * pV->x`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1578) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1578) **binary_expression** `pV->y * pV->y`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1578) **call_expression** `sqrtf(pV->x * pV->x + pV->y * pV->y)`
- [L1578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1578) **return_statement** `return sqrtf(pV->x * pV->x + pV->y * pV->y);`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580) **binary_expression** `pV->x * pV->x`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580) **binary_expression** `pV->y * pV->y`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580) **call_expression** `sqrt(pV->x * pV->x + pV->y * pV->y)`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580) **cast_expression** `(FLOAT) sqrt(pV->x * pV->x + pV->y * pV->y)`
- [L1580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1580) **return_statement** `return (FLOAT) sqrt(pV->x * pV->x + pV->y * pV->y);`


### D3DXVec2LengthSq — [L1584–1593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1584-L1593)

`D3DXINLINE FLOAT D3DXVec2LengthSq ( CONST D3DXVECTOR2 *pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1588) **if_statement** `if(!pV)`
- [L1588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1588) **unary_expression** `!pV`
- [L1589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1589) **return_statement** `return 0.0f;`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1592) **binary_expression** `pV->x * pV->x`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1592) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1592) **binary_expression** `pV->y * pV->y`
- [L1592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1592) **return_statement** `return pV->x * pV->x + pV->y * pV->y;`


### D3DXVec2Dot — [L1595–1604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1595-L1604)

`D3DXINLINE FLOAT D3DXVec2Dot ( CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1599) **binary_expression** `!pV1 \|\| !pV2`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1599) **if_statement** `if(!pV1 \|\| !pV2)`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1599) **unary_expression** `!pV1`
- [L1599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1599) **unary_expression** `!pV2`
- [L1600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1600) **return_statement** `return 0.0f;`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1603) **binary_expression** `pV1->x * pV2->x`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1603) **binary_expression** `pV1->x * pV2->x + pV1->y * pV2->y`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1603) **binary_expression** `pV1->y * pV2->y`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1603) **return_statement** `return pV1->x * pV2->x + pV1->y * pV2->y;`


### D3DXVec2CCW — [L1606–1615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1606-L1615)

`D3DXINLINE FLOAT D3DXVec2CCW ( CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1610) **binary_expression** `!pV1 \|\| !pV2`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1610) **if_statement** `if(!pV1 \|\| !pV2)`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1610) **unary_expression** `!pV1`
- [L1610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1610) **unary_expression** `!pV2`
- [L1611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1611) **return_statement** `return 0.0f;`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1614) **binary_expression** `pV1->x * pV2->y`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1614) **binary_expression** `pV1->x * pV2->y - pV1->y * pV2->x`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1614) **binary_expression** `pV1->y * pV2->x`
- [L1614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1614) **return_statement** `return pV1->x * pV2->y - pV1->y * pV2->x;`


### D3DXVECTOR2* D3DXVec2Add ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 ) — [L1617–1628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1617-L1628)

`D3DXINLINE D3DXVECTOR2* D3DXVec2Add ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1621) **binary_expression** `!pOut \|\| !pV1`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1621) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1621) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1621) **unary_expression** `!pOut`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1621) **unary_expression** `!pV1`
- [L1621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1621) **unary_expression** `!pV2`
- [L1622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1622) **return_statement** `return NULL;`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1625) **assignment_expression** `pOut->x = pV1->x + pV2->x`
- [L1625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1625) **binary_expression** `pV1->x + pV2->x`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1626) **assignment_expression** `pOut->y = pV1->y + pV2->y`
- [L1626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1626) **binary_expression** `pV1->y + pV2->y`
- [L1627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1627) **return_statement** `return pOut;`


### D3DXVECTOR2* D3DXVec2Subtract ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 ) — [L1630–1641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1630-L1641)

`D3DXINLINE D3DXVECTOR2* D3DXVec2Subtract ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1634) **binary_expression** `!pOut \|\| !pV1`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1634) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1634) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1634) **unary_expression** `!pOut`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1634) **unary_expression** `!pV1`
- [L1634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1634) **unary_expression** `!pV2`
- [L1635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1635) **return_statement** `return NULL;`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1638) **assignment_expression** `pOut->x = pV1->x - pV2->x`
- [L1638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1638) **binary_expression** `pV1->x - pV2->x`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1639) **assignment_expression** `pOut->y = pV1->y - pV2->y`
- [L1639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1639) **binary_expression** `pV1->y - pV2->y`
- [L1640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1640) **return_statement** `return pOut;`


### D3DXVECTOR2* D3DXVec2Minimize ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 ) — [L1643–1654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1643-L1654)

`D3DXINLINE D3DXVECTOR2* D3DXVec2Minimize ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1647) **binary_expression** `!pOut \|\| !pV1`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1647) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1647) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1647) **unary_expression** `!pOut`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1647) **unary_expression** `!pV1`
- [L1647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1647) **unary_expression** `!pV2`
- [L1648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1648) **return_statement** `return NULL;`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1651) **assignment_expression** `pOut->x = pV1->x < pV2->x ? pV1->x : pV2->x`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1651) **binary_expression** `pV1->x < pV2->x`
- [L1651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1651) **conditional_expression** `pV1->x < pV2->x ? pV1->x : pV2->x`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1652) **assignment_expression** `pOut->y = pV1->y < pV2->y ? pV1->y : pV2->y`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1652) **binary_expression** `pV1->y < pV2->y`
- [L1652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1652) **conditional_expression** `pV1->y < pV2->y ? pV1->y : pV2->y`
- [L1653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1653) **return_statement** `return pOut;`


### D3DXVECTOR2* D3DXVec2Maximize ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 ) — [L1656–1667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1656-L1667)

`D3DXINLINE D3DXVECTOR2* D3DXVec2Maximize ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1660) **binary_expression** `!pOut \|\| !pV1`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1660) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1660) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1660) **unary_expression** `!pOut`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1660) **unary_expression** `!pV1`
- [L1660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1660) **unary_expression** `!pV2`
- [L1661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1661) **return_statement** `return NULL;`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1664) **assignment_expression** `pOut->x = pV1->x > pV2->x ? pV1->x : pV2->x`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1664) **binary_expression** `pV1->x > pV2->x`
- [L1664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1664) **conditional_expression** `pV1->x > pV2->x ? pV1->x : pV2->x`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1665) **assignment_expression** `pOut->y = pV1->y > pV2->y ? pV1->y : pV2->y`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1665) **binary_expression** `pV1->y > pV2->y`
- [L1665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1665) **conditional_expression** `pV1->y > pV2->y ? pV1->y : pV2->y`
- [L1666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1666) **return_statement** `return pOut;`


### D3DXVECTOR2* D3DXVec2Scale ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV, FLOAT s ) — [L1669–1680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1669-L1680)

`D3DXINLINE D3DXVECTOR2* D3DXVec2Scale ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV, FLOAT s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1673) **binary_expression** `!pOut \|\| !pV`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1673) **if_statement** `if(!pOut \|\| !pV)`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1673) **unary_expression** `!pOut`
- [L1673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1673) **unary_expression** `!pV`
- [L1674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1674) **return_statement** `return NULL;`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1677) **assignment_expression** `pOut->x = pV->x * s`
- [L1677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1677) **binary_expression** `pV->x * s`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1678) **assignment_expression** `pOut->y = pV->y * s`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1678) **binary_expression** `pV->y * s`
- [L1679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1679) **return_statement** `return pOut;`


### D3DXVECTOR2* D3DXVec2Lerp ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2, FLOAT s ) — [L1682–1694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1682-L1694)

`D3DXINLINE D3DXVECTOR2* D3DXVec2Lerp ( D3DXVECTOR2 *pOut, CONST D3DXVECTOR2 *pV1, CONST D3DXVECTOR2 *pV2, FLOAT s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1687) **binary_expression** `!pOut \|\| !pV1`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1687) **binary_expression** `!pOut \|\| !pV1 \|\| !pV2`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1687) **if_statement** `if(!pOut \|\| !pV1 \|\| !pV2)`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1687) **unary_expression** `!pOut`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1687) **unary_expression** `!pV1`
- [L1687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1687) **unary_expression** `!pV2`
- [L1688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1688) **return_statement** `return NULL;`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1691) **assignment_expression** `pOut->x = pV1->x + s * (pV2->x - pV1->x)`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1691) **binary_expression** `pV1->x + s * (pV2->x - pV1->x)`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1691) **binary_expression** `pV2->x - pV1->x`
- [L1691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1691) **binary_expression** `s * (pV2->x - pV1->x)`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1692) **assignment_expression** `pOut->y = pV1->y + s * (pV2->y - pV1->y)`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1692) **binary_expression** `pV1->y + s * (pV2->y - pV1->y)`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1692) **binary_expression** `pV2->y - pV1->y`
- [L1692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1692) **binary_expression** `s * (pV2->y - pV1->y)`
- [L1693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1693) **return_statement** `return pOut;`


### D3DXVec3Length — [L1701–1714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1701-L1714)

`D3DXINLINE FLOAT D3DXVec3Length ( CONST D3DXVECTOR3 *pV )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1705) **if_statement** `if(!pV)`
- [L1705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1705) **unary_expression** `!pV`
- [L1706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1706) **return_statement** `return 0.0f;`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **binary_expression** `pV->x * pV->x`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **binary_expression** `pV->x * pV->x + pV->y * pV->y`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **binary_expression** `pV->x * pV->x + pV->y * pV->y + pV->z * pV->z`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **binary_expression** `pV->y * pV->y`
- [L1710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/d3dx9math.inl#L1710) **binary_expression** `pV->z * pV->z`
