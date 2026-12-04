# RanSource/Lib_Network/DaumGameCrypt.h

Source: [RanSource/Lib_Network/DaumGameCrypt.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h)

- Encoding: `utf-8-sig`; lines: 77
- Parsed function definitions: 0; syntax errors: 10
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L7) `tchar.h` — external/unresolved
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L43) `daumencrypt.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L6-L7) **preproc_def** `#define _CDAUMGAMECRYPT_H_`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L17) **declaration** `const IID IID_IEncrypt = {0x40E692F5,0xCC5D,0x4609,{0x94,0x8D,0x09,0x88,0x12,0x5F,0xF8,0xB4}};`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L18) **declaration** `const IID IID_IDecrypt = {0xBA5723E0,0x7F1C,0x4418,{0x94,0x91,0x21,0x19,0xEF,0x75,0xEB,0x83}};`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L19) **declaration** `const CLSID CLSID_Encrypt = {0x285659A3,0x6F2B,0x4036,{0x94,0xAC,0x53,0x4E,0x4D,0x23,0x88,0x86}};`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L20) **declaration** `const CLSID CLSID_Decrypt = {0x9AC5B738,0x6E08,0x4148,{0xB3,0x37,0x63,0xCE,0xC5,0x09,0x0C,0x49}};`
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L23-L26) **declaration** `public IDispatch { public: virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE Init(BSTR key) = 0;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L27) **declaration** `virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_Input(/* [retval][out] */ BSTR *pVal) = 0;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L28) **declaration** `virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_Input(/* [in] */ BSTR newVal) = 0;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L29) **declaration** `virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_Output(/* [retval][out] */ BSTR *pVal) = 0;`
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L33-L36) **declaration** `public IDispatch { public: virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE Init(BSTR key) = 0;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L37) **declaration** `virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_Input(/* [retval][out] */ BSTR *pVal) = 0;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L38) **declaration** `virtual /* [helpstring][id][propput] */ HRESULT STDMETHODCALLTYPE put_Input(/* [in] */ BSTR newVal) = 0;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L39) **declaration** `virtual /* [helpstring][id][propget] */ HRESULT STDMETHODCALLTYPE get_Output(/* [retval][out] */ BSTR *pVal) = 0;`
- [L48–74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L48-L74) **class_specifier** `CDaumGameCrypt`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L51) **declaration** `CDaumGameCrypt( void );`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L52) **declaration** `~CDaumGameCrypt( void );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L55) **field_declaration** `BOOL Init( void );`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L56) **field_declaration** `void Destroy( void );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L58) **field_declaration** `BOOL SetKey( LPCTSTR szKey );`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L60) **field_declaration** `BOOL Encrypt( IN LPCTSTR szText, OUT LPTSTR szEncryptText, int nMaxSize );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L61) **field_declaration** `BOOL Decrypt( IN LPCTSTR szEncryptedText, OUT LPTSTR szText, int nMaxSize );`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L64) **field_declaration** `BOOL m_bInit;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L68) **field_declaration** `DAUM::IEncryptPtr m_pEncrypt;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L69) **field_declaration** `DAUM::IDecryptPtr m_pDecrypt;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L71) **field_declaration** `daum_encrypt_type* m_pCryptor;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L1) `#if _MSC_VER >= 1000`
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L3) `#endif`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L5) `#ifndef _CDAUMGAMECRYPT_H_`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L6) `#define _CDAUMGAMECRYPT_H_`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L10) `#ifdef _WIN32`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L15) `#endif`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L42) `#else`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L46) `#endif`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) `#if defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L67) `#ifdef _WIN32`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L70) `#else`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L72) `#endif`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L73) `#endif`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L76) `#endif`

## Global, member initializer and inline expression evidence
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L1) **binary_expression** `_MSC_VER >= 1000`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L12) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L17) **init_declarator** `IID_IEncrypt = {0x40E692F5,0xCC5D,0x4609,{0x94,0x8D,0x09,0x88,0x12,0x5F,0xF8,0xB4}}`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L18) **init_declarator** `IID_IDecrypt = {0xBA5723E0,0x7F1C,0x4418,{0x94,0x91,0x21,0x19,0xEF,0x75,0xEB,0x83}}`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L19) **init_declarator** `CLSID_Encrypt = {0x285659A3,0x6F2B,0x4036,{0x94,0xAC,0x53,0x4E,0x4D,0x23,0x88,0x86}}`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L20) **init_declarator** `CLSID_Decrypt = {0x9AC5B738,0x6E08,0x4148,{0xB3,0x37,0x63,0xCE,0xC5,0x09,0x0C,0x49}}`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L22) **call_expression** `MIDL_INTERFACE("<string>")`
- [L23–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L23-L26) **init_declarator** `IDispatch { public: virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE Init(BSTR key) = 0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L26) **assignment_expression** `Init(BSTR key) = 0`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L26) **call_expression** `Init(BSTR key)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L27) **init_declarator** `STDMETHODCALLTYPE get_Input(/* [retval][out] */ BSTR *pVal) = 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L28) **init_declarator** `STDMETHODCALLTYPE put_Input(/* [in] */ BSTR newVal) = 0`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L29) **init_declarator** `STDMETHODCALLTYPE get_Output(/* [retval][out] */ BSTR *pVal) = 0`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L32) **call_expression** `MIDL_INTERFACE("<string>")`
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L33-L36) **init_declarator** `IDispatch { public: virtual /* [helpstring][id] */ HRESULT STDMETHODCALLTYPE Init(BSTR key) = 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L36) **assignment_expression** `Init(BSTR key) = 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L36) **call_expression** `Init(BSTR key)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L37) **init_declarator** `STDMETHODCALLTYPE get_Input(/* [retval][out] */ BSTR *pVal) = 0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L38) **init_declarator** `STDMETHODCALLTYPE put_Input(/* [in] */ BSTR newVal) = 0`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L39) **init_declarator** `STDMETHODCALLTYPE get_Output(/* [retval][out] */ BSTR *pVal) = 0`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L65) **binary_expression** `defined(KRT_PARAM) \|\| defined(KR_PARAM) \|\| defined(CH_PARAM) \|\| defined(TH_PARAM) \|\| defined(ID_PARAM) \|\| defined(JP_PARAM) \|\| defined(MY_PARAM) \|\| defined(MYE_PARAM) \|\| defined(PH_PARAM) \|\| defined ( GS_PARAM ) \|\| defined(_RELEASED)`

## Call-name cross-reference candidates
- [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L26), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L36)
- [`MIDL_INTERFACE`](../../symbols/83.md#sym-83325ef8b05ba88ea61d62b60c7618c17309a453): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L22), [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L32)

## Lexical fallback (review macro or parser coverage)
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L71) `daum_encrypt_type* m_pCryptor;`

## Parser issue locations
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L26) ERROR
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L26) ERROR
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L30) ERROR
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L36) ERROR
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L36) ERROR
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L40) ERROR
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L60) ERROR
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L60) ERROR
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L61) ERROR
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/DaumGameCrypt.h#L61) ERROR
