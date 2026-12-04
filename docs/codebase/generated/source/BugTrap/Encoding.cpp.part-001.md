# RanSource/BugTrap/Encoding.cpp — part 1

[Back to file index](Encoding.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L1) `stdafx.h` — relative-exact: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L16) `Encoding.h` — relative-exact: [RanSource/BugTrap/Encoding.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L17) `MemStream.h` — relative-exact: [RanSource/BugTrap/MemStream.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/MemStream.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L18) `BugTrapUtils.h` — relative-exact: [RanSource/BugTrap/BugTrapUtils.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrapUtils.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L19) `TextFormat.h` — relative-exact: [RanSource/BugTrap/TextFormat.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/TextFormat.h)


## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L22-L23) **preproc_def** `#define new DEBUG_NEW`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L26-L27) **preproc_def** `#define ASCII_MAX 0x007F`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L28-L29) **preproc_def** `#define NON_ASCII_CHAR 0x80`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L30-L31) **preproc_def** `#define UTF8_2_MAX 0x07FF`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L32-L33) **preproc_def** `#define UTF8_3_MAX 0xFFFF`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L34-L35) **preproc_def** `#define UTF8_1ST_OF_2 0xC0 // 110xxxxx`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L36-L37) **preproc_def** `#define UTF8_1ST_OF_3 0xE0 // 1110xxxx`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L38-L39) **preproc_def** `#define UTF8_1ST_OF_4 0xF0 // 11110xxx`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L40-L41) **preproc_def** `#define UTF8_TRAIL 0x80 // 10xxxxxx`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L43) **declaration** `CUTF8Decoder CUTF8Decoder::m_instance;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L45) **declaration** `CUTF16LeDecoder CUTF16LeDecoder::m_instance;`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L47) **declaration** `CUTF16BeDecoder CUTF16BeDecoder::m_instance;`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L49) **declaration** `CAnsiDecoder CAnsiDecoder::m_instance;`


## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L21) `#ifdef _DEBUG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L22) `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L23) `#endif`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L26) `#define ASCII_MAX 0x007F`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L28) `#define NON_ASCII_CHAR 0x80`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L30) `#define UTF8_2_MAX 0x07FF`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L32) `#define UTF8_3_MAX 0xFFFF`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L34) `#define UTF8_1ST_OF_2 0xC0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L36) `#define UTF8_1ST_OF_3 0xE0`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L38) `#define UTF8_1ST_OF_4 0xF0`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L40) `#define UTF8_TRAIL 0x80`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L58) `#ifndef _UNICODE`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L63) `#else`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L65) `#endif`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L71) `#ifdef _UNICODE`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L73) `#endif`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L77) `#ifndef _UNICODE`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L79) `#endif`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L81) `#ifdef _UNICODE`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L83) `#endif`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L385) `#ifdef _UNICODE`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L399) `#else`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L411) `#endif`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L446) `#ifdef _UNICODE`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L452) `#else`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L456) `#endif`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L476) `#ifdef _UNICODE`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L480) `#else`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L485) `#endif`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L556) `#ifdef _UNICODE`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L563) `#else`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L565) `#endif`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L578) `#ifdef _UNICODE`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L580) `#else`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L587) `#endif`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L857) `#ifdef _UNICODE`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L859) `#else`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L861) `#endif`


