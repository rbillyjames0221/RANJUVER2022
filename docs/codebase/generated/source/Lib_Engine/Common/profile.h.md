# RanSource/Lib_Engine/Common/profile.h

Source: [RanSource/Lib_Engine/Common/profile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h)

- Encoding: `utf-8-sig`; lines: 172
- Parsed function definitions: 2; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L7–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L7-L81) **class_specifier** `CPROFILE`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L10) **enumerator** `NUM_PROFILE_SAMPLES = 90`
- [L12–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L12-L35) **struct_specifier** `PROFILESAMPLE`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L14) **field_declaration** `char szName[256];`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L16) **field_declaration** `bool bValid;`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L17) **field_declaration** `unsigned int iProfileInstances;`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L18) **field_declaration** `int iOpenProfiles;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L19) **field_declaration** `unsigned long fStartTime;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L20) **field_declaration** `unsigned long fAccumulator;`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L21) **field_declaration** `unsigned long fChildrenSampleTime;`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L22) **field_declaration** `unsigned int iNumParents;`
- [L37–54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L37-L54) **struct_specifier** `PROFILESAMLEHISTORY`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L39) **field_declaration** `char szName[256];`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L41) **field_declaration** `bool bValid;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L42) **field_declaration** `float fAve;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L43) **field_declaration** `float fMin;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L44) **field_declaration** `float fMax;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L57) **field_declaration** `PROFILESAMPLE m_samples[NUM_PROFILE_SAMPLES];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L58) **field_declaration** `PROFILESAMLEHISTORY m_history[NUM_PROFILE_SAMPLES];`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L60) **field_declaration** `unsigned long m_startProfile;`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L61) **field_declaration** `unsigned long m_endProfile;`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L64) **field_declaration** `void StoreInHistory ( char* name, float percent );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L65) **field_declaration** `void GetFromHistory ( char* name, float* ave, float* min, float* max );`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L68) **declaration** `CPROFILE ();`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L69) **declaration** `~CPROFILE ();`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L72) **field_declaration** `void Init ();`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L73) **field_declaration** `void Begin ( char* name );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L74) **field_declaration** `void End ( char* name );`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L76) **field_declaration** `void BlockStart ();`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L77) **field_declaration** `void BlockEnd ();`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L78) **field_declaration** `void DumpOutputToView ( int _OUTCHANNEL );`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L79) **field_declaration** `void DumpOutputToFile ();`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L80) **field_declaration** `void DumpOutputToNon ();`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L83) **declaration** `extern CPROFILE g_profile_1;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L84) **declaration** `extern CPROFILE g_profile_2;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L85) **declaration** `extern BOOL g_bProfile;`
- [L88–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L88-L89) **preproc_def** `#define PROFILE_ON`
- [L91–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L91-L92) **preproc_function_def** `#define PROFILE_INIT() g_profile_1.Init()`
- [L93–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L93-L94) **preproc_function_def** `#define PROFILE_INIT() ((void)0)`
- [L97–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L97-L98) **preproc_function_def** `#define PROFILE_BEGIN(a) { g_bProfile ? g_profile_1.Begin(#a) : (void)0; }`
- [L99–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L99-L100) **preproc_function_def** `#define PROFILE_BEGIN(a) ((void)0)`
- [L103–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L103-L104) **preproc_function_def** `#define PROFILE_END(a) { g_bProfile ? g_profile_1.End(#a) : (void)0; }`
- [L105–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L105-L106) **preproc_function_def** `#define PROFILE_END(a) ((void)0)`
- [L109–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L109-L110) **preproc_function_def** `#define PROFILE_DUMPOUTPUT() { g_bProfile ? g_profile_1.DumpOutputToView(2) : (void)0; }`
- [L111–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L111-L112) **preproc_function_def** `#define PROFILE_DUMPOUTPUT() ((void)0)`
- [L115–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L115-L116) **preproc_function_def** `#define PROFILE_DUMPOUTPUT_FILE() { g_bProfile ? g_profile_1.DumpOutputToFile() : (void)0; }`
- [L117–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L117-L118) **preproc_function_def** `#define PROFILE_DUMPOUTPUT_FILE() ((void)0)`
- [L121–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L121-L122) **preproc_function_def** `#define PROFILE_BLOCKSTART() { g_bProfile ? g_profile_1.BlockStart() : (void)0; }`
- [L123–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L123-L124) **preproc_function_def** `#define PROFILE_BLOCKSTART() ((void)0)`
- [L127–128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L127-L128) **preproc_function_def** `#define PROFILE_BLOCKEND() { g_bProfile ? g_profile_1.BlockEnd() : (void)0; }`
- [L129–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L129-L130) **preproc_function_def** `#define PROFILE_BLOCKEND() ((void)0)`
- [L133–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L133-L134) **preproc_function_def** `#define PROFILE_INIT2() g_profile_2.Init()`
- [L135–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L135-L136) **preproc_function_def** `#define PROFILE_INIT2() ((void)0)`
- [L139–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L139-L140) **preproc_function_def** `#define PROFILE_BEGIN2(a) { g_bProfile ? g_profile_2.Begin(#a) : (void)0; }`
- [L141–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L141-L142) **preproc_function_def** `#define PROFILE_BEGIN2(a) ((void)0)`
- [L145–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L145-L146) **preproc_function_def** `#define PROFILE_END2(a) { g_bProfile ? g_profile_2.End(#a) : (void)0; }`
- [L147–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L147-L148) **preproc_function_def** `#define PROFILE_END2(a) ((void)0)`
- [L151–152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L151-L152) **preproc_function_def** `#define PROFILE_DUMPOUTPUT2() { g_bProfile ? g_profile_2.DumpOutputToView(3) : (void)0; }`
- [L153–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L153-L154) **preproc_function_def** `#define PROFILE_DUMPOUTPUT2() ((void)0)`
- [L157–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L157-L158) **preproc_function_def** `#define PROFILE_DUMPOUTPUT_FILE2() { g_bProfile ? g_profile_2.DumpOutputToFile() : (void)0; }`
- [L159–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L159-L160) **preproc_function_def** `#define PROFILE_DUMPOUTPUT_FILE2() ((void)0)`
- [L163–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L163-L164) **preproc_function_def** `#define PROFILE_BLOCKSTART2() { g_bProfile ? g_profile_2.BlockStart() : (void)0; }`
- [L165–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L165-L166) **preproc_function_def** `#define PROFILE_BLOCKSTART2() ((void)0)`
- [L169–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L169-L170) **preproc_function_def** `#define PROFILE_BLOCKEND2() { g_bProfile ? g_profile_2.BlockEnd() : (void)0; }`
- [L171–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L171-L172) **preproc_function_def** `#define PROFILE_BLOCKEND2() ((void)0)`

