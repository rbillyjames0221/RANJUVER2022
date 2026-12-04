# RanSource/Tik/Include/vorbis/vorbisenc.h

Source: [RanSource/Tik/Include/vorbis/vorbisenc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h)

- Encoding: `utf-8-sig`; lines: 93
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L25) `codec.h` — relative-exact: [RanSource/Tik/Include/vorbis/codec.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/codec.h)

## Types, fields, declarations, enumerators and macros
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L19-L20) **preproc_def** `#define _OV_ENC_H_`
- [L28–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L28-L34) **declaration** `extern int vorbis_encode_init(vorbis_info *vi, long channels, long rate, long max_bitrate, long nominal_bitrate, long min_bitrate);`
- [L36–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L36-L42) **declaration** `extern int vorbis_encode_setup_managed(vorbis_info *vi, long channels, long rate, long max_bitrate, long nominal_bitrate, long min_bitrate);`
- [L44–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L44-L49) **declaration** `extern int vorbis_encode_setup_vbr(vorbis_info *vi, long channels, long rate, float /* quality level from 0. (lo) to 1. (hi) */ );`
- [L51–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L51-L56) **declaration** `extern int vorbis_encode_init_vbr(vorbis_info *vi, long channels, long rate, float base_quality /* quality level from 0. (lo) to 1. (hi) */ );`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L58) **declaration** `extern int vorbis_encode_setup_init(vorbis_info *vi);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L60) **declaration** `extern int vorbis_encode_ctl(vorbis_info *vi,int number,void *arg);`
- [L62–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L62-L63) **preproc_def** `#define OV_ECTL_RATEMANAGE_GET 0x10`
- [L64–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L64-L65) **preproc_def** `#define OV_ECTL_RATEMANAGE_SET 0x11`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L65-L66) **preproc_def** `#define OV_ECTL_RATEMANAGE_AVG 0x12`
- [L66–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L66-L67) **preproc_def** `#define OV_ECTL_RATEMANAGE_HARD 0x13`
- [L68–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L68-L69) **preproc_def** `#define OV_ECTL_LOWPASS_GET 0x20`
- [L69–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L69-L70) **preproc_def** `#define OV_ECTL_LOWPASS_SET 0x21`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L71-L72) **preproc_def** `#define OV_ECTL_IBLOCK_GET 0x30`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L72-L73) **preproc_def** `#define OV_ECTL_IBLOCK_SET 0x31`
- [L74–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L74-L85) **struct_specifier** `ovectl_ratemanage_arg`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L75) **field_declaration** `int management_active;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L77) **field_declaration** `long bitrate_hard_min;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L78) **field_declaration** `long bitrate_hard_max;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L79) **field_declaration** `double bitrate_hard_window;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L81) **field_declaration** `long bitrate_av_lo;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L82) **field_declaration** `long bitrate_av_hi;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L83) **field_declaration** `double bitrate_av_window;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L84) **field_declaration** `double bitrate_av_window_center;`

## Conditional compilation and directives
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L18) `#ifndef _OV_ENC_H_`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L19) `#define _OV_ENC_H_`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L21) `#ifdef __cplusplus`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L24) `#endif`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L62) `#define OV_ECTL_RATEMANAGE_GET 0x10`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L64) `#define OV_ECTL_RATEMANAGE_SET 0x11`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L65) `#define OV_ECTL_RATEMANAGE_AVG 0x12`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L66) `#define OV_ECTL_RATEMANAGE_HARD 0x13`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L68) `#define OV_ECTL_LOWPASS_GET 0x20`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L69) `#define OV_ECTL_LOWPASS_SET 0x21`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L71) `#define OV_ECTL_IBLOCK_GET 0x30`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L72) `#define OV_ECTL_IBLOCK_SET 0x31`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L87) `#ifdef __cplusplus`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L89) `#endif`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L91) `#endif`

## Lexical fallback (review macro or parser coverage)
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L28) `extern int vorbis_encode_init(vorbis_info *vi,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L36) `extern int vorbis_encode_setup_managed(vorbis_info *vi,`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L44) `extern int vorbis_encode_setup_vbr(vorbis_info *vi,`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L51) `extern int vorbis_encode_init_vbr(vorbis_info *vi,`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L58) `extern int vorbis_encode_setup_init(vorbis_info *vi);`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Include/vorbis/vorbisenc.h#L60) `extern int vorbis_encode_ctl(vorbis_info *vi,int number,void *arg);`
