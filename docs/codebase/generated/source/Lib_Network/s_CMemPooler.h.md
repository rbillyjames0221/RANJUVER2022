# RanSource/Lib_Network/s_CMemPooler.h

Source: [RanSource/Lib_Network/s_CMemPooler.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h)

- Encoding: `cp949`; lines: 486
- Parsed function definitions: 29; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L17-L18) **preproc_def** `#define S_CMEMPOOLER_H_`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L24-L25) **preproc_function_def** `#define SAFE_DELETE(p) { if(p) { delete (p); (p)=NULL; } }`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L28-L29) **preproc_function_def** `#define SAFE_DELETE_ARRAY(p) { if(p) { delete[] (p); (p)=NULL; } }`
- [L55–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L55-L75) **struct_specifier** `NODE`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L57) **field_declaration** `TYPE Data;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L58) **field_declaration** `int nRefCount;`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L59) **field_declaration** `NODE* pPrev;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L60) **field_declaration** `NODE* pNext;`
- [L78–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L78-L120) **class_specifier** `TCList`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L81) **declaration** `TCList();`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L82) **declaration** `~TCList();`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L85) **field_declaration** `NODE<TYPE>* m_pHead;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L86) **field_declaration** `NODE<TYPE>* m_pTail;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L87) **field_declaration** `int m_nSize;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L90) **field_declaration** `NODE<TYPE>* GetHead(void);`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L91) **field_declaration** `NODE<TYPE>* GetTail(void);`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L93) **field_declaration** `void RemoveHead(void);`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L94) **field_declaration** `void RemoveTail(void);`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L96) **field_declaration** `NODE<TYPE>* GetNext(NODE<TYPE>* pData);`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L97) **field_declaration** `NODE<TYPE>* GetPrev(NODE<TYPE>* pData);`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L99) **field_declaration** `void AddHead(void);`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L100) **field_declaration** `void AddTail(void);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L102) **field_declaration** `void AddHead(NODE<TYPE>* pData);`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L103) **field_declaration** `void AddTail(NODE<TYPE>* pData);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L105) **field_declaration** `NODE<TYPE>* Get(void);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L106) **field_declaration** `void Release(NODE<TYPE>* pData);`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L108) **field_declaration** `void Remove(NODE<TYPE>* pData);`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L110) **field_declaration** `void AddRef(NODE<TYPE>* pData);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L111) **field_declaration** `void ReleaseRef(NODE<TYPE>* pData);`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L113) **field_declaration** `int GetSize(void);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L114) **field_declaration** `int GetRefCount(NODE<TYPE>* pData);`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L116) **field_declaration** `bool IsEmpty(void);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L117) **field_declaration** `bool IsHead(NODE<TYPE>* pData);`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L118) **field_declaration** `bool IsTail(NODE<TYPE>* pData);`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L119) **field_declaration** `bool IsEnd(NODE<TYPE>* pData);`
- [L123–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L123-L136) **class_specifier** `TCMemPooler`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L126) **declaration** `TCMemPooler(int nStartSize=1000);`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L127) **declaration** `~TCMemPooler(void);`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L129) **field_declaration** `TCList<TYPE>* m_pUse;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L130) **field_declaration** `TCList<TYPE>* m_pUnUse;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L133) **field_declaration** `TYPE* Get(void);`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L134) **field_declaration** `void Release(TYPE* t);`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L135) **field_declaration** `void ClearAll(void);`

## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L16) `#ifndef S_CMEMPOOLER_H_`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L17) `#define S_CMEMPOOLER_H_`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L19) `#if _MSC_VER > 1000`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L21) `#endif`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L23) `#ifndef SAFE_DELETE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L24) `#define SAFE_DELETE(p) { if(p) { delete (p); (p)=NULL; } }`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L25) `#endif`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L27) `#ifndef SAFE_DELETE_ARRAY`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L28) `#define SAFE_DELETE_ARRAY(p) { if(p) { delete[] (p); (p)=NULL; } }`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L29) `#endif`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L435) `#endif`