## Conditional compilation and directives
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L88) `#define PROFILE_ON`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L90) `#if defined(PROFILE_ON)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L91) `#define PROFILE_INIT() g_profile_1.Init()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L92) `#else`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L93) `#define PROFILE_INIT() ((void)0)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L94) `#endif`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L96) `#if defined(PROFILE_ON)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L97) `#define PROFILE_BEGIN(a) { g_bProfile ? g_profile_1.Begin(#a) : (void)0; }`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L98) `#else`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L99) `#define PROFILE_BEGIN(a) ((void)0)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L100) `#endif`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L102) `#if defined(PROFILE_ON)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L103) `#define PROFILE_END(a) { g_bProfile ? g_profile_1.End(#a) : (void)0; }`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L104) `#else`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L105) `#define PROFILE_END(a) ((void)0)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L106) `#endif`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L108) `#if defined(PROFILE_ON)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L109) `#define PROFILE_DUMPOUTPUT() { g_bProfile ? g_profile_1.DumpOutputToView(2) : (void)0; }`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L110) `#else`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L111) `#define PROFILE_DUMPOUTPUT() ((void)0)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L112) `#endif`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L114) `#if defined(PROFILE_ON)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L115) `#define PROFILE_DUMPOUTPUT_FILE() { g_bProfile ? g_profile_1.DumpOutputToFile() : (void)0; }`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L116) `#else`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L117) `#define PROFILE_DUMPOUTPUT_FILE() ((void)0)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L118) `#endif`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L120) `#if defined(PROFILE_ON)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L121) `#define PROFILE_BLOCKSTART() { g_bProfile ? g_profile_1.BlockStart() : (void)0; }`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L122) `#else`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L123) `#define PROFILE_BLOCKSTART() ((void)0)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L124) `#endif`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L126) `#if defined(PROFILE_ON)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L127) `#define PROFILE_BLOCKEND() { g_bProfile ? g_profile_1.BlockEnd() : (void)0; }`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L128) `#else`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L129) `#define PROFILE_BLOCKEND() ((void)0)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L130) `#endif`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L132) `#if defined(PROFILE_ON)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L133) `#define PROFILE_INIT2() g_profile_2.Init()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L134) `#else`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L135) `#define PROFILE_INIT2() ((void)0)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L136) `#endif`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L138) `#if defined(PROFILE_ON)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L139) `#define PROFILE_BEGIN2(a) { g_bProfile ? g_profile_2.Begin(#a) : (void)0; }`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L140) `#else`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L141) `#define PROFILE_BEGIN2(a) ((void)0)`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L142) `#endif`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L144) `#if defined(PROFILE_ON)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L145) `#define PROFILE_END2(a) { g_bProfile ? g_profile_2.End(#a) : (void)0; }`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L146) `#else`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L147) `#define PROFILE_END2(a) ((void)0)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L148) `#endif`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L150) `#if defined(PROFILE_ON)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L151) `#define PROFILE_DUMPOUTPUT2() { g_bProfile ? g_profile_2.DumpOutputToView(3) : (void)0; }`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L152) `#else`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L153) `#define PROFILE_DUMPOUTPUT2() ((void)0)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L154) `#endif`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L156) `#if defined(PROFILE_ON)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L157) `#define PROFILE_DUMPOUTPUT_FILE2() { g_bProfile ? g_profile_2.DumpOutputToFile() : (void)0; }`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L158) `#else`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L159) `#define PROFILE_DUMPOUTPUT_FILE2() ((void)0)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L160) `#endif`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L162) `#if defined(PROFILE_ON)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L163) `#define PROFILE_BLOCKSTART2() { g_bProfile ? g_profile_2.BlockStart() : (void)0; }`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L164) `#else`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L165) `#define PROFILE_BLOCKSTART2() ((void)0)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L166) `#endif`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L168) `#if defined(PROFILE_ON)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L169) `#define PROFILE_BLOCKEND2() { g_bProfile ? g_profile_2.BlockEnd() : (void)0; }`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L170) `#else`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L171) `#define PROFILE_BLOCKEND2() ((void)0)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L172) `#endif`