## Function list
- [L56–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L56-L86) `static DWORD GetUnicodeValue(const TCHAR* pchValue, size_t& nCharSize)` → [`GetUnicodeValue`](../../symbols/53.md#sym-53db3368b5106ce85589c53084ea5433d8a20b84)
- [L92–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L92-L138) `bool CUTF8EncStream::WriteUTF8Bin(DWORD dwUnicodeChar)` → [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8)
- [L144–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L144-L167) `bool CUTF8EncStream::WriteUTF8Hex(DWORD dwUnicodeChar)` → [`WriteUTF8Hex`](../../symbols/12.md#sym-12bcedc68679ef9e1eeb28715eecd9db8652ef6b)
- [L173–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L173-L184) `bool CUTF8EncStream::WriteUTF8Bin(PCTSTR pszString)` → [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8)
- [L190–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L190-L201) `bool CUTF8EncStream::WriteUTF8Hex(PCTSTR pszString)` → [`WriteUTF8Hex`](../../symbols/12.md#sym-12bcedc68679ef9e1eeb28715eecd9db8652ef6b)
- [L208–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L208-L212) `bool CUTF8EncStream::WriteUTF8Bin(const TCHAR* pchValue, size_t& nCharSize)` → [`WriteUTF8Bin`](../../symbols/dc.md#sym-dc5ff8ef8a9da4837cdd7b8a29f03a844da515d8)
- [L219–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L219-L223) `bool CUTF8EncStream::WriteUTF8Hex(const TCHAR* pchValue, size_t& nCharSize)` → [`WriteUTF8Hex`](../../symbols/12.md#sym-12bcedc68679ef9e1eeb28715eecd9db8652ef6b)
- [L233–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L233-L252) `bool Write7BitEncodedInt(size_t nValue, PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)` → [`Write7BitEncodedInt`](../../symbols/b9.md#sym-b9f3b9c6a99333ec21e9643a2403530152f0028b)
- [L261–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L261-L275) `size_t Read7BitEncodedInt(PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)` → [`Read7BitEncodedInt`](../../symbols/3a.md#sym-3aa7e462814631184984f36b135070ef834f43f4)
- [L286–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L286-L315) `bool WriteBinaryString(CUTF8EncStream& rEncStream, PCTSTR pszString, PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)` → [`WriteBinaryString`](../../symbols/b5.md#sym-b5aab6ce10906aad6c29b7bd905d6bc8f9aabf78)
- [L325–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L325-L330) `bool WriteBinaryString(PCTSTR pszString, PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)` → [`WriteBinaryString`](../../symbols/b5.md#sym-b5aab6ce10906aad6c29b7bd905d6bc8f9aabf78)
- [L340–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L340-L413) `size_t UTF8DecodeChar(const BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)` → [`UTF8DecodeChar`](../../symbols/f4.md#sym-f4c58f1c325f3fec28dc10772d641b524d4ed2e0)
- [L423–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L423-L431) `size_t UTF16BeDecodeChar(BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)` → [`UTF16BeDecodeChar`](../../symbols/41.md#sym-4115f1c42f7081755b20cf9e82c6f9f804f7d299)
- [L441–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L441-L461) `size_t UTF16LeDecodeChar(const BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)` → [`UTF16LeDecodeChar`](../../symbols/33.md#sym-338bc9d99ed77588d20d255735ef534f70a1625a)
- [L471–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L471-L490) `size_t AnsiDecodeChar(const BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)` → [`AnsiDecodeChar`](../../symbols/3e.md#sym-3ee5b97a9a9f001b7a415c01255d3b558c792c85)
- [L500–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L500-L529) `size_t UTF8DecodeString(const BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)` → [`UTF8DecodeString`](../../symbols/ce.md#sym-ce83a43f318375bd97c19423de631737176e2fad)
- [L539–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L539-L544) `size_t UTF16BeDecodeString(BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)` → [`UTF16BeDecodeString`](../../symbols/ae.md#sym-ae3b653586c4c7e964bd9fb9c6b1d7ac9ca3af36)
- [L554–566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L554-L566) `size_t UTF16LeDecodeString(const BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)` → [`UTF16LeDecodeString`](../../symbols/a5.md#sym-a54e32ce1fca1c8f3b07115fb9b99d7845d71d4e)
- [L576–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L576-L588) `size_t AnsiDecodeString(const BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)` → [`AnsiDecodeString`](../../symbols/a8.md#sym-a865a4d5aef19b27a877a41ba8246a1f3b5f6cad)
- [L595–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L595-L606) `size_t GetUTF8CharSize(const BYTE* pBytes)` → [`GetUTF8CharSize`](../../symbols/a8.md#sym-a8d05e679da2eaacdac1446fe32602d1962274c3)
- [L613–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L613-L617) `bool IsUnicodeLeadChar(const BYTE* pBytes)` → [`IsUnicodeLeadChar`](../../symbols/05.md#sym-05962c9d4a1b87fce2918189e74727e87da67cf4)
- [L624–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L624-L634) `size_t GetUnicodeCharSize(const BYTE* pBytes)` → [`GetUnicodeCharSize`](../../symbols/de.md#sym-dece872beabc5ad497d9cf44a4a7f106237e5faf)
- [L642–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L642-L661) `size_t UTF16BeToLeChar(BYTE* pBytes, size_t nNumBytes)` → [`UTF16BeToLeChar`](../../symbols/f5.md#sym-f58cccb379d389f9276f6bbe7e1c89d9ac8556ee)
- [L669–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L669-L680) `size_t UTF16BeToLeString(BYTE* pBytes, size_t nNumBytes)` → [`UTF16BeToLeString`](../../symbols/59.md#sym-59da8e7f0d58cfa62201b295dcc5173816dde652)
- [L687–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L687-L698) `size_t GetCharSizeInUTF8(const TCHAR* pchValue, size_t& nCharSize)` → [`GetCharSizeInUTF8`](../../symbols/85.md#sym-85cf41662ad49edb7df0b4678f389bdfbc4bf293)
- [L704–715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L704-L715) `size_t GetStringSizeInUTF8(PCTSTR pszString)` → [`GetStringSizeInUTF8`](../../symbols/36.md#sym-36efe8f67f87a26e5dd58e811a3eef0ee69d92ae)
- [L721–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L721-L736) `CBaseDecoder* CBaseDecoder::GetDecoder(TEXT_ENCODING eEncoding)` → [`GetDecoder`](../../symbols/fa.md#sym-fa77fd682fa2d6acd0cd944c0639d9fbea820add)
- [L742–750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L742-L750) `CBaseDecoder* CBaseDecoder::GetDecoder(PCTSTR pszEncoding)` → [`GetDecoder`](../../symbols/fa.md#sym-fa77fd682fa2d6acd0cd944c0639d9fbea820add)
- [L755–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L755-L761) `void CDecInputStream::SetInputStream(CInputStream* pInputStream)` → [`SetInputStream`](../../symbols/19.md#sym-19a487835f435e45f5699dbc07bc3efbb141faf4)
- [L767–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L767-L784) `size_t CDecInputStream::FillBuffer(size_t nNumBytes)` → [`FillBuffer`](../../symbols/1b.md#sym-1bfc3102896f62e30c5eb4e4f77f01b5cd5330be)
- [L790–808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L790-L808) `size_t CDecInputStream::ReadChar(TCHAR arrChar[2])` → [`ReadChar`](../../symbols/b3.md#sym-b388ce9346f4326e102ae388cf56e5caf25bbfc1)
- [L814–844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L814-L844) `bool CDecInputStream::ReadPreamble(TEXT_ENCODING& eEncoding)` → [`ReadPreamble`](../../symbols/1d.md#sym-1d5d40297d88b69714348024cfd49edd5e4b6461)
- [L850–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L850-L872) `size_t CStrInputStream::ReadChar(TCHAR arrChar[2])` → [`ReadChar`](../../symbols/b3.md#sym-b388ce9346f4326e102ae388cf56e5caf25bbfc1)
- [L877–883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L877-L883) `bool CCharInputStream::CheckEncoding(void)` → [`CheckEncoding`](../../symbols/f9.md#sym-f92cf0afd69f24abe785c57934f7c95208844ed4)
- [L889–896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L889-L896) `bool CCharInputStream::CheckEncoding(TEXT_ENCODING eDefaultEncoding)` → [`CheckEncoding`](../../symbols/f9.md#sym-f92cf0afd69f24abe785c57934f7c95208844ed4)


### GetUnicodeValue — [L56–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L56-L86)

`static DWORD GetUnicodeValue(const TCHAR* pchValue, size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L60) **assignment_expression** `arrUnicodeChar[0] = arrUnicodeChar[1] = 0`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L60) **assignment_expression** `arrUnicodeChar[1] = 0`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L61) **assignment_expression** `nCharSize = IsDBCSLeadByte(*pchValue) ? 2 : 1`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L61) **call_expression** `IsDBCSLeadByte(*pchValue)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L61) **conditional_expression** `IsDBCSLeadByte(*pchValue) ? 2 : 1`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L62) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pchValue, (int)nCharSize, arrUnicodeChar, countof(arrUnicodeChar))`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L62) **call_expression** `countof(arrUnicodeChar)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L62) **cast_expression** `(int)nCharSize`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L64) **init_declarator** `* arrUnicodeChar = pchValue`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L67) **binary_expression** `HIGH_SURROGATE_START <= arrUnicodeChar[0]`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L67) **binary_expression** `HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L67) **binary_expression** `arrUnicodeChar[0] <= HIGH_SURROGATE_END`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L67) **if_statement** `if ((HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END) && (LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END))`
- [L67–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L67-L68) **binary_expression** `(HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END) && (LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L68) **binary_expression** `LOW_SURROGATE_START <= arrUnicodeChar[1]`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L68) **binary_expression** `LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L68) **binary_expression** `arrUnicodeChar[1] <= LOW_SURROGATE_END`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L70) **assignment_expression** `dwUnicodeChar = ((arrUnicodeChar[0] - HIGH_SURROGATE_START) << 10) + (arrUnicodeChar[1] - LOW_SURROGATE_START) + 0x10000`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L70) **binary_expression** `((arrUnicodeChar[0] - HIGH_SURROGATE_START) << 10) + (arrUnicodeChar[1] - LOW_SURROGATE_START)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L70) **binary_expression** `((arrUnicodeChar[0] - HIGH_SURROGATE_START) << 10) + (arrUnicodeChar[1] - LOW_SURROGATE_START) + 0x10000`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L70) **binary_expression** `(arrUnicodeChar[0] - HIGH_SURROGATE_START) << 10`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L70) **binary_expression** `arrUnicodeChar[0] - HIGH_SURROGATE_START`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L70) **binary_expression** `arrUnicodeChar[1] - LOW_SURROGATE_START`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L72) **assignment_expression** `nCharSize = 2`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L78) **binary_expression** `arrUnicodeChar[1] == 0`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L78) **call_expression** `_ASSERTE(arrUnicodeChar[1] == 0)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L80) **assignment_expression** `dwUnicodeChar = arrUnicodeChar[0]`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L82) **assignment_expression** `nCharSize = 1`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L85) **return_statement** `return dwUnicodeChar;`


### CUTF8EncStream::WriteUTF8Bin — [L92–138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L92-L138)

`bool CUTF8EncStream::WriteUTF8Bin(DWORD dwUnicodeChar)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L94) **binary_expression** `m_pOutputStream != NULL`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L94) **call_expression** `_ASSERTE(m_pOutputStream != NULL)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L95) **binary_expression** `dwUnicodeChar <= ASCII_MAX`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L95) **if_statement** `if (dwUnicodeChar <= ASCII_MAX)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L98) **call_expression** `m_pOutputStream->WriteByte((BYTE)dwUnicodeChar)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L98) **cast_expression** `(BYTE)dwUnicodeChar`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L98) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)dwUnicodeChar))`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L98) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)dwUnicodeChar)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L99) **return_statement** `return false;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L101) **binary_expression** `dwUnicodeChar <= UTF8_2_MAX`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L101) **if_statement** `if (dwUnicodeChar <= UTF8_2_MAX)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **binary_expression** `(dwUnicodeChar >> 6) & 0x1F`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **binary_expression** `UTF8_1ST_OF_2 \| ((dwUnicodeChar >> 6) & 0x1F)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **binary_expression** `dwUnicodeChar >> 6`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **call_expression** `(BYTE)(UTF8_1ST_OF_2 \| ((dwUnicodeChar >> 6) & 0x1F))`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_2 \| ((dwUnicodeChar >> 6) & 0x1F)))`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_2 \| ((dwUnicodeChar >> 6) & 0x1F))))`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L104) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_2 \| ((dwUnicodeChar >> 6) & 0x1F)))`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L105) **return_statement** `return false;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L107) **binary_expression** `UTF8_TRAIL \| (dwUnicodeChar & 0x3F)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L107) **binary_expression** `dwUnicodeChar & 0x3F`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L107) **call_expression** `(BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F))`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L107) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F)))`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L107) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F))))`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L107) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F)))`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L108) **return_statement** `return false;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L110) **binary_expression** `dwUnicodeChar <= UTF8_3_MAX`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L110) **if_statement** `if (dwUnicodeChar <= UTF8_3_MAX)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **binary_expression** `(dwUnicodeChar >> 12) & 0x0F`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **binary_expression** `UTF8_1ST_OF_3 \| ((dwUnicodeChar >> 12) & 0x0F)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **binary_expression** `dwUnicodeChar >> 12`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **call_expression** `(BYTE)(UTF8_1ST_OF_3 \| ((dwUnicodeChar >> 12) & 0x0F))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_3 \| ((dwUnicodeChar >> 12) & 0x0F)))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_3 \| ((dwUnicodeChar >> 12) & 0x0F))))`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L113) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_3 \| ((dwUnicodeChar >> 12) & 0x0F)))`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L114) **return_statement** `return false;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **binary_expression** `(dwUnicodeChar >> 6) & 0x3F`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **binary_expression** `UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **binary_expression** `dwUnicodeChar >> 6`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **call_expression** `(BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F)))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F))))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L116) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F)))`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L117) **return_statement** `return false;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L119) **binary_expression** `UTF8_TRAIL \| (dwUnicodeChar & 0x3F)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L119) **binary_expression** `dwUnicodeChar & 0x3F`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L119) **call_expression** `(BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L119) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F)))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L119) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F))))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L119) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F)))`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L120) **return_statement** `return false;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **binary_expression** `(dwUnicodeChar >> 18) & 0x07`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **binary_expression** `UTF8_1ST_OF_4 \| ((dwUnicodeChar >> 18) & 0x07)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **binary_expression** `dwUnicodeChar >> 18`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **call_expression** `(BYTE)(UTF8_1ST_OF_4 \| ((dwUnicodeChar >> 18) & 0x07))`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_4 \| ((dwUnicodeChar >> 18) & 0x07)))`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_4 \| ((dwUnicodeChar >> 18) & 0x07))))`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L125) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_1ST_OF_4 \| ((dwUnicodeChar >> 18) & 0x07)))`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L126) **return_statement** `return false;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **binary_expression** `(dwUnicodeChar >> 12) & 0x3F`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **binary_expression** `UTF8_TRAIL \| ((dwUnicodeChar >> 12) & 0x3F)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **binary_expression** `dwUnicodeChar >> 12`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **call_expression** `(BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 12) & 0x3F))`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 12) & 0x3F)))`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 12) & 0x3F))))`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L128) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 12) & 0x3F)))`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L129) **return_statement** `return false;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **binary_expression** `(dwUnicodeChar >> 6) & 0x3F`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **binary_expression** `UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **binary_expression** `dwUnicodeChar >> 6`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **call_expression** `(BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F))`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F)))`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F))))`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L131) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| ((dwUnicodeChar >> 6) & 0x3F)))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L132) **return_statement** `return false;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L134) **binary_expression** `UTF8_TRAIL \| (dwUnicodeChar & 0x3F)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L134) **binary_expression** `dwUnicodeChar & 0x3F`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L134) **call_expression** `(BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F))`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L134) **call_expression** `m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F)))`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L134) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F))))`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L134) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)(UTF8_TRAIL \| (dwUnicodeChar & 0x3F)))`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L135) **return_statement** `return false;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L137) **return_statement** `return true;`


