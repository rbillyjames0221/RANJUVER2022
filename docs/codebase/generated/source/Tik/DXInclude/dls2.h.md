# RanSource/Tik/DXInclude/dls2.h

Source: [RanSource/Tik/DXInclude/dls2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h)

- Encoding: `utf-8-sig`; lines: 130
- Parsed function definitions: 0; syntax errors: 0
- Project membership: not explicitly resolved from project XML
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L15-L16) **preproc_def** `#define _INC_DLS2`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L21-L22) **preproc_def** `#define FOURCC_RGN2 mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L22-L23) **preproc_def** `#define FOURCC_LAR2 mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L23-L24) **preproc_def** `#define FOURCC_ART2 mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L24-L25) **preproc_def** `#define FOURCC_CDL mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L25-L26) **preproc_def** `#define FOURCC_DLID mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L33-L34) **preproc_def** `#define CONN_SRC_POLYPRESSURE 0x0007 /* Polyphonic Pressure */`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L34-L35) **preproc_def** `#define CONN_SRC_CHANNELPRESSURE 0x0008 /* Channel Pressure */`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L35-L36) **preproc_def** `#define CONN_SRC_VIBRATO 0x0009 /* Vibrato LFO */`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L36-L37) **preproc_def** `#define CONN_SRC_MONOPRESSURE 0x000a /* MIDI Mono pressure */`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L40-L41) **preproc_def** `#define CONN_SRC_CC91 0x00db /* Reverb Send */`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L41-L42) **preproc_def** `#define CONN_SRC_CC93 0x00dd /* Chorus Send */`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L45-L46) **preproc_def** `#define CONN_DST_GAIN 0x0001 /* Same as CONN_DST_ ATTENUATION, but more appropriate terminology. */`
- [L46–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L46-L47) **preproc_def** `#define CONN_DST_KEYNUMBER 0x0005 /* Key Number Generator */`
- [L49–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L49-L50) **preproc_def** `#define CONN_DST_LEFT 0x0010 /* Left Channel Send */`
- [L50–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L50-L51) **preproc_def** `#define CONN_DST_RIGHT 0x0011 /* Right Channel Send */`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L51-L52) **preproc_def** `#define CONN_DST_CENTER 0x0012 /* Center Channel Send */`
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L52-L53) **preproc_def** `#define CONN_DST_LEFTREAR 0x0013 /* Left Rear Channel Send */`
- [L53–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L53-L54) **preproc_def** `#define CONN_DST_RIGHTREAR 0x0014 /* Right Rear Channel Send */`
- [L54–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L54-L55) **preproc_def** `#define CONN_DST_LFE_CHANNEL 0x0015 /* LFE Channel Send */`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L55-L56) **preproc_def** `#define CONN_DST_CHORUS 0x0080 /* Chorus Send */`
- [L56–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L56-L57) **preproc_def** `#define CONN_DST_REVERB 0x0081 /* Reverb Send */`
- [L59–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L59-L60) **preproc_def** `#define CONN_DST_VIB_FREQUENCY 0x0114 /* Vibrato Frequency */`
- [L60–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L60-L61) **preproc_def** `#define CONN_DST_VIB_STARTDELAY 0x0115 /* Vibrato Start Delay */`
- [L63–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L63-L64) **preproc_def** `#define CONN_DST_EG1_DELAYTIME 0x020B /* EG1 Delay Time */`
- [L64–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L64-L65) **preproc_def** `#define CONN_DST_EG1_HOLDTIME 0x020C /* EG1 Hold Time */`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L65-L66) **preproc_def** `#define CONN_DST_EG1_SHUTDOWNTIME 0x020D /* EG1 Shutdown Time */`
- [L69–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L69-L70) **preproc_def** `#define CONN_DST_EG2_DELAYTIME 0x030F /* EG2 Delay Time */`
- [L70–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L70-L71) **preproc_def** `#define CONN_DST_EG2_HOLDTIME 0x0310 /* EG2 Hold Time */`
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L74-L75) **preproc_def** `#define CONN_DST_FILTER_CUTOFF 0x0500 /* Filter Cutoff Frequency */`
- [L75–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L75-L76) **preproc_def** `#define CONN_DST_FILTER_Q 0x0501 /* Filter Resonance */`
- [L79–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L79-L80) **preproc_def** `#define CONN_TRN_CONVEX 0x0002 /* Convex Transform */`
- [L80–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L80-L81) **preproc_def** `#define CONN_TRN_SWITCH 0x0003 /* Switch Transform */`
- [L84–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L84-L85) **preproc_def** `#define DLS_CDL_AND 0x0001 /* X = X & Y */`
- [L85–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L85-L86) **preproc_def** `#define DLS_CDL_OR 0x0002 /* X = X \| Y */`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L86-L87) **preproc_def** `#define DLS_CDL_XOR 0x0003 /* X = X ^ Y */`
- [L87–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L87-L88) **preproc_def** `#define DLS_CDL_ADD 0x0004 /* X = X + Y */`
- [L88–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L88-L89) **preproc_def** `#define DLS_CDL_SUBTRACT 0x0005 /* X = X - Y */`
- [L89–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L89-L90) **preproc_def** `#define DLS_CDL_MULTIPLY 0x0006 /* X = X * Y */`
- [L90–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L90-L91) **preproc_def** `#define DLS_CDL_DIVIDE 0x0007 /* X = X / Y */`
- [L91–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L91-L92) **preproc_def** `#define DLS_CDL_LOGICAL_AND 0x0008 /* X = X && Y */`
- [L92–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L92-L93) **preproc_def** `#define DLS_CDL_LOGICAL_OR 0x0009 /* X = X \|\| Y */`
- [L93–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L93-L94) **preproc_def** `#define DLS_CDL_LT 0x000A /* X = (X < Y) */`
- [L94–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L94-L95) **preproc_def** `#define DLS_CDL_LE 0x000B /* X = (X <= Y) */`
- [L95–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L95-L96) **preproc_def** `#define DLS_CDL_GT 0x000C /* X = (X > Y) */`
- [L96–97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L96-L97) **preproc_def** `#define DLS_CDL_GE 0x000D /* X = (X >= Y) */`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L97-L98) **preproc_def** `#define DLS_CDL_EQ 0x000E /* X = (X == Y) */`
- [L98–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L98-L99) **preproc_def** `#define DLS_CDL_NOT 0x000F /* X = !X */`
- [L99–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L99-L100) **preproc_def** `#define DLS_CDL_CONST 0x0010 /* 32-bit constant */`
- [L100–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L100-L101) **preproc_def** `#define DLS_CDL_QUERY 0x0011 /* 32-bit value returned from query */`
- [L101–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L101-L102) **preproc_def** `#define DLS_CDL_QUERYSUPPORTED 0x0012 /* Test to see if query is supported by synth */`
- [L107–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L107-L108) **preproc_def** `#define WLOOP_TYPE_RELEASE 1`
- [L113–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L113-L114) **preproc_def** `#define F_WAVELINK_MULTICHANNEL 0x0002`