## Function list
- [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L62-L67) `NODE()` → [`NODE`](../../symbols/0c.md#sym-0c1fb64dcd9b0f0ebee68cd9143fe64be795b2ce)
- [L69–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L69-L74) `void Reset()` → [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L142-L148) `TCList<TYPE>::TCList()` → [`TCList`](../../symbols/0d.md#sym-0da26b76f06416e7825fad79fe1966866fe69d33)
- [L151–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L151-L157) `TCList<TYPE>::~TCList()` → [`~TCList`](../../symbols/2d.md#sym-2d388c3a1d5b383f4297762fa3d43faaae15ea55)
- [L160–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L160-L166) `void TCList<TYPE>::AddHead(void)` → [`AddHead`](../../symbols/c5.md#sym-c51d04f11041e5d5f01ac4d104aef18462ac3c37)
- [L169–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L169-L189) `void TCList<TYPE>::AddHead(NODE<TYPE>* pData)` → [`AddHead`](../../symbols/c5.md#sym-c51d04f11041e5d5f01ac4d104aef18462ac3c37)
- [L192–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L192-L206) `void TCList<TYPE>::RemoveHead(void)` → [`RemoveHead`](../../symbols/0a.md#sym-0aff1942597ceb2f909c88d8a63a194a150160d4)
- [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L209-L212) `NODE<TYPE>* TCList<TYPE>::GetHead()` → [`GetHead`](../../symbols/5e.md#sym-5e62b5749aac66287752761668371705dc7de953)
- [L215–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L215-L220) `void TCList<TYPE>::AddTail(void)` → [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558)
- [L223–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L223-L243) `void TCList<TYPE>::AddTail(NODE<TYPE>* pData)` → [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558)
- [L246–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L246-L260) `void TCList<TYPE>::RemoveTail(void)` → [`RemoveTail`](../../symbols/c2.md#sym-c27af871f05622c0d500c5205718c2aad4ed352e)
- [L263–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L263-L266) `NODE<TYPE>* TCList<TYPE>::GetTail()` → [`GetTail`](../../symbols/04.md#sym-04c68268a522fd5e73e70eea6683ddda3406695f)
- [L269–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L269-L272) `NODE<TYPE>* TCList<TYPE>::GetNext(NODE<TYPE>* pData)` → [`GetNext`](../../symbols/29.md#sym-2978b3aecbb61edf38df141820e36ba96a5c8b88)
- [L275–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L275-L278) `NODE<TYPE>* TCList<TYPE>::GetPrev(NODE<TYPE>* pData)` → [`GetPrev`](../../symbols/f1.md#sym-f1462d61fac4934adb05fff24ccccd038c66ef9f)
- [L281–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L281-L292) `NODE<TYPE>* TCList<TYPE>::Get(void)` → [`Get`](../../symbols/bf.md#sym-bfffd736cddd08a4eee689949c3399cb61da773b)
- [L295–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L295-L319) `void TCList<TYPE>::Release(NODE<TYPE>* pData)` → [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87)
- [L322–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L322-L338) `void TCList<TYPE>::Remove(NODE<TYPE>* pData)` → [`Remove`](../../symbols/e9.md#sym-e963907dac5cd5c017869b4c96c18021c9bd058b)
- [L341–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L341-L344) `void TCList<TYPE>::AddRef(NODE<TYPE>* pData)` → [`AddRef`](../../symbols/cf.md#sym-cf95dbfbe34af6368ec80f269c857d5cdd1fddde)
- [L347–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L347-L350) `void TCList<TYPE>::ReleaseRef(NODE<TYPE>* pData)` → [`ReleaseRef`](../../symbols/e9.md#sym-e9e907fef44498ef7de7f1f7ae9eda3ac9045044)
- [L353–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L353-L356) `int TCList<TYPE>::GetSize(void)` → [`GetSize`](../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L359–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L359-L362) `int TCList<TYPE>::GetRefCount(NODE<TYPE>* pData)` → [`GetRefCount`](../../symbols/b4.md#sym-b4484f3720d30c95fb5e6eb70ade78856c3bf23a)
- [L365–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L365-L369) `bool TCList<TYPE>::IsEmpty(void)` → [`IsEmpty`](../../symbols/00.md#sym-002b9d3672a67b31dde384d5c82b77b20d5c5873)
- [L372–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L372-L376) `bool TCList<TYPE>::IsHead(NODE<TYPE>* pData)` → [`IsHead`](../../symbols/c4.md#sym-c447d515bd771ac7be438b08f6c4e06059c43e41)
- [L379–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L379-L383) `bool TCList<TYPE>::IsTail(NODE<TYPE>* pData)` → [`IsTail`](../../symbols/f7.md#sym-f72ef4f6f8d1ea08c4504aa44c26c31bb06a54b2)
- [L386–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L386-L389) `bool TCList<TYPE>::IsEnd(NODE<TYPE>* pData)` → [`IsEnd`](../../symbols/69.md#sym-69448dc528c65c2fbbaef0f433b3d921299605ab)
- [L394–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L394-L406) `TCMemPooler<TYPE>::TCMemPooler(int nStartSize)` → [`TCMemPooler`](../../symbols/48.md#sym-48274cf0488b827305c7ad11f5d19ed17a8d0298)
- [L409–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L409-L413) `TCMemPooler<TYPE>::~TCMemPooler(void)` → [`~TCMemPooler`](../../symbols/14.md#sym-14aa3d9973d1edb1b8154a3ccc92b23933c30c23)
- [L416–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L416-L423) `TYPE* TCMemPooler<TYPE>::Get()` → [`Get`](../../symbols/bf.md#sym-bfffd736cddd08a4eee689949c3399cb61da773b)
- [L426–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L426-L432) `void TCMemPooler<TYPE>::Release(TYPE* t)` → [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87)

### NODE — [L62–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L62-L67)

`NODE()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L64) **assignment_expression** `nRefCount = 0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L65) **assignment_expression** `pPrev = NULL`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L66) **assignment_expression** `pNext = NULL`

### Reset — [L69–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L69-L74)

`void Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L71) **assignment_expression** `nRefCount = 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L72) **assignment_expression** `pPrev = NULL`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L73) **assignment_expression** `pNext = NULL`

### TCList<TYPE>::TCList — [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L142-L148)

`TCList<TYPE>::TCList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L144) **assignment_expression** `m_pHead = NULL`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L145) **assignment_expression** `m_pTail = m_pHead`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L146) **assignment_expression** `m_nSize = 0`

### TCList<TYPE>::~TCList — [L151–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L151-L157)

`TCList<TYPE>::~TCList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L153) **init_declarator** `nSize = m_nSize`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L155) **assignment_expression** `i=0`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L155) **binary_expression** `i<nSize`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L155) **for_statement** `for (i=0; i<nSize; i++)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L155) **update_expression** `i++`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L156) **call_expression** `RemoveHead()`

### TCList<TYPE>::AddHead — [L160–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L160-L166)

`void TCList<TYPE>::AddHead(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L162) **init_declarator** `* pTemp = NULL`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L163) **assignment_expression** `pTemp = new NODE<TYPE>`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L163) **new_expression** `new NODE<TYPE>`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L165) **call_expression** `AddHead(pTemp)`

### TCList<TYPE>::AddHead — [L169–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L169-L189)

`void TCList<TYPE>::AddHead(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L171) **binary_expression** `pData == NULL`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L171) **if_statement** `if (pData == NULL)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L171) **return_statement** `return;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L174) **binary_expression** `m_nSize == 0`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L174) **if_statement** `if (m_nSize == 0)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L176) **assignment_expression** `m_pHead = pData`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L177) **assignment_expression** `m_pHead->pNext = NULL`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L178) **assignment_expression** `m_pHead->pPrev = NULL`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L179) **assignment_expression** `m_pTail = m_pHead`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L183) **assignment_expression** `pData->pPrev = NULL`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L184) **assignment_expression** `pData->pNext = m_pHead`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L185) **assignment_expression** `m_pHead->pPrev = pData`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L186) **assignment_expression** `m_pHead = pData`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L188) **update_expression** `m_nSize++`

### TCList<TYPE>::RemoveHead — [L192–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L192-L206)

`void TCList<TYPE>::RemoveHead(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L194) **init_declarator** `* pTemp = NULL`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L196) **binary_expression** `m_pHead == NULL`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L196) **if_statement** `if (m_pHead == NULL)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L196) **return_statement** `return;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L198) **assignment_expression** `pTemp = m_pHead->pNext`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L199) **delete_expression** `delete m_pHead`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L200) **binary_expression** `pTemp != NULL`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L200) **if_statement** `if (pTemp != NULL)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L202) **assignment_expression** `m_pHead = pTemp`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L203) **assignment_expression** `m_pHead->pPrev = NULL`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L205) **update_expression** `m_nSize--`