### CUTF8EncStream::WriteUTF8Hex — [L144–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L144-L167)

`bool CUTF8EncStream::WriteUTF8Hex(DWORD dwUnicodeChar)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L146) **binary_expression** `m_pOutputStream != NULL`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L146) **call_expression** `_ASSERTE(m_pOutputStream != NULL)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L149) **binary_expression** `dwUnicodeChar <= ASCII_MAX`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L149) **if_statement** `if (dwUnicodeChar <= ASCII_MAX)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L151) **call_expression** `m_pOutputStream->WriteByte((BYTE)dwUnicodeChar)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L151) **cast_expression** `(BYTE)dwUnicodeChar`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L151) **if_statement** `if (! m_pOutputStream->WriteByte((BYTE)dwUnicodeChar))`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L151) **unary_expression** `! m_pOutputStream->WriteByte((BYTE)dwUnicodeChar)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L152) **return_statement** `return false;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L154) **binary_expression** `dwUnicodeChar <= UTF8_3_MAX`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L154) **if_statement** `if (dwUnicodeChar <= UTF8_3_MAX)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L156) **assignment_expression** `nLength = sprintf_s(szHexValue, countof(szHexValue), "<string>", dwUnicodeChar)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L156) **call_expression** `countof(szHexValue)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L156) **call_expression** `sprintf_s(szHexValue, countof(szHexValue), "<string>", dwUnicodeChar)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L157) **call_expression** `m_pOutputStream->WriteBytes((const BYTE*)szHexValue, nLength)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L157) **cast_expression** `(const BYTE*)szHexValue`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L157) **if_statement** `if (! m_pOutputStream->WriteBytes((const BYTE*)szHexValue, nLength))`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L157) **unary_expression** `! m_pOutputStream->WriteBytes((const BYTE*)szHexValue, nLength)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L158) **return_statement** `return false;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L162) **assignment_expression** `nLength = sprintf_s(szHexValue, countof(szHexValue), "<string>", dwUnicodeChar)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L162) **call_expression** `countof(szHexValue)`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L162) **call_expression** `sprintf_s(szHexValue, countof(szHexValue), "<string>", dwUnicodeChar)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L163) **call_expression** `m_pOutputStream->WriteBytes((const BYTE*)szHexValue, nLength)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L163) **cast_expression** `(const BYTE*)szHexValue`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L163) **if_statement** `if (! m_pOutputStream->WriteBytes((const BYTE*)szHexValue, nLength))`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L163) **unary_expression** `! m_pOutputStream->WriteBytes((const BYTE*)szHexValue, nLength)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L164) **return_statement** `return false;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L166) **return_statement** `return true;`


### CUTF8EncStream::WriteUTF8Bin — [L173–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L173-L184)

`bool CUTF8EncStream::WriteUTF8Bin(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L175) **init_declarator** `nPosition = 0`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L176) **binary_expression** `pszString[nPosition] != _T("<string>")`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L176) **call_expression** `_T("<string>")`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L176) **while_statement** `while (pszString[nPosition] != _T("<string>"))`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L179) **binary_expression** `pszString + nPosition`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L179) **call_expression** `WriteUTF8Bin(pszString + nPosition, nCharSize)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L179) **if_statement** `if (! WriteUTF8Bin(pszString + nPosition, nCharSize))`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L179) **unary_expression** `! WriteUTF8Bin(pszString + nPosition, nCharSize)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L180) **return_statement** `return false;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L181) **assignment_expression** `nPosition += nCharSize`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L183) **return_statement** `return true;`


### CUTF8EncStream::WriteUTF8Hex — [L190–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L190-L201)

`bool CUTF8EncStream::WriteUTF8Hex(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L192) **init_declarator** `nPosition = 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L193) **binary_expression** `pszString[nPosition] != _T("<string>")`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L193) **call_expression** `_T("<string>")`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L193) **while_statement** `while (pszString[nPosition] != _T("<string>"))`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L196) **binary_expression** `pszString + nPosition`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L196) **call_expression** `WriteUTF8Hex(pszString + nPosition, nCharSize)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L196) **if_statement** `if (! WriteUTF8Hex(pszString + nPosition, nCharSize))`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L196) **unary_expression** `! WriteUTF8Hex(pszString + nPosition, nCharSize)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L197) **return_statement** `return false;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L198) **assignment_expression** `nPosition += nCharSize`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L200) **return_statement** `return true;`


### CUTF8EncStream::WriteUTF8Bin — [L208–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L208-L212)

`bool CUTF8EncStream::WriteUTF8Bin(const TCHAR* pchValue, size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L210) **call_expression** `GetUnicodeValue(pchValue, nCharSize)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L210) **init_declarator** `dwUnicodeChar = GetUnicodeValue(pchValue, nCharSize)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L211) **call_expression** `WriteUTF8Bin(dwUnicodeChar)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L211) **return_statement** `return WriteUTF8Bin(dwUnicodeChar);`


### CUTF8EncStream::WriteUTF8Hex — [L219–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L219-L223)

`bool CUTF8EncStream::WriteUTF8Hex(const TCHAR* pchValue, size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L221) **call_expression** `GetUnicodeValue(pchValue, nCharSize)`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L221) **init_declarator** `dwUnicodeChar = GetUnicodeValue(pchValue, nCharSize)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L222) **call_expression** `WriteUTF8Hex(dwUnicodeChar)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L222) **return_statement** `return WriteUTF8Hex(dwUnicodeChar);`


### Write7BitEncodedInt — [L233–252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L233-L252)

`bool Write7BitEncodedInt(size_t nValue, PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L235) **init_declarator** `nOldPosition = nPosition`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L236) **binary_expression** `nValue >= 0x80`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L236) **while_statement** `while (nValue >= 0x80)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L238) **binary_expression** `nPosition >= nBufferSize`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L238) **if_statement** `if (nPosition >= nBufferSize)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L239) **goto_statement** `goto error;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L240) **assignment_expression** `pBuffer[nPosition++] = (BYTE)(nValue \| 0x80)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L240) **binary_expression** `nValue \| 0x80`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L240) **call_expression** `(BYTE)(nValue \| 0x80)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L240) **update_expression** `nPosition++`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L241) **assignment_expression** `nValue >>= 7`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L243) **binary_expression** `nPosition < nBufferSize`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L243) **if_statement** `if (nPosition < nBufferSize)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L245) **assignment_expression** `pBuffer[nPosition++] = (BYTE)nValue`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L245) **cast_expression** `(BYTE)nValue`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L245) **update_expression** `nPosition++`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L246) **return_statement** `return true;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L250) **assignment_expression** `nPosition = nOldPosition`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L251) **return_statement** `return false;`


### Read7BitEncodedInt — [L261–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L261-L275)

`size_t Read7BitEncodedInt(PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L263) **init_declarator** `nShift = 0`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L263) **init_declarator** `nValue = 0`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L264) **for_statement** `for (;;)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L266) **binary_expression** `nPosition >= nBufferSize`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L266) **if_statement** `if (nPosition >= nBufferSize)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L267) **break_statement** `break;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L268) **init_declarator** `bTempValue = pBuffer[nPosition++]`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L268) **update_expression** `nPosition++`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L269) **assignment_expression** `nValue \|= (bTempValue & 0x7F) << (nShift & 0x1F)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L269) **binary_expression** `(bTempValue & 0x7F) << (nShift & 0x1F)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L269) **binary_expression** `bTempValue & 0x7F`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L269) **binary_expression** `nShift & 0x1F`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L270) **assignment_expression** `nShift += 7`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L271) **binary_expression** `(bTempValue & 0x80) == 0`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L271) **binary_expression** `bTempValue & 0x80`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L271) **if_statement** `if ((bTempValue & 0x80) == 0)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L272) **break_statement** `break;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L274) **return_statement** `return nValue;`


### WriteBinaryString — [L286–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L286-L315)