## Conditional compilation and directives
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L14) `#ifndef _INC_DLS2`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L15) `#define _INC_DLS2`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L21) `#define FOURCC_RGN2 mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L22) `#define FOURCC_LAR2 mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L23) `#define FOURCC_ART2 mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L24) `#define FOURCC_CDL mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L25) `#define FOURCC_DLID mmioFOURCC("<string>","<string>","<string>","<string>")`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L33) `#define CONN_SRC_POLYPRESSURE 0x0007`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L34) `#define CONN_SRC_CHANNELPRESSURE 0x0008`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L35) `#define CONN_SRC_VIBRATO 0x0009`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L36) `#define CONN_SRC_MONOPRESSURE 0x000a`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L40) `#define CONN_SRC_CC91 0x00db`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L41) `#define CONN_SRC_CC93 0x00dd`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L45) `#define CONN_DST_GAIN 0x0001`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L46) `#define CONN_DST_KEYNUMBER 0x0005`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L49) `#define CONN_DST_LEFT 0x0010`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L50) `#define CONN_DST_RIGHT 0x0011`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L51) `#define CONN_DST_CENTER 0x0012`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L52) `#define CONN_DST_LEFTREAR 0x0013`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L53) `#define CONN_DST_RIGHTREAR 0x0014`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L54) `#define CONN_DST_LFE_CHANNEL 0x0015`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L55) `#define CONN_DST_CHORUS 0x0080`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L56) `#define CONN_DST_REVERB 0x0081`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L59) `#define CONN_DST_VIB_FREQUENCY 0x0114`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L60) `#define CONN_DST_VIB_STARTDELAY 0x0115`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L63) `#define CONN_DST_EG1_DELAYTIME 0x020B`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L64) `#define CONN_DST_EG1_HOLDTIME 0x020C`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L65) `#define CONN_DST_EG1_SHUTDOWNTIME 0x020D`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L69) `#define CONN_DST_EG2_DELAYTIME 0x030F`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L70) `#define CONN_DST_EG2_HOLDTIME 0x0310`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L74) `#define CONN_DST_FILTER_CUTOFF 0x0500`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L75) `#define CONN_DST_FILTER_Q 0x0501`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L79) `#define CONN_TRN_CONVEX 0x0002`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L80) `#define CONN_TRN_SWITCH 0x0003`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L84) `#define DLS_CDL_AND 0x0001`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L85) `#define DLS_CDL_OR 0x0002`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L86) `#define DLS_CDL_XOR 0x0003`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L87) `#define DLS_CDL_ADD 0x0004`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L88) `#define DLS_CDL_SUBTRACT 0x0005`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L89) `#define DLS_CDL_MULTIPLY 0x0006`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L90) `#define DLS_CDL_DIVIDE 0x0007`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L91) `#define DLS_CDL_LOGICAL_AND 0x0008`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L92) `#define DLS_CDL_LOGICAL_OR 0x0009`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L93) `#define DLS_CDL_LT 0x000A`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L94) `#define DLS_CDL_LE 0x000B`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L95) `#define DLS_CDL_GT 0x000C`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L96) `#define DLS_CDL_GE 0x000D`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L97) `#define DLS_CDL_EQ 0x000E`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L98) `#define DLS_CDL_NOT 0x000F`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L99) `#define DLS_CDL_CONST 0x0010`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L100) `#define DLS_CDL_QUERY 0x0011`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L101) `#define DLS_CDL_QUERYSUPPORTED 0x0012`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L107) `#define WLOOP_TYPE_RELEASE 1`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L113) `#define F_WAVELINK_MULTICHANNEL 0x0002`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L130) `#endif`