### TCList<TYPE>::GetHead — [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L209-L212)

`NODE<TYPE>* TCList<TYPE>::GetHead()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L211) **return_statement** `return m_pHead;`

### TCList<TYPE>::AddTail — [L215–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L215-L220)

`void TCList<TYPE>::AddTail(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L217) **init_declarator** `* pTemp = NULL`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L218) **assignment_expression** `pTemp = new NODE<TYPE>`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L218) **new_expression** `new NODE<TYPE>`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L219) **call_expression** `AddTail(pTemp)`

### TCList<TYPE>::AddTail — [L223–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L223-L243)

`void TCList<TYPE>::AddTail(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L225) **binary_expression** `pData == NULL`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L225) **if_statement** `if (pData == NULL)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L225) **return_statement** `return;`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L228) **binary_expression** `m_nSize == 0`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L228) **if_statement** `if (m_nSize == 0)`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L230) **assignment_expression** `m_pHead = pData`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L231) **assignment_expression** `m_pHead->pNext = NULL`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L232) **assignment_expression** `m_pHead->pPrev = NULL`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L233) **assignment_expression** `m_pTail = m_pHead`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L237) **assignment_expression** `pData->pNext = NULL`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L238) **assignment_expression** `pData->pPrev = m_pTail`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L239) **assignment_expression** `m_pTail->pNext = pData`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L240) **assignment_expression** `m_pTail = pData`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L242) **update_expression** `m_nSize++`