`bool WriteBinaryString(CUTF8EncStream& rEncStream, PCTSTR pszString, PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L288) **call_expression** `rEncStream.GetStream()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L288) **init_declarator** `* pStream = rEncStream.GetStream()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L289) **binary_expression** `pStream != NULL`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L289) **call_expression** `_ASSERTE(pStream != NULL)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L290) **binary_expression** `pStream == NULL`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L290) **if_statement** `if (pStream == NULL)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L291) **return_statement** `return false;`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L292) **call_expression** `pStream->GetFeatures()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L292) **init_declarator** `uStreamFeatures = pStream->GetFeatures()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L293) **binary_expression** `(uStreamFeatures & (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)) == (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L293) **binary_expression** `CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L293) **binary_expression** `uStreamFeatures & (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L293) **call_expression** `_ASSERTE((uStreamFeatures & (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)) == (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION))`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L294) **binary_expression** `(uStreamFeatures & (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)) != (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L294) **binary_expression** `CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L294) **binary_expression** `uStreamFeatures & (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L294) **if_statement** `if ((uStreamFeatures & (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION)) != (CStream::SF_GETLENGTH \| CStream::SF_SETPOSITION))`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L295) **return_statement** `return false;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L296) **init_declarator** `nOldPosition = nPosition`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L297) **call_expression** `rEncStream.Reset()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L298) **call_expression** `rEncStream.WriteUTF8Bin(pszString)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L299) **call_expression** `pStream->SetPosition(0, FILE_BEGIN)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L300) **call_expression** `pStream->GetLength()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L300) **init_declarator** `nLength = pStream->GetLength()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L301) **call_expression** `Write7BitEncodedInt(nLength, pBuffer, nPosition, nBufferSize)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L301) **if_statement** `if (! Write7BitEncodedInt(nLength, pBuffer, nPosition, nBufferSize))`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L301) **unary_expression** `! Write7BitEncodedInt(nLength, pBuffer, nPosition, nBufferSize)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L302) **return_statement** `return false;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L303) **binary_expression** `nBufferSize - nPosition`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L303) **binary_expression** `nBufferSize - nPosition >= nLength`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L303) **if_statement** `if (nBufferSize - nPosition >= nLength)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L305) **binary_expression** `pBuffer + nPosition`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L305) **call_expression** `pStream->ReadBytes(pBuffer + nPosition, nLength)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L305) **init_declarator** `nNumRead = pStream->ReadBytes(pBuffer + nPosition, nLength)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L306) **binary_expression** `nNumRead == nLength`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L306) **call_expression** `_ASSERTE(nNumRead == nLength)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L307) **binary_expression** `nNumRead == nLength`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L307) **if_statement** `if (nNumRead == nLength)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L309) **assignment_expression** `nPosition += nLength`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L310) **return_statement** `return true;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L313) **assignment_expression** `nPosition = nOldPosition`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L314) **return_statement** `return false;`


### WriteBinaryString — [L325–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L325-L330)