## Global, member initializer and inline expression evidence
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L120) **call_expression** `DEFINE_GUID(DLSID_GMInHardware, 0x178f2f24, 0xc364, 0x11d1, 0xa7, 0x60, 0x00, 0x00, 0xf8, 0x75, 0xac, 0x12)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L121) **call_expression** `DEFINE_GUID(DLSID_GSInHardware, 0x178f2f25, 0xc364, 0x11d1, 0xa7, 0x60, 0x00, 0x00, 0xf8, 0x75, 0xac, 0x12)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L122) **call_expression** `DEFINE_GUID(DLSID_XGInHardware, 0x178f2f26, 0xc364, 0x11d1, 0xa7, 0x60, 0x00, 0x00, 0xf8, 0x75, 0xac, 0x12)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L123) **call_expression** `DEFINE_GUID(DLSID_SupportsDLS1, 0x178f2f27, 0xc364, 0x11d1, 0xa7, 0x60, 0x00, 0x00, 0xf8, 0x75, 0xac, 0x12)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L124) **call_expression** `DEFINE_GUID(DLSID_SupportsDLS2, 0xf14599e5, 0x4689, 0x11d2, 0xaf, 0xa6, 0x0, 0xaa, 0x0, 0x24, 0xd8, 0xb6)`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L125) **call_expression** `DEFINE_GUID(DLSID_SampleMemorySize, 0x178f2f28, 0xc364, 0x11d1, 0xa7, 0x60, 0x00, 0x00, 0xf8, 0x75, 0xac, 0x12)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L126) **call_expression** `DEFINE_GUID(DLSID_ManufacturersID, 0xb03e1181, 0x8095, 0x11d2, 0xa1, 0xef, 0x0, 0x60, 0x8, 0x33, 0xdb, 0xd8)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L127) **call_expression** `DEFINE_GUID(DLSID_ProductID, 0xb03e1182, 0x8095, 0x11d2, 0xa1, 0xef, 0x0, 0x60, 0x8, 0x33, 0xdb, 0xd8)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L128) **call_expression** `DEFINE_GUID(DLSID_SamplePlaybackRate, 0x2a91f713, 0xa4bf, 0x11d2, 0xbb, 0xdf, 0x0, 0x60, 0x8, 0x33, 0xdb, 0xd8)`

## Call-name cross-reference candidates
- [`DEFINE_GUID`](../../../symbols/8c.md#sym-8cf309a10b07b2c5dea50178f38010ad4ef17606): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L120), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L122), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L123), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L124), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L126), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L127), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/DXInclude/dls2.h#L128)