### TCList<TYPE>::RemoveTail — [L246–260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L246-L260)

`void TCList<TYPE>::RemoveTail(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L248) **init_declarator** `* pTemp = NULL`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L250) **binary_expression** `m_pTail == NULL`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L250) **if_statement** `if (m_pTail == NULL)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L250) **return_statement** `return;`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L252) **assignment_expression** `pTemp = m_pTail->pPrev`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L253) **delete_expression** `delete m_pTail`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L254) **binary_expression** `pTemp != NULL`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L254) **if_statement** `if (pTemp != NULL)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L256) **assignment_expression** `m_pTail = pTemp`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L257) **assignment_expression** `m_pTail->pNext = NULL`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L259) **update_expression** `m_nSize--`

### TCList<TYPE>::GetTail — [L263–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L263-L266)

`NODE<TYPE>* TCList<TYPE>::GetTail()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L265) **return_statement** `return m_pTail;`

### TCList<TYPE>::GetNext — [L269–272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L269-L272)

`NODE<TYPE>* TCList<TYPE>::GetNext(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L271) **return_statement** `return pData->pNext;`

### TCList<TYPE>::GetPrev — [L275–278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L275-L278)

`NODE<TYPE>* TCList<TYPE>::GetPrev(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L277) **return_statement** `return pData->pPrev;`

### TCList<TYPE>::Get — [L281–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L281-L292)

`NODE<TYPE>* TCList<TYPE>::Get(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L283) **init_declarator** `* pTemp = NULL`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L284) **assignment_expression** `pTemp = GetHead()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L284) **call_expression** `GetHead()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L285) **binary_expression** `pTemp == NULL`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L285) **if_statement** `if (pTemp == NULL)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L287) **call_expression** `AddHead()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L288) **assignment_expression** `pTemp = GetHead()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L288) **call_expression** `GetHead()`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L290) **call_expression** `Release(pTemp)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L291) **return_statement** `return pTemp;`

### TCList<TYPE>::Release — [L295–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L295-L319)

`void TCList<TYPE>::Release(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L297) **binary_expression** `pData == NULL`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L297) **if_statement** `if (pData == NULL)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L297) **return_statement** `return;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L299) **binary_expression** `pData == m_pHead`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L299) **if_statement** `if (pData == m_pHead)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L301) **assignment_expression** `m_pHead = pData->pNext`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L303) **binary_expression** `m_pHead == NULL`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L303) **if_statement** `if (m_pHead == NULL)`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L304) **assignment_expression** `m_pTail = NULL`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L306) **assignment_expression** `pData->pNext->pPrev = NULL`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L310) **assignment_expression** `pData->pPrev->pNext = pData->pNext`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L313) **binary_expression** `pData->pNext == NULL`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L313) **if_statement** `if (pData->pNext == NULL)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L314) **assignment_expression** `m_pTail = pData->pPrev`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L316) **assignment_expression** `pData->pNext->pPrev = pData->pPrev`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L318) **update_expression** `m_nSize--`

### TCList<TYPE>::Remove — [L322–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L322-L338)