`bool WriteBinaryString(PCTSTR pszString, PBYTE pBuffer, size_t& nPosition, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L328) **init_declarator** `EncStream(&MemStream)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L329) **call_expression** `WriteBinaryString(EncStream, pszString, pBuffer, nPosition, nBufferSize)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L329) **return_statement** `return WriteBinaryString(EncStream, pszString, pBuffer, nPosition, nBufferSize);`


### UTF8DecodeChar — [L340–413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L340-L413)

`size_t UTF8DecodeChar(const BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L342) **assignment_expression** `nCharSize = MAXSIZE_T`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L343) **binary_expression** `nNumBytes == 0`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L343) **if_statement** `if (nNumBytes == 0)`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L344) **return_statement** `return 0;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L345) **init_declarator** `bValue = pBytes[0]`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L348) **binary_expression** `(bValue & UTF8_1ST_OF_4) == UTF8_1ST_OF_4`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L348) **binary_expression** `bValue & UTF8_1ST_OF_4`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L348) **if_statement** `if ((bValue & UTF8_1ST_OF_4) == UTF8_1ST_OF_4)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L350) **binary_expression** `4 > nNumBytes`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L350) **if_statement** `if (4 > nNumBytes)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L351) **return_statement** `return 0;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L352) **assignment_expression** `nNumBytesInChar = 4`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L353) **assignment_expression** `dwUnicodeChar = ((DWORD)pBytes[0] & ~UTF8_1ST_OF_4 & 0x07) << 18`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L353) **binary_expression** `((DWORD)pBytes[0] & ~UTF8_1ST_OF_4 & 0x07) << 18`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L353) **binary_expression** `(DWORD)pBytes[0] & ~UTF8_1ST_OF_4`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L353) **binary_expression** `(DWORD)pBytes[0] & ~UTF8_1ST_OF_4 & 0x07`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L353) **cast_expression** `(DWORD)pBytes[0]`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L353) **unary_expression** `~UTF8_1ST_OF_4`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L354) **assignment_expression** `dwUnicodeChar \|= ((DWORD)pBytes[1] & ~UTF8_TRAIL & 0x3F) << 12`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L354) **binary_expression** `((DWORD)pBytes[1] & ~UTF8_TRAIL & 0x3F) << 12`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L354) **binary_expression** `(DWORD)pBytes[1] & ~UTF8_TRAIL`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L354) **binary_expression** `(DWORD)pBytes[1] & ~UTF8_TRAIL & 0x3F`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L354) **cast_expression** `(DWORD)pBytes[1]`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L354) **unary_expression** `~UTF8_TRAIL`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L355) **assignment_expression** `dwUnicodeChar \|= ((DWORD)pBytes[2] & ~UTF8_TRAIL & 0x3F) << 6`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L355) **binary_expression** `((DWORD)pBytes[2] & ~UTF8_TRAIL & 0x3F) << 6`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L355) **binary_expression** `(DWORD)pBytes[2] & ~UTF8_TRAIL`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L355) **binary_expression** `(DWORD)pBytes[2] & ~UTF8_TRAIL & 0x3F`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L355) **cast_expression** `(DWORD)pBytes[2]`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L355) **unary_expression** `~UTF8_TRAIL`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L356) **assignment_expression** `dwUnicodeChar \|= (DWORD)pBytes[3] & ~UTF8_TRAIL`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L356) **binary_expression** `(DWORD)pBytes[3] & ~UTF8_TRAIL`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L356) **cast_expression** `(DWORD)pBytes[3]`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L356) **unary_expression** `~UTF8_TRAIL`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L358) **binary_expression** `(bValue & UTF8_1ST_OF_3) == UTF8_1ST_OF_3`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L358) **binary_expression** `bValue & UTF8_1ST_OF_3`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L358) **if_statement** `if ((bValue & UTF8_1ST_OF_3) == UTF8_1ST_OF_3)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L360) **binary_expression** `3 > nNumBytes`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L360) **if_statement** `if (3 > nNumBytes)`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L361) **return_statement** `return 0;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L362) **assignment_expression** `nNumBytesInChar = 3`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L363) **assignment_expression** `dwUnicodeChar = ((DWORD)pBytes[0] & ~UTF8_1ST_OF_3 & 0x0F) << 12`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L363) **binary_expression** `((DWORD)pBytes[0] & ~UTF8_1ST_OF_3 & 0x0F) << 12`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L363) **binary_expression** `(DWORD)pBytes[0] & ~UTF8_1ST_OF_3`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L363) **binary_expression** `(DWORD)pBytes[0] & ~UTF8_1ST_OF_3 & 0x0F`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L363) **cast_expression** `(DWORD)pBytes[0]`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L363) **unary_expression** `~UTF8_1ST_OF_3`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L364) **assignment_expression** `dwUnicodeChar \|= ((DWORD)pBytes[1] & ~UTF8_TRAIL & 0x3F) << 6`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L364) **binary_expression** `((DWORD)pBytes[1] & ~UTF8_TRAIL & 0x3F) << 6`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L364) **binary_expression** `(DWORD)pBytes[1] & ~UTF8_TRAIL`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L364) **binary_expression** `(DWORD)pBytes[1] & ~UTF8_TRAIL & 0x3F`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L364) **cast_expression** `(DWORD)pBytes[1]`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L364) **unary_expression** `~UTF8_TRAIL`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L365) **assignment_expression** `dwUnicodeChar \|= (DWORD)pBytes[2] & ~UTF8_TRAIL`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L365) **binary_expression** `(DWORD)pBytes[2] & ~UTF8_TRAIL`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L365) **cast_expression** `(DWORD)pBytes[2]`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L365) **unary_expression** `~UTF8_TRAIL`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L367) **binary_expression** `(bValue & UTF8_1ST_OF_2) == UTF8_1ST_OF_2`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L367) **binary_expression** `bValue & UTF8_1ST_OF_2`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L367) **if_statement** `if ((bValue & UTF8_1ST_OF_2) == UTF8_1ST_OF_2)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L369) **binary_expression** `2 > nNumBytes`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L369) **if_statement** `if (2 > nNumBytes)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L370) **return_statement** `return 0;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L371) **assignment_expression** `nNumBytesInChar = 2`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L372) **assignment_expression** `dwUnicodeChar = ((DWORD)pBytes[0] & ~UTF8_1ST_OF_2 & 0x1F) << 6`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L372) **binary_expression** `((DWORD)pBytes[0] & ~UTF8_1ST_OF_2 & 0x1F) << 6`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L372) **binary_expression** `(DWORD)pBytes[0] & ~UTF8_1ST_OF_2`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L372) **binary_expression** `(DWORD)pBytes[0] & ~UTF8_1ST_OF_2 & 0x1F`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L372) **cast_expression** `(DWORD)pBytes[0]`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L372) **unary_expression** `~UTF8_1ST_OF_2`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L373) **assignment_expression** `dwUnicodeChar \|= (DWORD)pBytes[1] & ~UTF8_TRAIL`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L373) **binary_expression** `(DWORD)pBytes[1] & ~UTF8_TRAIL`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L373) **cast_expression** `(DWORD)pBytes[1]`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L373) **unary_expression** `~UTF8_TRAIL`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L375) **binary_expression** `(bValue & NON_ASCII_CHAR) == 0`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L375) **binary_expression** `bValue & NON_ASCII_CHAR`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L375) **if_statement** `if ((bValue & NON_ASCII_CHAR) == 0)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L377) **binary_expression** `1 > nNumBytes`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L377) **if_statement** `if (1 > nNumBytes)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L378) **return_statement** `return 0;`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L379) **assignment_expression** `nNumBytesInChar = 1`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L380) **assignment_expression** `dwUnicodeChar = (DWORD)pBytes[0]`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L380) **cast_expression** `(DWORD)pBytes[0]`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L383) **return_statement** `return 0;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L384) **cast_expression** `(const WCHAR*)&dwUnicodeChar`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L384) **init_declarator** `* arrUnicodeChar = (const WCHAR*)&dwUnicodeChar`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L386) **binary_expression** `HIGH_SURROGATE_START <= arrUnicodeChar[0]`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L386) **binary_expression** `HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L386) **binary_expression** `arrUnicodeChar[0] <= HIGH_SURROGATE_END`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L386) **if_statement** `if ((HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END) && (LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END))`
- [L386–387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L386-L387) **binary_expression** `(HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END) && (LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L387) **binary_expression** `LOW_SURROGATE_START <= arrUnicodeChar[1]`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L387) **binary_expression** `LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L387) **binary_expression** `arrUnicodeChar[1] <= LOW_SURROGATE_END`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L389) **assignment_expression** `nCharSize = 2`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L390) **assignment_expression** `arrChar[0] = arrUnicodeChar[0]`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L391) **assignment_expression** `arrChar[1] = arrUnicodeChar[1]`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L395) **assignment_expression** `nCharSize = 1`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L396) **assignment_expression** `arrChar[0] = arrUnicodeChar[0]`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L397) **binary_expression** `arrUnicodeChar[1] == 0`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L397) **call_expression** `_ASSERTE(arrUnicodeChar[1] == 0)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L401) **binary_expression** `HIGH_SURROGATE_START <= arrUnicodeChar[0]`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L401) **binary_expression** `HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L401) **binary_expression** `arrUnicodeChar[0] <= HIGH_SURROGATE_END`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L401) **if_statement** `if ((HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END) && (LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END))`
- [L401–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L401-L402) **binary_expression** `(HIGH_SURROGATE_START <= arrUnicodeChar[0] && arrUnicodeChar[0] <= HIGH_SURROGATE_END) && (LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L402) **binary_expression** `LOW_SURROGATE_START <= arrUnicodeChar[1]`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L402) **binary_expression** `LOW_SURROGATE_START <= arrUnicodeChar[1] && arrUnicodeChar[1] <= LOW_SURROGATE_END`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L402) **binary_expression** `arrUnicodeChar[1] <= LOW_SURROGATE_END`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L404) **assignment_expression** `nWordsInChar = 2`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L408) **assignment_expression** `nWordsInChar = 1`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L410) **assignment_expression** `nCharSize = WideCharToMultiByte(CP_ACP, 0, arrUnicodeChar, (int)nWordsInChar, arrChar, countof(arrChar), NULL, NULL)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L410) **call_expression** `WideCharToMultiByte(CP_ACP, 0, arrUnicodeChar, (int)nWordsInChar, arrChar, countof(arrChar), NULL, NULL)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L410) **call_expression** `countof(arrChar)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L410) **cast_expression** `(int)nWordsInChar`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L412) **return_statement** `return nNumBytesInChar;`


### UTF16BeDecodeChar — [L423–431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L423-L431)

`size_t UTF16BeDecodeChar(BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L425) **binary_expression** `UTF16BeToLeChar(pBytes, nNumBytes) < 0`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L425) **call_expression** `UTF16BeToLeChar(pBytes, nNumBytes)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L425) **if_statement** `if (UTF16BeToLeChar(pBytes, nNumBytes) < 0)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L427) **assignment_expression** `nCharSize = MAXSIZE_T`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L428) **return_statement** `return 0;`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L430) **call_expression** `UTF16LeDecodeChar(pBytes, nNumBytes, arrChar, nCharSize)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L430) **return_statement** `return UTF16LeDecodeChar(pBytes, nNumBytes, arrChar, nCharSize);`


### UTF16LeDecodeChar — [L441–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L441-L461)

`size_t UTF16LeDecodeChar(const BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L443) **call_expression** `GetUnicodeCharSize(pBytes)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L443) **init_declarator** `nNumBytesInChar = GetUnicodeCharSize(pBytes)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L444) **binary_expression** `nNumBytes >= nNumBytesInChar`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L444) **if_statement** `if (nNumBytes >= nNumBytesInChar)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L447) **binary_expression** `2 * sizeof(WCHAR)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L447) **binary_expression** `nNumBytesInChar == 2 * sizeof(WCHAR)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L447) **binary_expression** `nNumBytesInChar == sizeof(WCHAR)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L447) **binary_expression** `nNumBytesInChar == sizeof(WCHAR) \|\| nNumBytesInChar == 2 * sizeof(WCHAR)`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L447) **call_expression** `_ASSERTE(nNumBytesInChar == sizeof(WCHAR) \|\| nNumBytesInChar == 2 * sizeof(WCHAR))`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L447) **sizeof_expression** `sizeof(WCHAR)`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L448) **assignment_expression** `arrChar[0] = *(const WCHAR*)pBytes`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L448) **cast_expression** `(const WCHAR*)pBytes`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L449) **binary_expression** `2 * sizeof(WCHAR)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L449) **binary_expression** `nNumBytesInChar == 2 * sizeof(WCHAR)`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L449) **if_statement** `if (nNumBytesInChar == 2 * sizeof(WCHAR))`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L449) **sizeof_expression** `sizeof(WCHAR)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L450) **assignment_expression** `arrChar[1] = *((const WCHAR*)pBytes + 1)`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L450) **binary_expression** `(const WCHAR*)pBytes + 1`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L450) **cast_expression** `(const WCHAR*)pBytes`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L451) **assignment_expression** `nCharSize = nNumBytesInChar / sizeof(WCHAR)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L451) **binary_expression** `nNumBytesInChar / sizeof(WCHAR)`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L451) **sizeof_expression** `sizeof(WCHAR)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **assignment_expression** `nCharSize = WideCharToMultiByte(CP_ACP, 0, (const WCHAR*)pBytes, (int)nNumBytesInChar, arrChar, countof(arrChar), NULL, NULL) / sizeof(WCHAR)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **binary_expression** `WideCharToMultiByte(CP_ACP, 0, (const WCHAR*)pBytes, (int)nNumBytesInChar, arrChar, countof(arrChar), NULL, NULL) / sizeof(WCHAR)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **call_expression** `WideCharToMultiByte(CP_ACP, 0, (const WCHAR*)pBytes, (int)nNumBytesInChar, arrChar, countof(arrChar), NULL, NULL)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **call_expression** `countof(arrChar)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **cast_expression** `(const WCHAR*)pBytes`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **cast_expression** `(int)nNumBytesInChar`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L453) **sizeof_expression** `sizeof(WCHAR)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L454) **binary_expression** `nCharSize == 0`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L454) **if_statement** `if (nCharSize == 0)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L455) **assignment_expression** `nNumBytesInChar = 0`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L459) **assignment_expression** `nCharSize = MAXSIZE_T`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L460) **return_statement** `return nNumBytesInChar;`


### AnsiDecodeChar — [L471–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L471-L490)