## Function list
- [L24–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L24-L34) `PROFILESAMPLE () : bValid(false) , iProfileInstances(0) , iOpenProfiles(0) , fStartTime(0) , fAccumulator(0) , fChildrenSampleTime(0) , iNumParents(0)` → [`PROFILESAMPLE`](../../../symbols/6e.md#sym-6ed851d4653b1b5c75f6c8ccba79266b0e6619e2)
- [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L46-L53) `PROFILESAMLEHISTORY () : bValid(false) , fAve(0) , fMin(0) , fMax(0)` → [`PROFILESAMLEHISTORY`](../../../symbols/bf.md#sym-bfc0e9a470c33178ae828a5e229183adb2476cdd)

### PROFILESAMPLE — [L24–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L24-L34)

`PROFILESAMPLE () : bValid(false) , iProfileInstances(0) , iOpenProfiles(0) , fStartTime(0) , fAccumulator(0) , fChildrenSampleTime(0) , iNumParents(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L33) **binary_expression** `sizeof(char)*256`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L33) **call_expression** `memset( szName, 0, sizeof(char)*256 )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L33) **sizeof_expression** `sizeof(char)`

### PROFILESAMLEHISTORY — [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L46-L53)

`PROFILESAMLEHISTORY () : bValid(false) , fAve(0) , fMin(0) , fMax(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L52) **binary_expression** `sizeof(char)*256`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L52) **call_expression** `memset( szName, 0, sizeof(char)*256 )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L52) **sizeof_expression** `sizeof(char)`

## Call-name cross-reference candidates
- [`memset`](../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L33), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L52)

## Lexical fallback (review macro or parser coverage)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L10) `enum { NUM_PROFILE_SAMPLES = 90, };`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L64) `void StoreInHistory ( char* name, float percent );`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L65) `void GetFromHistory ( char* name, float* ave, float* min, float* max );`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L73) `void Begin ( char* name );`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/profile.h#L74) `void End ( char* name );`