`void TCList<TYPE>::Remove(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L324) **binary_expression** `pData == NULL`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L324) **if_statement** `if (pData == NULL)`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L324) **return_statement** `return;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L326) **binary_expression** `pData == m_pHead`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L326) **if_statement** `if (pData == m_pHead)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L327) **call_expression** `RemoveHead()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L328) **binary_expression** `pData == m_pTail`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L328) **if_statement** `if (pData == m_pTail )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L329) **call_expression** `RemoveTail()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L332) **assignment_expression** `pData->pPrev->pNext = pData->pNext`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L333) **assignment_expression** `pData->pNext->pPrev = pData->pPrev`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L335) **delete_expression** `delete pData`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L336) **update_expression** `m_nSize--`

### TCList<TYPE>::AddRef — [L341–344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L341-L344)

`void TCList<TYPE>::AddRef(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L343) **update_expression** `pData->nRefCount++`

### TCList<TYPE>::ReleaseRef — [L347–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L347-L350)

`void TCList<TYPE>::ReleaseRef(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L349) **update_expression** `pData->nRefCount--`

### TCList<TYPE>::GetSize — [L353–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L353-L356)

`int TCList<TYPE>::GetSize(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L355) **return_statement** `return m_nSize;`

### TCList<TYPE>::GetRefCount — [L359–362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L359-L362)

`int TCList<TYPE>::GetRefCount(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L361) **return_statement** `return pData->nRefCount;`

### TCList<TYPE>::IsEmpty — [L365–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L365-L369)

`bool TCList<TYPE>::IsEmpty(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L367) **binary_expression** `m_nSize == 0`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L367) **if_statement** `if (m_nSize == 0)`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L367) **return_statement** `return true;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L368) **return_statement** `return false;`

### TCList<TYPE>::IsHead — [L372–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L372-L376)

`bool TCList<TYPE>::IsHead(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L374) **binary_expression** `pData == m_pHead`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L374) **if_statement** `if (pData == m_pHead)`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L374) **return_statement** `return true;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L375) **return_statement** `return false;`

### TCList<TYPE>::IsTail — [L379–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L379-L383)

`bool TCList<TYPE>::IsTail(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L381) **binary_expression** `pData == m_pTail`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L381) **if_statement** `if (pData == m_pTail)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L381) **return_statement** `return true;`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L382) **return_statement** `return false;`

### TCList<TYPE>::IsEnd — [L386–389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L386-L389)

`bool TCList<TYPE>::IsEnd(NODE<TYPE>* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L388) **call_expression** `IsTail(pData)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L388) **return_statement** `return IsTail(pData);`

### TCMemPooler<TYPE>::TCMemPooler — [L394–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L394-L406)

`TCMemPooler<TYPE>::TCMemPooler(int nStartSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L396) **assignment_expression** `m_pUse = NULL`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L397) **assignment_expression** `m_pUnUse = NULL`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L398) **assignment_expression** `m_pUse = new TCList<TYPE>`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L398) **new_expression** `new TCList<TYPE>`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L399) **assignment_expression** `m_pUnUse = new TCList<TYPE>`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L399) **new_expression** `new TCList<TYPE>`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L402) **assignment_expression** `i=0`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L402) **binary_expression** `i<nStartSize`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L402) **for_statement** `for (i=0; i<nStartSize; ++i)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L402) **update_expression** `++i`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L404) **call_expression** `m_pUnUse->AddHead()`

### TCMemPooler<TYPE>::~TCMemPooler — [L409–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L409-L413)

`TCMemPooler<TYPE>::~TCMemPooler(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L411) **call_expression** `SAFE_DELETE(m_pUse)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L412) **call_expression** `SAFE_DELETE(m_pUnUse)`

### TCMemPooler<TYPE>::Get — [L416–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L416-L423)

`TYPE* TCMemPooler<TYPE>::Get()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L418) **init_declarator** `* pTemp = NULL`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L419) **assignment_expression** `pTemp = m_pUnUse->Get()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L419) **call_expression** `m_pUnUse->Get()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L420) **if_statement** `if (pTemp)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L421) **call_expression** `m_pUse->AddHead(pTemp)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L422) **cast_expression** `(TYPE*) pTemp`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L422) **return_statement** `return (TYPE*) pTemp;`

### TCMemPooler<TYPE>::Release — [L426–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L426-L432)

`void TCMemPooler<TYPE>::Release(TYPE* t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L428) **binary_expression** `t == NULL`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L428) **if_statement** `if (t == NULL)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L428) **return_statement** `return;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L430) **call_expression** `m_pUse->Release((NODE<TYPE>*) t)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L430) **cast_expression** `(NODE<TYPE>*) t`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L431) **call_expression** `m_pUnUse->AddHead((NODE<TYPE>*) t)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L431) **cast_expression** `(NODE<TYPE>*) t`