`size_t AnsiDecodeChar(const BYTE* pBytes, size_t nNumBytes, TCHAR arrChar[2], size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L473) **call_expression** `IsDBCSLeadByte(*pBytes)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L473) **conditional_expression** `IsDBCSLeadByte(*pBytes) ? 2 : 1`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L473) **init_declarator** `nNumBytesInChar = IsDBCSLeadByte(*pBytes) ? 2 : 1`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L474) **binary_expression** `nNumBytes >= (size_t)nNumBytesInChar`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L474) **cast_expression** `(size_t)nNumBytesInChar`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L474) **if_statement** `if (nNumBytes >= (size_t)nNumBytesInChar)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L477) **assignment_expression** `nCharSize = MultiByteToWideChar(CP_ACP, 0, (const CHAR*)pBytes, nNumBytesInChar, arrChar, countof(arrChar))`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L477) **call_expression** `MultiByteToWideChar(CP_ACP, 0, (const CHAR*)pBytes, nNumBytesInChar, arrChar, countof(arrChar))`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L477) **call_expression** `countof(arrChar)`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L477) **cast_expression** `(const CHAR*)pBytes`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L478) **binary_expression** `nCharSize == 0`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L478) **if_statement** `if (nCharSize == 0)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L479) **assignment_expression** `nNumBytesInChar = 0`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L481) **assignment_expression** `arrChar[0] = *(const CHAR*)pBytes`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L481) **cast_expression** `(const CHAR*)pBytes`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L482) **binary_expression** `nNumBytesInChar == 2`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L482) **if_statement** `if (nNumBytesInChar == 2)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L483) **assignment_expression** `arrChar[1] = *((const CHAR*)pBytes + 1)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L483) **binary_expression** `(const CHAR*)pBytes + 1`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L483) **cast_expression** `(const CHAR*)pBytes`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L484) **assignment_expression** `nCharSize = nNumBytesInChar`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L488) **assignment_expression** `nCharSize = MAXSIZE_T`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L489) **return_statement** `return nNumBytesInChar;`


### UTF8DecodeString — [L500–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L500-L529)

`size_t UTF8DecodeString(const BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L502) **if_statement** `if (! nBufferSize)`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L502) **unary_expression** `! nBufferSize`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L503) **return_statement** `return 0;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L505) **binary_expression** `nNumBytes == MAXSIZE_T`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L505) **if_statement** `if (nNumBytes == MAXSIZE_T)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L507) **assignment_expression** `nNumBytes = strlen((PCSTR)pBytes)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L507) **call_expression** `strlen((PCSTR)pBytes)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L507) **cast_expression** `(PCSTR)pBytes`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L508) **update_expression** `--nBufferSize`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L509) **assignment_expression** `bAddNullTerminator = true`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L512) **assignment_expression** `bAddNullTerminator = false`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L513) **init_declarator** `nBytePos = 0`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L513) **init_declarator** `nCharPos = 0`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L514) **binary_expression** `nBytePos < nNumBytes`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L514) **while_statement** `while (nBytePos < nNumBytes)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L518) **binary_expression** `nNumBytes - nBytePos`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L518) **binary_expression** `pBytes + nBytePos`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L518) **call_expression** `UTF8DecodeChar(pBytes + nBytePos, nNumBytes - nBytePos, arrChar, nCharSize)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L518) **init_declarator** `nNumBytesInChar = UTF8DecodeChar(pBytes + nBytePos, nNumBytes - nBytePos, arrChar, nCharSize)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L519) **binary_expression** `nCharPos + nCharSize`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L519) **binary_expression** `nCharPos + nCharSize > nBufferSize`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L519) **binary_expression** `nNumBytesInChar == 0`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L519) **binary_expression** `nNumBytesInChar == 0 \|\| nCharPos + nCharSize > nBufferSize`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L519) **if_statement** `if (nNumBytesInChar == 0 \|\| nCharPos + nCharSize > nBufferSize)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L520) **break_statement** `break;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L521) **assignment_expression** `nBytePos += nNumBytesInChar`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L522) **assignment_expression** `pszString[nCharPos++] = arrChar[0]`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L522) **update_expression** `nCharPos++`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L523) **binary_expression** `nCharSize > 1`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L523) **if_statement** `if (nCharSize > 1)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L524) **assignment_expression** `pszString[nCharPos++] = arrChar[1]`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L524) **update_expression** `nCharPos++`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L526) **if_statement** `if (bAddNullTerminator)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L527) **assignment_expression** `pszString[nCharPos++] = _T("<string>")`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L527) **call_expression** `_T("<string>")`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L527) **update_expression** `nCharPos++`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L528) **return_statement** `return nCharPos;`


### UTF16BeDecodeString — [L539–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L539-L544)

`size_t UTF16BeDecodeString(BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L541) **binary_expression** `UTF16BeToLeString(pBytes, nNumBytes) == 0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L541) **call_expression** `UTF16BeToLeString(pBytes, nNumBytes)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L541) **if_statement** `if (UTF16BeToLeString(pBytes, nNumBytes) == 0)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L542) **return_statement** `return 0;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L543) **call_expression** `UTF8DecodeString(pBytes, nNumBytes, pszString, nBufferSize)`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L543) **return_statement** `return UTF8DecodeString(pBytes, nNumBytes, pszString, nBufferSize);`


### UTF16LeDecodeString — [L554–566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L554-L566)

`size_t UTF16LeDecodeString(const BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L557) **binary_expression** `nNumBytes == MAXSIZE_T`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L557) **if_statement** `if (nNumBytes == MAXSIZE_T)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L558) **assignment_expression** `nNumBytes = (wcslen((const WCHAR*)pBytes) + 1) * sizeof(WCHAR)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L558) **binary_expression** `(wcslen((const WCHAR*)pBytes) + 1) * sizeof(WCHAR)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L558) **binary_expression** `wcslen((const WCHAR*)pBytes) + 1`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L558) **call_expression** `wcslen((const WCHAR*)pBytes)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L558) **cast_expression** `(const WCHAR*)pBytes`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L558) **sizeof_expression** `sizeof(WCHAR)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L559) **binary_expression** `nNumBytes > nBufferSize`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L559) **if_statement** `if (nNumBytes > nBufferSize)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L560) **assignment_expression** `nNumBytes = nBufferSize`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L561) **call_expression** `CopyMemory(pszString, pBytes, nNumBytes)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L562) **return_statement** `return nNumBytes;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **binary_expression** `nNumBytes / sizeof(WCHAR)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **call_expression** `WideCharToMultiByte(CP_ACP, 0, (const WCHAR*)pBytes, (int)(nNumBytes / sizeof(WCHAR)), pszString, (int)nBufferSize, NULL, NULL)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **cast_expression** `(const WCHAR*)pBytes`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **cast_expression** `(int)(nNumBytes / sizeof(WCHAR))`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **cast_expression** `(int)nBufferSize`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **return_statement** `return WideCharToMultiByte(CP_ACP, 0, (const WCHAR*)pBytes, (int)(nNumBytes / sizeof(WCHAR)), pszString, (int)nBufferSize, NULL, NULL);`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L564) **sizeof_expression** `sizeof(WCHAR)`


### AnsiDecodeString — [L576–588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L576-L588)

`size_t AnsiDecodeString(const BYTE* pBytes, size_t nNumBytes, PTSTR pszString, size_t nBufferSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L579) **call_expression** `MultiByteToWideChar(CP_ACP, 0, (const CHAR*)pBytes, (int)nNumBytes, pszString, (int)nBufferSize)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L579) **cast_expression** `(const CHAR*)pBytes`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L579) **cast_expression** `(int)nBufferSize`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L579) **cast_expression** `(int)nNumBytes`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L579) **return_statement** `return MultiByteToWideChar(CP_ACP, 0, (const CHAR*)pBytes, (int)nNumBytes, pszString, (int)nBufferSize);`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L581) **binary_expression** `nNumBytes == MAXSIZE_T`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L581) **if_statement** `if (nNumBytes == MAXSIZE_T)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L582) **assignment_expression** `nNumBytes = strlen((const CHAR*)pBytes) + 1`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L582) **binary_expression** `strlen((const CHAR*)pBytes) + 1`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L582) **call_expression** `strlen((const CHAR*)pBytes)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L582) **cast_expression** `(const CHAR*)pBytes`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L583) **binary_expression** `nNumBytes > nBufferSize`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L583) **if_statement** `if (nNumBytes > nBufferSize)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L584) **assignment_expression** `nNumBytes = nBufferSize`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L585) **call_expression** `CopyMemory(pszString, pBytes, nNumBytes)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L586) **return_statement** `return nNumBytes;`


### GetUTF8CharSize — [L595–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L595-L606)

`size_t GetUTF8CharSize(const BYTE* pBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L597) **init_declarator** `bValue = *pBytes`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L598) **binary_expression** `(bValue & UTF8_1ST_OF_4) == UTF8_1ST_OF_4`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L598) **binary_expression** `bValue & UTF8_1ST_OF_4`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L598) **if_statement** `if ((bValue & UTF8_1ST_OF_4) == UTF8_1ST_OF_4)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L599) **return_statement** `return 4;`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L600) **binary_expression** `(bValue & UTF8_1ST_OF_3) == UTF8_1ST_OF_3`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L600) **binary_expression** `bValue & UTF8_1ST_OF_3`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L600) **if_statement** `if ((bValue & UTF8_1ST_OF_3) == UTF8_1ST_OF_3)`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L601) **return_statement** `return 3;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L602) **binary_expression** `(bValue & UTF8_1ST_OF_2) == UTF8_1ST_OF_2`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L602) **binary_expression** `bValue & UTF8_1ST_OF_2`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L602) **if_statement** `if ((bValue & UTF8_1ST_OF_2) == UTF8_1ST_OF_2)`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L603) **return_statement** `return 2;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L605) **return_statement** `return 1;`


### IsUnicodeLeadChar — [L613–617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L613-L617)

`bool IsUnicodeLeadChar(const BYTE* pBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L615) **cast_expression** `(const WCHAR*)pBytes`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L615) **init_declarator** `chValue = *((const WCHAR*)pBytes)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L616) **binary_expression** `HIGH_SURROGATE_START <= chValue`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L616) **binary_expression** `HIGH_SURROGATE_START <= chValue && chValue <= HIGH_SURROGATE_END`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L616) **binary_expression** `chValue <= HIGH_SURROGATE_END`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L616) **return_statement** `return (HIGH_SURROGATE_START <= chValue && chValue <= HIGH_SURROGATE_END);`


### GetUnicodeCharSize — [L624–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L624-L634)

`size_t GetUnicodeCharSize(const BYTE* pBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L626) **cast_expression** `(const WCHAR*)pBytes`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L626) **init_declarator** `chValue1 = ((const WCHAR*)pBytes)[0]`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L627) **binary_expression** `HIGH_SURROGATE_START <= chValue1`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L627) **binary_expression** `HIGH_SURROGATE_START <= chValue1 && chValue1 <= HIGH_SURROGATE_END`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L627) **binary_expression** `chValue1 <= HIGH_SURROGATE_END`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L627) **if_statement** `if (HIGH_SURROGATE_START <= chValue1 && chValue1 <= HIGH_SURROGATE_END)`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L629) **cast_expression** `(const WCHAR*)pBytes`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L629) **init_declarator** `chValue2 = ((const WCHAR*)pBytes)[1]`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L630) **binary_expression** `LOW_SURROGATE_START <= chValue2`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L630) **binary_expression** `LOW_SURROGATE_START <= chValue2 && chValue2 <= LOW_SURROGATE_END`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L630) **binary_expression** `chValue2 <= LOW_SURROGATE_END`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L630) **if_statement** `if (LOW_SURROGATE_START <= chValue2 && chValue2 <= LOW_SURROGATE_END)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L631) **binary_expression** `2 * sizeof(WCHAR)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L631) **return_statement** `return (2 * sizeof(WCHAR));`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L631) **sizeof_expression** `sizeof(WCHAR)`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L633) **return_statement** `return (sizeof(WCHAR));`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L633) **sizeof_expression** `sizeof(WCHAR)`


### UTF16BeToLeChar — [L642–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L642-L661)

`size_t UTF16BeToLeChar(BYTE* pBytes, size_t nNumBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L644) **binary_expression** `nNumBytes < 1`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L644) **if_statement** `if (nNumBytes < 1)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L645) **return_statement** `return MAXSIZE_T;`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L646) **call_expression** `SWAP16(((WCHAR*)pBytes)[0])`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L646) **cast_expression** `(WCHAR*)pBytes`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L646) **init_declarator** `chValue1 = SWAP16(((WCHAR*)pBytes)[0])`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L647) **binary_expression** `LOW_SURROGATE_START <= chValue1`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L647) **binary_expression** `LOW_SURROGATE_START <= chValue1 && chValue1 <= LOW_SURROGATE_END`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L647) **binary_expression** `chValue1 <= LOW_SURROGATE_END`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L647) **if_statement** `if (LOW_SURROGATE_START <= chValue1 && chValue1 <= LOW_SURROGATE_END)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L649) **binary_expression** `nNumBytes < 2`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L649) **if_statement** `if (nNumBytes < 2)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L650) **return_statement** `return MAXSIZE_T;`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L651) **call_expression** `SWAP16(((WCHAR*)pBytes)[1])`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L651) **cast_expression** `(WCHAR*)pBytes`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L651) **init_declarator** `chValue2 = SWAP16(((WCHAR*)pBytes)[1])`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L652) **binary_expression** `HIGH_SURROGATE_START <= chValue2`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L652) **binary_expression** `HIGH_SURROGATE_START <= chValue2 && chValue2 <= HIGH_SURROGATE_END`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L652) **binary_expression** `chValue2 <= HIGH_SURROGATE_END`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L652) **if_statement** `if (HIGH_SURROGATE_START <= chValue2 && chValue2 <= HIGH_SURROGATE_END)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L654) **assignment_expression** `((WCHAR*)pBytes)[0] = chValue2`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L654) **cast_expression** `(WCHAR*)pBytes`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L655) **assignment_expression** `((WCHAR*)pBytes)[1] = chValue1`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L655) **cast_expression** `(WCHAR*)pBytes`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L656) **binary_expression** `2 * sizeof(WCHAR)`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L656) **return_statement** `return (2 * sizeof(WCHAR));`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L656) **sizeof_expression** `sizeof(WCHAR)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L659) **assignment_expression** `*(WCHAR*)pBytes = chValue1`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L659) **cast_expression** `(WCHAR*)pBytes`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L660) **return_statement** `return (sizeof(WCHAR));`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L660) **sizeof_expression** `sizeof(WCHAR)`


### UTF16BeToLeString — [L669–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L669-L680)

`size_t UTF16BeToLeString(BYTE* pBytes, size_t nNumBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L671) **init_declarator** `nBytePos = 0`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L672) **binary_expression** `nBytePos < nNumBytes`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L672) **while_statement** `while (nBytePos < nNumBytes)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L674) **binary_expression** `nNumBytes - nBytePos`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L674) **binary_expression** `pBytes + nBytePos`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L674) **call_expression** `UTF16BeToLeChar(pBytes + nBytePos, nNumBytes - nBytePos)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L674) **init_declarator** `nResult = UTF16BeToLeChar(pBytes + nBytePos, nNumBytes - nBytePos)`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L675) **binary_expression** `nResult == MAXSIZE_T`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L675) **if_statement** `if (nResult == MAXSIZE_T)`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L676) **break_statement** `break;`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L677) **assignment_expression** `nBytePos += nResult`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L679) **return_statement** `return nBytePos;`


### GetCharSizeInUTF8 — [L687–698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L687-L698)

`size_t GetCharSizeInUTF8(const TCHAR* pchValue, size_t& nCharSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L689) **call_expression** `GetUnicodeValue(pchValue, nCharSize)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L689) **init_declarator** `dwUnicodeChar = GetUnicodeValue(pchValue, nCharSize)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L690) **binary_expression** `dwUnicodeChar <= ASCII_MAX`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L690) **if_statement** `if (dwUnicodeChar <= ASCII_MAX)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L691) **return_statement** `return 1;`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L692) **binary_expression** `dwUnicodeChar <= UTF8_2_MAX`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L692) **if_statement** `if (dwUnicodeChar <= UTF8_2_MAX)`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L693) **return_statement** `return 2;`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L694) **binary_expression** `dwUnicodeChar <= UTF8_3_MAX`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L694) **if_statement** `if (dwUnicodeChar <= UTF8_3_MAX)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L695) **return_statement** `return 3;`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L697) **return_statement** `return 4;`


### GetStringSizeInUTF8 — [L704–715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L704-L715)

`size_t GetStringSizeInUTF8(PCTSTR pszString)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L706) **binary_expression** `pszString != NULL`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L706) **call_expression** `_ASSERTE(pszString != NULL)`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L707) **init_declarator** `nUTF8StringSize = 0`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L708) **while_statement** `while (*pszString)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L711) **assignment_expression** `nUTF8StringSize += GetCharSizeInUTF8(pszString, nCharSize)`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L711) **call_expression** `GetCharSizeInUTF8(pszString, nCharSize)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L712) **assignment_expression** `pszString += nCharSize`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L714) **return_statement** `return nUTF8StringSize;`


### CBaseDecoder::GetDecoder — [L721–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L721-L736)

`CBaseDecoder* CBaseDecoder::GetDecoder(TEXT_ENCODING eEncoding)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L723) **switch_statement** `switch (eEncoding)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L725) **case_statement** `case TXTENC_UTF8`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L726) **call_expression** `CUTF8Decoder::GetInstance()`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L726) **return_statement** `return &CUTF8Decoder::GetInstance();`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L727) **case_statement** `case TXTENC_UTF16LE`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L728) **call_expression** `CUTF16LeDecoder::GetInstance()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L728) **return_statement** `return &CUTF16LeDecoder::GetInstance();`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L729) **case_statement** `case TXTENC_UTF16BE`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L730) **call_expression** `CUTF16BeDecoder::GetInstance()`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L730) **return_statement** `return &CUTF16BeDecoder::GetInstance();`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L731) **case_statement** `case TXTENC_ANSI`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L732) **call_expression** `CAnsiDecoder::GetInstance()`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L732) **return_statement** `return &CAnsiDecoder::GetInstance();`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L733) **case_statement** `default`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L734) **return_statement** `return NULL;`


### CBaseDecoder::GetDecoder — [L742–750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L742-L750)

`CBaseDecoder* CBaseDecoder::GetDecoder(PCTSTR pszEncoding)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L744) **binary_expression** `_tcsicmp(pszEncoding, _T("<string>")) == 0`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L744) **call_expression** `_T("<string>")`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L744) **call_expression** `_tcsicmp(pszEncoding, _T("<string>"))`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L744) **if_statement** `if (_tcsicmp(pszEncoding, _T("<string>")) == 0)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L745) **call_expression** `CUTF8Decoder::GetInstance()`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L745) **return_statement** `return &CUTF8Decoder::GetInstance();`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L746) **binary_expression** `_tcsicmp(pszEncoding, _T("<string>")) == 0`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L746) **call_expression** `_T("<string>")`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L746) **call_expression** `_tcsicmp(pszEncoding, _T("<string>"))`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L746) **if_statement** `if (_tcsicmp(pszEncoding, _T("<string>")) == 0)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L747) **call_expression** `CUTF16LeDecoder::GetInstance()`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L747) **return_statement** `return &CUTF16LeDecoder::GetInstance();`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L749) **call_expression** `CAnsiDecoder::GetInstance()`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L749) **return_statement** `return &CAnsiDecoder::GetInstance();`