## Global, member initializer and inline expression evidence
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L19) **binary_expression** `_MSC_VER > 1000`

## Call-name cross-reference candidates
- [`AddHead`](../../symbols/c5.md#sym-c51d04f11041e5d5f01ac4d104aef18462ac3c37): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L165), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L287), [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L404), [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L421), [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L431)
- [`AddTail`](../../symbols/65.md#sym-65c607b575c53ef6bc81f657652ea10afea71558): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L219)
- [`Get`](../../symbols/bf.md#sym-bfffd736cddd08a4eee689949c3399cb61da773b): [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L419)
- [`GetHead`](../../symbols/5e.md#sym-5e62b5749aac66287752761668371705dc7de953): [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L284), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L288)
- [`IsTail`](../../symbols/f7.md#sym-f72ef4f6f8d1ea08c4504aa44c26c31bb06a54b2): [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L388)
- [`Release`](../../symbols/d4.md#sym-d41f56cea1ac933d25c57aebc6522e2b6c58eb87): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L290), [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L430)
- [`RemoveHead`](../../symbols/0a.md#sym-0aff1942597ceb2f909c88d8a63a194a150160d4): [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L156), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L327)
- [`RemoveTail`](../../symbols/c2.md#sym-c27af871f05622c0d500c5205718c2aad4ed352e): [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L329)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L411), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L412)

## Lexical fallback (review macro or parser coverage)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L59) `NODE* pPrev;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L60) `NODE* pNext;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L85) `NODE<TYPE>* m_pHead;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L86) `NODE<TYPE>* m_pTail;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L90) `NODE<TYPE>* GetHead(void);`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L91) `NODE<TYPE>* GetTail(void);`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L96) `NODE<TYPE>* GetNext(NODE<TYPE>* pData);`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L97) `NODE<TYPE>* GetPrev(NODE<TYPE>* pData);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L102) `void AddHead(NODE<TYPE>* pData);`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L103) `void AddTail(NODE<TYPE>* pData);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L105) `NODE<TYPE>* Get(void);`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L106) `void Release(NODE<TYPE>* pData);`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L108) `void Remove(NODE<TYPE>* pData);`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L110) `void AddRef(NODE<TYPE>* pData);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L111) `void ReleaseRef(NODE<TYPE>* pData);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L114) `int GetRefCount(NODE<TYPE>* pData);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L117) `bool IsHead(NODE<TYPE>* pData);`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L118) `bool IsTail(NODE<TYPE>* pData);`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L119) `bool IsEnd(NODE<TYPE>* pData);`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L129) `TCList<TYPE>* m_pUse;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L130) `TCList<TYPE>* m_pUnUse;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L133) `TYPE* Get(void);`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L134) `void Release(TYPE* t);`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L169) `void TCList<TYPE>::AddHead(NODE<TYPE>* pData)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L181) `else`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L209) `NODE<TYPE>* TCList<TYPE>::GetHead()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L223) `void TCList<TYPE>::AddTail(NODE<TYPE>* pData)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L235) `else`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L263) `NODE<TYPE>* TCList<TYPE>::GetTail()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L269) `NODE<TYPE>* TCList<TYPE>::GetNext(NODE<TYPE>* pData)`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L275) `NODE<TYPE>* TCList<TYPE>::GetPrev(NODE<TYPE>* pData)`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L281) `NODE<TYPE>* TCList<TYPE>::Get(void)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L295) `void TCList<TYPE>::Release(NODE<TYPE>* pData)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L305) `else`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L308) `else`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L315) `else`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L322) `void TCList<TYPE>::Remove(NODE<TYPE>* pData)`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L330) `else`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L341) `void TCList<TYPE>::AddRef(NODE<TYPE>* pData)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L347) `void TCList<TYPE>::ReleaseRef(NODE<TYPE>* pData)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L359) `int TCList<TYPE>::GetRefCount(NODE<TYPE>* pData)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L372) `bool TCList<TYPE>::IsHead(NODE<TYPE>* pData)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L379) `bool TCList<TYPE>::IsTail(NODE<TYPE>* pData)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L386) `bool TCList<TYPE>::IsEnd(NODE<TYPE>* pData)`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L416) `TYPE* TCMemPooler<TYPE>::Get()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CMemPooler.h#L426) `void TCMemPooler<TYPE>::Release(TYPE* t)`