### CDecInputStream::SetInputStream — [L755–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L755-L761)

`void CDecInputStream::SetInputStream(CInputStream* pInputStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L757) **assignment_expression** `m_pInputStream = pInputStream`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L758) **assignment_expression** `m_nInputBufferPos = 0`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L759) **assignment_expression** `m_nInputBufferLength = 0`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L760) **assignment_expression** `m_bEndOfFile = false`


### CDecInputStream::FillBuffer — [L767–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L767-L784)

`size_t CDecInputStream::FillBuffer(size_t nNumBytes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L769) **binary_expression** `m_pInputStream != NULL`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L769) **call_expression** `_ASSERTE(m_pInputStream != NULL)`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L770) **binary_expression** `m_nInputBufferLength - m_nInputBufferPos`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L770) **init_declarator** `nBytesLeft = m_nInputBufferLength - m_nInputBufferPos`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L771) **binary_expression** `nBytesLeft < nNumBytes`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L771) **binary_expression** `nBytesLeft < nNumBytes && ! m_bEndOfFile`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L771) **if_statement** `if (nBytesLeft < nNumBytes && ! m_bEndOfFile)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L771) **unary_expression** `! m_bEndOfFile`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L773) **binary_expression** `m_arrInputBuffer + m_nInputBufferPos`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L773) **call_expression** `MoveMemory(m_arrInputBuffer, m_arrInputBuffer + m_nInputBufferPos, nBytesLeft)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L774) **assignment_expression** `m_nInputBufferPos = 0`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L775) **binary_expression** `sizeof(m_arrInputBuffer) - nBytesLeft`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L775) **init_declarator** `nFreeSize = sizeof(m_arrInputBuffer) - nBytesLeft`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L775) **sizeof_expression** `sizeof(m_arrInputBuffer)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L776) **binary_expression** `m_arrInputBuffer + nBytesLeft`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L776) **call_expression** `m_pInputStream->ReadBytes(m_arrInputBuffer + nBytesLeft, nFreeSize)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L776) **init_declarator** `nBytesRead = m_pInputStream->ReadBytes(m_arrInputBuffer + nBytesLeft, nFreeSize)`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L777) **binary_expression** `nBytesRead == MAXSIZE_T`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L777) **if_statement** `if (nBytesRead == MAXSIZE_T)`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L778) **return_statement** `return MAXSIZE_T;`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L779) **assignment_expression** `m_nInputBufferLength = nBytesLeft + nBytesRead`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L779) **binary_expression** `nBytesLeft + nBytesRead`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L780) **assignment_expression** `m_bEndOfFile = nBytesRead < nFreeSize`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L780) **binary_expression** `nBytesRead < nFreeSize`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L781) **assignment_expression** `nBytesLeft = m_nInputBufferLength`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L783) **return_statement** `return nBytesLeft;`


### CDecInputStream::ReadChar — [L790–808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L790-L808)

`size_t CDecInputStream::ReadChar(TCHAR arrChar[2])`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L797) **call_expression** `FillBuffer(4)`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L797) **init_declarator** `nBytesLeft = FillBuffer(4)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L798) **binary_expression** `nBytesLeft == 0`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L798) **binary_expression** `nBytesLeft == 0 \|\| nBytesLeft == MAXSIZE_T`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L798) **binary_expression** `nBytesLeft == MAXSIZE_T`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L798) **if_statement** `if (nBytesLeft == 0 \|\| nBytesLeft == MAXSIZE_T)`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L799) **return_statement** `return nBytesLeft;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L801) **binary_expression** `m_pDecoder != NULL`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L801) **call_expression** `_ASSERTE(m_pDecoder != NULL)`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L802) **assignment_expression** `nNumBytesInChar = m_pDecoder->DecodeChar(m_arrInputBuffer + m_nInputBufferPos, nBytesLeft, arrChar, nCharSize)`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L802) **binary_expression** `m_arrInputBuffer + m_nInputBufferPos`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L802) **call_expression** `m_pDecoder->DecodeChar(m_arrInputBuffer + m_nInputBufferPos, nBytesLeft, arrChar, nCharSize)`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L803) **binary_expression** `nCharSize > 0`
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L803) **if_statement** `if (nCharSize > 0)`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L804) **assignment_expression** `m_nInputBufferPos += nNumBytesInChar`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L806) **update_expression** `++m_nInputBufferPos`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L807) **return_statement** `return nCharSize;`


### CDecInputStream::ReadPreamble — [L814–844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L814-L844)

`bool CDecInputStream::ReadPreamble(TEXT_ENCODING& eEncoding)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L818) **call_expression** `FillBuffer(4)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L818) **init_declarator** `nBytesLeft = FillBuffer(4)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L819) **binary_expression** `nBytesLeft == 0`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L819) **binary_expression** `nBytesLeft == 0 \|\| nBytesLeft == MAXSIZE_T`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L819) **binary_expression** `nBytesLeft == MAXSIZE_T`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L819) **if_statement** `if (nBytesLeft == 0 \|\| nBytesLeft == MAXSIZE_T)`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L820) **return_statement** `return false;`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L821) **binary_expression** `m_arrInputBuffer + m_nInputBufferPos`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L821) **init_declarator** `pBytes = m_arrInputBuffer + m_nInputBufferPos`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L822) **binary_expression** `nBytesLeft >= sizeof(g_arrUTF16LEPreamble)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L822) **if_statement** `if (nBytesLeft >= sizeof(g_arrUTF16LEPreamble) && memcmp(pBytes, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble)) == 0)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L822) **sizeof_expression** `sizeof(g_arrUTF16LEPreamble)`
- [L822–823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L822-L823) **binary_expression** `nBytesLeft >= sizeof(g_arrUTF16LEPreamble) && memcmp(pBytes, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble)) == 0`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L823) **binary_expression** `memcmp(pBytes, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble)) == 0`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L823) **call_expression** `memcmp(pBytes, g_arrUTF16LEPreamble, sizeof(g_arrUTF16LEPreamble))`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L823) **sizeof_expression** `sizeof(g_arrUTF16LEPreamble)`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L825) **assignment_expression** `eEncoding = TXTENC_UTF16LE`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L826) **assignment_expression** `m_nInputBufferPos += sizeof(g_arrUTF16LEPreamble)`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L826) **sizeof_expression** `sizeof(g_arrUTF16LEPreamble)`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L827) **return_statement** `return true;`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L829) **binary_expression** `nBytesLeft >= sizeof(g_arrUTF16BEPreamble)`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L829) **if_statement** `if (nBytesLeft >= sizeof(g_arrUTF16BEPreamble) && memcmp(pBytes, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble)) == 0)`
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L829) **sizeof_expression** `sizeof(g_arrUTF16BEPreamble)`
- [L829–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L829-L830) **binary_expression** `nBytesLeft >= sizeof(g_arrUTF16BEPreamble) && memcmp(pBytes, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble)) == 0`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L830) **binary_expression** `memcmp(pBytes, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble)) == 0`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L830) **call_expression** `memcmp(pBytes, g_arrUTF16BEPreamble, sizeof(g_arrUTF16BEPreamble))`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L830) **sizeof_expression** `sizeof(g_arrUTF16BEPreamble)`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L832) **assignment_expression** `eEncoding = TXTENC_UTF16BE`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L833) **assignment_expression** `m_nInputBufferPos += sizeof(g_arrUTF16BEPreamble)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L833) **sizeof_expression** `sizeof(g_arrUTF16BEPreamble)`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L834) **return_statement** `return true;`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L836) **binary_expression** `nBytesLeft >= sizeof(g_arrUTF8Preamble)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L836) **if_statement** `if (nBytesLeft >= sizeof(g_arrUTF8Preamble) && memcmp(pBytes, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble)) == 0)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L836) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L836–837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L836-L837) **binary_expression** `nBytesLeft >= sizeof(g_arrUTF8Preamble) && memcmp(pBytes, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble)) == 0`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L837) **binary_expression** `memcmp(pBytes, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble)) == 0`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L837) **call_expression** `memcmp(pBytes, g_arrUTF8Preamble, sizeof(g_arrUTF8Preamble))`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L837) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L839) **assignment_expression** `eEncoding = TXTENC_UTF8`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L840) **assignment_expression** `m_nInputBufferPos += sizeof(g_arrUTF8Preamble)`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L840) **sizeof_expression** `sizeof(g_arrUTF8Preamble)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L841) **return_statement** `return true;`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L843) **return_statement** `return false;`


### CStrInputStream::ReadChar — [L850–872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L850-L872)

`size_t CStrInputStream::ReadChar(TCHAR arrChar[2])`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L852) **binary_expression** `m_pStrStream != NULL`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/Encoding.cpp#L852) **call_expression** `_ASSERTE(m_pStrStream != NULL)`
