# RanSource/Lib_ZLib/deflate.c — part 1

[Back to file index](deflate.c.md)

## Includes
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L53) `deflate.h` — relative-exact: [RanSource/Lib_ZLib/deflate.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.h)


## Types, fields, declarations, enumerators and macros
- [L52–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L52-L53) **preproc_def** `#define ZLIB_INTERNAL`
- [L55–56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L55-L56) **declaration** `const char deflate_copyright[] = "<string>";`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L68) **enumerator** `need_more`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L69) **enumerator** `block_done`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L70) **enumerator** `finish_started`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L71) **enumerator** `finish_done`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L74) **type_definition** `typedef block_state (*compress_func)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L77) **declaration** `fill_window OF((deflate_state *s));`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L77) **declaration** `local void`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L78) **declaration** `deflate_stored OF((deflate_state *s, int flush));`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L78) **declaration** `local block_state`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L79) **declaration** `deflate_fast OF((deflate_state *s, int flush));`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L79) **declaration** `local block_state`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L81) **declaration** `deflate_slow OF((deflate_state *s, int flush));`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L81) **declaration** `local block_state`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L83) **declaration** `lm_init OF((deflate_state *s));`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L83) **declaration** `local void`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L84) **declaration** `local void`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L84) **declaration** `putShortMSB OF((deflate_state *s, uInt b));`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L85) **declaration** `flush_pending OF((z_streamp strm));`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L85) **declaration** `local void`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L86) **declaration** `local int`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L86) **declaration** `read_buf OF((z_streamp strm, Bytef *buf, unsigned size));`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L89) **declaration** `OF((void));`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L89) **declaration** `void match_init`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L90) **declaration** `uInt longest_match`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L92) **declaration** `local uInt`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L92) **declaration** `longest_match OF((deflate_state *s, IPos cur_match));`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L95) **declaration** `local uInt`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L95) **declaration** `longest_match_fast OF((deflate_state *s, IPos cur_match));`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L98) **declaration** `local void`
- [L98–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L98-L99) **declaration** `check_match OF((deflate_state *s, IPos start, IPos match, int length));`
- [L106–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L106-L107) **preproc_def** `#define NIL 0`
- [L110–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L110-L111) **preproc_def** `# define TOO_FAR 4096`
- [L114–115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L114-L115) **preproc_def** `#define MIN_LOOKAHEAD (MAX_MATCH+MIN_MATCH+1)`
- [L124–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L124-L130) **struct_specifier** `config_s`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L125) **field_declaration** `ush good_length;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L126) **field_declaration** `ush max_lazy;`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L127) **field_declaration** `ush nice_length;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L128) **field_declaration** `ush max_chain;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L129) **field_declaration** `compress_func func;`
- [L133–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L133-L136) **declaration** `local const config configuration_table[2] = { /* good lazy nice chain */ /* 0 */ {0, 0, 0, 0, deflate_stored}, /* store only */ /* 1 */ {4, 4, 8, 4, deflate_fast}};`
- [L138–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L138-L150) **declaration** `local const config configuration_table[10] = { /* good lazy nice chain */ /* 0 */ {0, 0, 0, 0, deflate_stored}, /* store only */ /* 1 */ {4, 4, 8, 4, deflate_fast}, /* max speed, no lazy matches */ /* 2 */ {4, 5, 16, 8, deflate_fast}, /* 3 */ {4, 6, 32, 32, deflate_fast}, /* 4 */ {4, 4, 16, 16, deflate_slow}, /* lazy matches */ /* 5 */ {8, 16, 32, 32, deflate_slow}, /* 6 */ {8, 16, 128, 128, deflate_slow}, /* 7 */ {8, 32, 128, 256, deflate_slow}, /* 8 */ {32, 128, 258, 1024, deflate_slow}, /* 9 */ {32, 258, 258, 4096, deflate_slow}};`
- [L158–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L158-L159) **preproc_def** `#define EQUAL 0`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L162) **field_declaration** `int dummy;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L162) **struct_specifier** `static_tree_desc_s`
- [L171–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L171-L172) **preproc_function_def** `#define UPDATE_HASH(s,h,c) (h = (((h)<<s->hash_shift) ^ (c)) & s->hash_mask)`
- [L185–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L185-L189) **preproc_function_def** `#define INSERT_STRING(s, str, match_head) \ (UPDATE_HASH(s, s->ins_h, s->window[(str) + (MIN_MATCH-1)]), \ match_head = s->head[s->ins_h], \ s->head[s->ins_h] = (Pos)(str))`
- [L190–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L190-L194) **preproc_function_def** `#define INSERT_STRING(s, str, match_head) \ (UPDATE_HASH(s, s->ins_h, s->window[(str) + (MIN_MATCH-1)]), \ match_head = s->prev[(str) & s->w_mask] = s->head[s->ins_h], \ s->head[s->ins_h] = (Pos)(str))`
- [L200–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L200-L203) **preproc_function_def** `#define CLEAR_HASH(s) \ s->head[s->hash_size-1] = NIL; \ zmemzero((Bytef *)s->head, (unsigned)(s->hash_size-1)*sizeof(*s->head));`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L274) **struct_specifier** `internal_state`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L917) **struct_specifier** `internal_state`
- [L1254–1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1254-L1255) **preproc_function_def** `# define check_match(s, start, match, length)`
- [L1365–1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1365-L1375) **preproc_function_def** `#define FLUSH_BLOCK_ONLY(s, eof) { \ _tr_flush_block(s, (s->block_start >= 0L ? \ (charf *)&s->window[(unsigned)s->block_start] : \ (charf *)Z_NULL), \ (ulg)((long)s->strstart - s->block_start), \ (eof)); \ s->block_start = s->strstart; \ flush_pending(s->strm); \ Tracev((stderr,"<string>")); \ }`
- [L1377–1381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1377-L1381) **preproc_function_def** `#define FLUSH_BLOCK(s, eof) { \ FLUSH_BLOCK_ONLY(s, eof); \ if (s->strm->avail_out == 0) return (eof) ? finish_started : need_more; \ }`


## Conditional compilation and directives
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L52) `#define ZLIB_INTERNAL`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L80) `#ifndef FASTEST`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L82) `#endif`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L87) `#ifndef FASTEST`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L88) `#ifdef ASMV`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L91) `#else`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L93) `#endif`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L94) `#endif`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L97) `#ifdef DEBUG`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L100) `#endif`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L106) `#define NIL 0`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L109) `#ifndef TOO_FAR`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L110) `# define TOO_FAR 4096`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L111) `#endif`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L114) `#define MIN_LOOKAHEAD (MAX_MATCH+MIN_MATCH+1)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L132) `#ifdef FASTEST`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L137) `#else`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L151) `#endif`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L158) `#define EQUAL 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L161) `#ifndef NO_DUMMY_DECL`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L163) `#endif`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L171) `#define UPDATE_HASH(s,h,c) (h = (((h)<<s->hash_shift) ^ (c)) & s->hash_mask)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L184) `#ifdef FASTEST`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L185) `#define INSERT_STRING(s, str, match_head) \`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L189) `#else`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L190) `#define INSERT_STRING(s, str, match_head) \`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L194) `#endif`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L200) `#define CLEAR_HASH(s) \`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L250) `#ifdef FASTEST`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L252) `#else`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L254) `#endif`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L260) `#ifdef GZIP`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L265) `#endif`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L381) `#ifdef GZIP`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L383) `#endif`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L429) `#ifdef FASTEST`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L431) `#else`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L433) `#endif`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L579) `#ifdef GZIP`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L624) `#endif`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L652) `#ifdef GZIP`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L755) `#endif`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L834) `#ifdef GZIP`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L846) `#endif`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L899) `#ifdef MAXSEG_64K`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L901) `#else`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L947) `#endif`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L972) `#ifdef GZIP`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L976) `#endif`
- [L1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1007) `#ifndef FASTEST`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1008) `#ifdef ASMV`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1010) `#endif`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1011) `#endif`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1014) `#ifndef FASTEST`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1024) `#ifndef ASMV`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1046) `#ifdef UNALIGNED_OK`
- [L1053](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1053) `#else`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1057) `#endif`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1087) `#if (defined(UNALIGNED_OK) && MAX_MATCH == 258)`
- [L1120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1120) `#else`
- [L1151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1151) `#endif`
- [L1157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1157) `#ifdef UNALIGNED_OK`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1159) `#else`
- [L1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1162) `#endif`
- [L1170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1170) `#endif`
- [L1171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1171) `#endif`
- [L1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1229) `#ifdef DEBUG`
- [L1253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1253) `#else`
- [L1254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1254) `# define check_match(s, start, match, length)`
- [L1255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1255) `#endif`
- [L1316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1316) `#ifndef FASTEST`
- [L1325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1325) `#endif`
- [L1350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1350) `#if MIN_MATCH != 3`
- [L1352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1352) `#endif`
- [L1365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1365) `#define FLUSH_BLOCK_ONLY(s, eof) { \`
- [L1377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1377) `#define FLUSH_BLOCK(s, eof) { \`
- [L1485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1485) `#ifdef FASTEST`
- [L1490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1490) `#else`
- [L1496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1496) `#endif`
- [L1510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1510) `#ifndef FASTEST`
- [L1523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1523) `#endif`
- [L1529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1529) `#if MIN_MATCH != 3`
- [L1531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1531) `#endif`
- [L1549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1549) `#ifndef FASTEST`
- [L1603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1603) `#if TOO_FAR <= 32767`
- [L1606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1606) `#endif`
- [L1676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1676) `#endif`
- [L1678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1678) `#if 0`
- [L1737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1737) `#endif`


## Function list
- [L205–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L205-L214) `int ZEXPORT deflateInit_(strm, level, version, stream_size) z_streamp strm; int level; const char *version; int stream_size;` → [`deflateInit_`](../../symbols/ad.md#sym-ad8197ebd0f08fa68021dd178ca968e33664ae9d)
- [L217–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L217-L313) `int ZEXPORT deflateInit2_(strm, level, method, windowBits, memLevel, strategy, version, stream_size) z_streamp strm; int level; int method; int windowBits; int memLevel; int strategy; const char *version; int stream_size;` → [`deflateInit2_`](../../symbols/f9.md#sym-f9107ac2387f82c87065d3036c15b294390b68c0)
- [L261–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L261-L264) `else if (windowBits > 15)` → [`if`](../../symbols/95.md#sym-958f57f57d72a30f329ee5538f21b0257a49a46e)
- [L316–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L316-L355) `int ZEXPORT deflateSetDictionary (strm, dictionary, dictLength) z_streamp strm; const Bytef *dictionary; uInt dictLength;` → [`deflateSetDictionary`](../../symbols/66.md#sym-66d8611186bdc0e629db478a9c847bc72daf6cf5)
- [L358–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L358-L391) `int ZEXPORT deflateReset (strm) z_streamp strm;` → [`deflateReset`](../../symbols/07.md#sym-07a3b005ab69ee9e3d50ea47338c9ae4cca275b8)
- [L394–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L394-L402) `int ZEXPORT deflateSetHeader (strm, head) z_streamp strm; gz_headerp head;` → [`deflateSetHeader`](../../symbols/02.md#sym-0242fd34c9ac802bccb269539501a1bbf8554f83)
- [L405–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L405-L414) `int ZEXPORT deflatePrime (strm, bits, value) z_streamp strm; int bits; int value;` → [`deflatePrime`](../../symbols/45.md#sym-457f7eae52c07d1958430b93987ab23181ec42cf)
- [L417–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L417-L452) `int ZEXPORT deflateParams(strm, level, strategy) z_streamp strm; int level; int strategy;` → [`deflateParams`](../../symbols/ee.md#sym-ee627f621d1a2cbcf260ddcba0c3383e607f5e69)
- [L455–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L455-L471) `int ZEXPORT deflateTune(strm, good_length, max_lazy, nice_length, max_chain) z_streamp strm; int good_length; int max_lazy; int nice_length; int max_chain;` → [`deflateTune`](../../symbols/8e.md#sym-8ef39723118770899ddf5252c74b18ac035d6483)
- [L490–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L490-L512) `uLong ZEXPORT deflateBound(strm, sourceLen) z_streamp strm; uLong sourceLen;` → [`deflateBound`](../../symbols/31.md#sym-31f25445ad1fd883cfd7b653191550a7707abe3d)
- [L519–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L519-L525) `local void putShortMSB (s, b) deflate_state *s; uInt b;` → [`putShortMSB`](../../symbols/29.md#sym-29eb5f6d3955ec960f43f51d58968e6af2af1b94)
- [L533–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L533-L550) `local void flush_pending(strm) z_streamp strm;` → [`flush_pending`](../../symbols/37.md#sym-37fc87949a48b67f68d03bb022d9312a5f455939)
- [L553–857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L553-L857) `int ZEXPORT deflate (strm, flush) z_streamp strm; int flush;` → [`deflate`](../../symbols/1a.md#sym-1aa9813c28324613aea29f0818c0ea6dadf00b0b)
- [L860–888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L860-L888) `int ZEXPORT deflateEnd (strm) z_streamp strm;` → [`deflateEnd`](../../symbols/f0.md#sym-f0252bc7c15a30278c09f60a39fd8d547fa13196)
- [L895–948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L895-L948) `int ZEXPORT deflateCopy (dest, source) z_streamp dest; z_streamp source;` → [`deflateCopy`](../../symbols/c7.md#sym-c77dbc007064f127e396b0e47a065842acf11263)
- [L957–982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L957-L982) `local int read_buf(strm, buf, size) z_streamp strm; Bytef *buf; unsigned size;` → [`read_buf`](../../symbols/ab.md#sym-ab744403fc839e6547e58e3b4ad71fbdd4c8a289)
- [L973–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L973-L975) `else if (strm->state->wrap == 2)` → [`if`](../../symbols/95.md#sym-958f57f57d72a30f329ee5538f21b0257a49a46e)
- [L987–1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L987-L1012) `local void lm_init (s) deflate_state *s;` → [`lm_init`](../../symbols/d1.md#sym-d1790423dfc95dc559f82da168e03c509fbb7a69)
- [L1028–1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1028-L1169) `local uInt longest_match(s, cur_match) deflate_state *s; IPos cur_match; /* current match */` → [`longest_match`](../../symbols/93.md#sym-939c020202d85198f1a1fd5ddec65743d325ba5b)
- [L1176–1227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1176-L1227) `local uInt longest_match_fast(s, cur_match) deflate_state *s; IPos cur_match; /* current match */` → [`longest_match_fast`](../../symbols/37.md#sym-37c250ba968d97557b77cd13a6f77f3a528ca7dc)
- [L1233–1252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1233-L1252) `local void check_match(s, start, match, length) deflate_state *s; IPos start, match; int length;` → [`check_match`](../../symbols/b9.md#sym-b9aee3eac5cb0446115bbfbb538e376a67d7c9b3)
- [L1267–1359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1267-L1359) `local void fill_window(s) deflate_state *s;` → [`fill_window`](../../symbols/30.md#sym-3094ff87a487757b85f3da8a28b091d5df5c7269)
- [L1391–1440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1391-L1440) `local block_state deflate_stored(s, flush) deflate_state *s; int flush;` → [`deflate_stored`](../../symbols/a9.md#sym-a94d99e7e1ca6212036d1306e7a9001861dbfd5b)
- [L1449–1547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1449-L1547) `local block_state deflate_fast(s, flush) deflate_state *s; int flush;` → [`deflate_fast`](../../symbols/e8.md#sym-e82e5d18c02d70250121b651d070865b7066c1a3)
- [L1555–1675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1555-L1675) `local block_state deflate_slow(s, flush) deflate_state *s; int flush;` → [`deflate_slow`](../../symbols/c6.md#sym-c6a4acbeec062417ad9ff16d487c4e5e31a36b3a)
- [L1684–1736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L1684-L1736) `local block_state deflate_rle(s, flush) deflate_state *s; int flush;` → [`deflate_rle`](../../symbols/20.md#sym-20144ac6cf5cdf7a123ee4c00dd7d938353f6777)


### deflateInit_ — [L205–214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L205-L214)

`int ZEXPORT deflateInit_(strm, level, version, stream_size) z_streamp strm; int level; const char *version; int stream_size;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L211-L212) **call_expression** `deflateInit2_(strm, level, Z_DEFLATED, MAX_WBITS, DEF_MEM_LEVEL, Z_DEFAULT_STRATEGY, version, stream_size)`
- [L211–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L211-L212) **return_statement** `return deflateInit2_(strm, level, Z_DEFLATED, MAX_WBITS, DEF_MEM_LEVEL, Z_DEFAULT_STRATEGY, version, stream_size);`


### deflateInit2_ — [L217–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L217-L313)

`int ZEXPORT deflateInit2_(strm, level, method, windowBits, memLevel, strategy, version, stream_size) z_streamp strm; int level; int method; int windowBits; int memLevel; int strategy; const char *version; int stream_size;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L229) **init_declarator** `wrap = 1`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L230) **init_declarator** `my_version[] = ZLIB_VERSION`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L237) **binary_expression** `version == Z_NULL`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L237) **binary_expression** `version == Z_NULL \|\| version[0] != my_version[0]`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L237) **binary_expression** `version[0] != my_version[0]`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L237) **if_statement** `if (version == Z_NULL \|\| version[0] != my_version[0] \|\| stream_size != sizeof(z_stream))`
- [L237–238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L237-L238) **binary_expression** `version == Z_NULL \|\| version[0] != my_version[0] \|\| stream_size != sizeof(z_stream)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L238) **binary_expression** `stream_size != sizeof(z_stream)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L238) **sizeof_expression** `sizeof(z_stream)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L239) **return_statement** `return Z_VERSION_ERROR;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L241) **binary_expression** `strm == Z_NULL`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L241) **if_statement** `if (strm == Z_NULL)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L241) **return_statement** `return Z_STREAM_ERROR;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L243) **assignment_expression** `strm->msg = Z_NULL`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L244) **binary_expression** `strm->zalloc == (alloc_func)0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L244) **cast_expression** `(alloc_func)0`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L244) **if_statement** `if (strm->zalloc == (alloc_func)0)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L245) **assignment_expression** `strm->zalloc = zcalloc`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L246) **assignment_expression** `strm->opaque = (voidpf)0`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L246) **cast_expression** `(voidpf)0`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L248) **assignment_expression** `strm->zfree = zcfree`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L248) **binary_expression** `strm->zfree == (free_func)0`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L248) **cast_expression** `(free_func)0`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L248) **if_statement** `if (strm->zfree == (free_func)0)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L251) **assignment_expression** `level = 1`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L251) **binary_expression** `level != 0`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L251) **if_statement** `if (level != 0)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L253) **assignment_expression** `level = 6`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L253) **binary_expression** `level == Z_DEFAULT_COMPRESSION`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L253) **if_statement** `if (level == Z_DEFAULT_COMPRESSION)`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L256) **binary_expression** `windowBits < 0`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L256) **if_statement** `if (windowBits < 0)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L257) **assignment_expression** `wrap = 0`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L258) **assignment_expression** `windowBits = -windowBits`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L258) **unary_expression** `-windowBits`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266) **binary_expression** `memLevel < 1`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266) **binary_expression** `memLevel > MAX_MEM_LEVEL`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266) **binary_expression** `method != Z_DEFLATED`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266) **if_statement** `if (memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8 \|\| windowBits > 15 \|\| level < 0 \|\| level > 9 \|\| strategy < 0 \|\| strategy > Z_FIXED)`
- [L266–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266-L267) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8`
- [L266–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266-L267) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8 \|\| windowBits > 15`
- [L266–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266-L267) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8 \|\| windowBits > 15 \|\| level < 0`
- [L266–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266-L267) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8 \|\| windowBits > 15 \|\| level < 0 \|\| level > 9`
- [L266–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266-L268) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8 \|\| windowBits > 15 \|\| level < 0 \|\| level > 9 \|\| strategy < 0`
- [L266–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L266-L268) **binary_expression** `memLevel < 1 \|\| memLevel > MAX_MEM_LEVEL \|\| method != Z_DEFLATED \|\| windowBits < 8 \|\| windowBits > 15 \|\| level < 0 \|\| level > 9 \|\| strategy < 0 \|\| strategy > Z_FIXED`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L267) **binary_expression** `level < 0`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L267) **binary_expression** `level > 9`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L267) **binary_expression** `windowBits < 8`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L267) **binary_expression** `windowBits > 15`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L268) **binary_expression** `strategy < 0`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L268) **binary_expression** `strategy > Z_FIXED`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L269) **return_statement** `return Z_STREAM_ERROR;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L271) **assignment_expression** `windowBits = 9`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L271) **binary_expression** `windowBits == 8`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L271) **if_statement** `if (windowBits == 8)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L272) **assignment_expression** `s = (deflate_state *) ZALLOC(strm, 1, sizeof(deflate_state))`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L272) **call_expression** `ZALLOC(strm, 1, sizeof(deflate_state))`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L272) **cast_expression** `(deflate_state *) ZALLOC(strm, 1, sizeof(deflate_state))`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L272) **sizeof_expression** `sizeof(deflate_state)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L273) **binary_expression** `s == Z_NULL`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L273) **if_statement** `if (s == Z_NULL)`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L273) **return_statement** `return Z_MEM_ERROR;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L274) **assignment_expression** `strm->state = (struct internal_state FAR *)s`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L274) **cast_expression** `(struct internal_state FAR *)s`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L275) **assignment_expression** `s->strm = strm`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L277) **assignment_expression** `s->wrap = wrap`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L278) **assignment_expression** `s->gzhead = Z_NULL`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L279) **assignment_expression** `s->w_bits = windowBits`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L280) **assignment_expression** `s->w_size = 1 << s->w_bits`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L280) **binary_expression** `1 << s->w_bits`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L281) **assignment_expression** `s->w_mask = s->w_size - 1`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L281) **binary_expression** `s->w_size - 1`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L283) **assignment_expression** `s->hash_bits = memLevel + 7`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L283) **binary_expression** `memLevel + 7`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L284) **assignment_expression** `s->hash_size = 1 << s->hash_bits`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L284) **binary_expression** `1 << s->hash_bits`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L285) **assignment_expression** `s->hash_mask = s->hash_size - 1`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L285) **binary_expression** `s->hash_size - 1`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L286) **assignment_expression** `s->hash_shift = ((s->hash_bits+MIN_MATCH-1)/MIN_MATCH)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L286) **binary_expression** `(s->hash_bits+MIN_MATCH-1)/MIN_MATCH`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L286) **binary_expression** `s->hash_bits+MIN_MATCH`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L286) **binary_expression** `s->hash_bits+MIN_MATCH-1`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L288) **assignment_expression** `s->window = (Bytef *) ZALLOC(strm, s->w_size, 2*sizeof(Byte))`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L288) **binary_expression** `2*sizeof(Byte)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L288) **call_expression** `ZALLOC(strm, s->w_size, 2*sizeof(Byte))`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L288) **cast_expression** `(Bytef *) ZALLOC(strm, s->w_size, 2*sizeof(Byte))`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L288) **sizeof_expression** `sizeof(Byte)`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L289) **assignment_expression** `s->prev = (Posf *) ZALLOC(strm, s->w_size, sizeof(Pos))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L289) **call_expression** `ZALLOC(strm, s->w_size, sizeof(Pos))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L289) **cast_expression** `(Posf *) ZALLOC(strm, s->w_size, sizeof(Pos))`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L289) **sizeof_expression** `sizeof(Pos)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L290) **assignment_expression** `s->head = (Posf *) ZALLOC(strm, s->hash_size, sizeof(Pos))`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L290) **call_expression** `ZALLOC(strm, s->hash_size, sizeof(Pos))`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L290) **cast_expression** `(Posf *) ZALLOC(strm, s->hash_size, sizeof(Pos))`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L290) **sizeof_expression** `sizeof(Pos)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L292) **assignment_expression** `s->lit_bufsize = 1 << (memLevel + 6)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L292) **binary_expression** `1 << (memLevel + 6)`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L292) **binary_expression** `memLevel + 6`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L294) **assignment_expression** `overlay = (ushf *) ZALLOC(strm, s->lit_bufsize, sizeof(ush)+2)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L294) **binary_expression** `sizeof(ush)+2`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L294) **call_expression** `ZALLOC(strm, s->lit_bufsize, sizeof(ush)+2)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L294) **cast_expression** `(ushf *) ZALLOC(strm, s->lit_bufsize, sizeof(ush)+2)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L294) **sizeof_expression** `sizeof(ush)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L295) **assignment_expression** `s->pending_buf = (uchf *) overlay`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L295) **cast_expression** `(uchf *) overlay`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L296) **assignment_expression** `s->pending_buf_size = (ulg)s->lit_bufsize * (sizeof(ush)+2L)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L296) **binary_expression** `(ulg)s->lit_bufsize * (sizeof(ush)+2L)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L296) **binary_expression** `sizeof(ush)+2L`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L296) **cast_expression** `(ulg)s->lit_bufsize`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L296) **sizeof_expression** `sizeof(ush)`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298) **binary_expression** `s->head == Z_NULL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298) **binary_expression** `s->prev == Z_NULL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298) **binary_expression** `s->window == Z_NULL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298) **binary_expression** `s->window == Z_NULL \|\| s->prev == Z_NULL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298) **binary_expression** `s->window == Z_NULL \|\| s->prev == Z_NULL \|\| s->head == Z_NULL`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298) **if_statement** `if (s->window == Z_NULL \|\| s->prev == Z_NULL \|\| s->head == Z_NULL \|\| s->pending_buf == Z_NULL)`
- [L298–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L298-L299) **binary_expression** `s->window == Z_NULL \|\| s->prev == Z_NULL \|\| s->head == Z_NULL \|\| s->pending_buf == Z_NULL`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L299) **binary_expression** `s->pending_buf == Z_NULL`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L300) **assignment_expression** `s->status = FINISH_STATE`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L301) **assignment_expression** `strm->msg = (char*)ERR_MSG(Z_MEM_ERROR)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L301) **call_expression** `ERR_MSG(Z_MEM_ERROR)`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L301) **cast_expression** `(char*)ERR_MSG(Z_MEM_ERROR)`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L302) **call_expression** `deflateEnd (strm)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L303) **return_statement** `return Z_MEM_ERROR;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L305) **assignment_expression** `s->d_buf = overlay + s->lit_bufsize/sizeof(ush)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L305) **binary_expression** `overlay + s->lit_bufsize/sizeof(ush)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L305) **binary_expression** `s->lit_bufsize/sizeof(ush)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L305) **sizeof_expression** `sizeof(ush)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L306) **assignment_expression** `s->l_buf = s->pending_buf + (1+sizeof(ush))*s->lit_bufsize`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L306) **binary_expression** `(1+sizeof(ush))*s->lit_bufsize`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L306) **binary_expression** `1+sizeof(ush)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L306) **binary_expression** `s->pending_buf + (1+sizeof(ush))*s->lit_bufsize`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L306) **sizeof_expression** `sizeof(ush)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L308) **assignment_expression** `s->level = level`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L309) **assignment_expression** `s->strategy = strategy`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L310) **assignment_expression** `s->method = (Byte)method`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L310) **cast_expression** `(Byte)method`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L312) **call_expression** `deflateReset(strm)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L312) **return_statement** `return deflateReset(strm);`


### if — [L261–264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L261-L264)

`else if (windowBits > 15)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L262) **assignment_expression** `wrap = 2`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L263) **assignment_expression** `windowBits -= 16`


### deflateSetDictionary — [L316–355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L316-L355)

`int ZEXPORT deflateSetDictionary (strm, dictionary, dictLength) z_streamp strm; const Bytef *dictionary; uInt dictLength;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L322) **init_declarator** `length = dictLength`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L324) **init_declarator** `hash_head = 0`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326) **binary_expression** `dictionary == Z_NULL`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326) **binary_expression** `strm == Z_NULL`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| dictionary == Z_NULL`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326) **binary_expression** `strm->state == Z_NULL`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL \|\| dictionary == Z_NULL \|\| strm->state->wrap == 2 \|\| (strm->state->wrap == 1 && strm->state->status != INIT_STATE))`
- [L326–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326-L327) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| dictionary == Z_NULL \|\| strm->state->wrap == 2`
- [L326–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L326-L328) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| dictionary == Z_NULL \|\| strm->state->wrap == 2 \|\| (strm->state->wrap == 1 && strm->state->status != INIT_STATE)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L327) **binary_expression** `strm->state->wrap == 2`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L328) **binary_expression** `strm->state->status != INIT_STATE`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L328) **binary_expression** `strm->state->wrap == 1`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L328) **binary_expression** `strm->state->wrap == 1 && strm->state->status != INIT_STATE`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L329) **return_statement** `return Z_STREAM_ERROR;`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L331) **assignment_expression** `s = strm->state`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L332) **if_statement** `if (s->wrap)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L333) **assignment_expression** `strm->adler = adler32(strm->adler, dictionary, dictLength)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L333) **call_expression** `adler32(strm->adler, dictionary, dictLength)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L335) **binary_expression** `length < MIN_MATCH`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L335) **if_statement** `if (length < MIN_MATCH)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L335) **return_statement** `return Z_OK;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L336) **binary_expression** `length > MAX_DIST(s)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L336) **call_expression** `MAX_DIST(s)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L336) **if_statement** `if (length > MAX_DIST(s))`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L337) **assignment_expression** `length = MAX_DIST(s)`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L337) **call_expression** `MAX_DIST(s)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L338) **assignment_expression** `dictionary += dictLength - length`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L338) **binary_expression** `dictLength - length`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L340) **call_expression** `zmemcpy(s->window, dictionary, length)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L341) **assignment_expression** `s->strstart = length`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L342) **assignment_expression** `s->block_start = (long)length`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L342) **cast_expression** `(long)length`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L348) **assignment_expression** `s->ins_h = s->window[0]`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L349) **call_expression** `UPDATE_HASH(s, s->ins_h, s->window[1])`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L350) **assignment_expression** `n = 0`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L350) **binary_expression** `length - MIN_MATCH`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L350) **binary_expression** `n <= length - MIN_MATCH`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L350) **for_statement** `for (n = 0; n <= length - MIN_MATCH; n++)`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L350) **update_expression** `n++`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L351) **call_expression** `INSERT_STRING(s, n, hash_head)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L353) **assignment_expression** `hash_head = 0`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L353) **if_statement** `if (hash_head)`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L354) **return_statement** `return Z_OK;`


### deflateReset — [L358–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L358-L391)

`int ZEXPORT deflateReset (strm) z_streamp strm;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L363) **binary_expression** `strm == Z_NULL`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L363) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L363) **binary_expression** `strm->state == Z_NULL`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L363) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL \|\| strm->zalloc == (alloc_func)0 \|\| strm->zfree == (free_func)0)`
- [L363–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L363-L364) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| strm->zalloc == (alloc_func)0`
- [L363–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L363-L364) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| strm->zalloc == (alloc_func)0 \|\| strm->zfree == (free_func)0`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L364) **binary_expression** `strm->zalloc == (alloc_func)0`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L364) **binary_expression** `strm->zfree == (free_func)0`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L364) **cast_expression** `(alloc_func)0`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L364) **cast_expression** `(free_func)0`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L365) **return_statement** `return Z_STREAM_ERROR;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L368) **assignment_expression** `strm->total_in = strm->total_out = 0`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L368) **assignment_expression** `strm->total_out = 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L369) **assignment_expression** `strm->msg = Z_NULL`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L370) **assignment_expression** `strm->data_type = Z_UNKNOWN`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L372) **assignment_expression** `s = (deflate_state *)strm->state`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L372) **cast_expression** `(deflate_state *)strm->state`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L373) **assignment_expression** `s->pending = 0`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L374) **assignment_expression** `s->pending_out = s->pending_buf`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L376) **binary_expression** `s->wrap < 0`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L376) **if_statement** `if (s->wrap < 0)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L377) **assignment_expression** `s->wrap = -s->wrap`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L377) **unary_expression** `-s->wrap`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L379) **assignment_expression** `s->status = s->wrap ? INIT_STATE : BUSY_STATE`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L379) **conditional_expression** `s->wrap ? INIT_STATE : BUSY_STATE`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L382) **binary_expression** `s->wrap == 2`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L382) **call_expression** `crc32(0L, Z_NULL, 0)`
- [L382–384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L382-L384) **conditional_expression** `s->wrap == 2 ? crc32(0L, Z_NULL, 0) : #endif adler32(0L, Z_NULL, 0)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L384) **call_expression** `adler32(0L, Z_NULL, 0)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L385) **assignment_expression** `s->last_flush = Z_NO_FLUSH`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L387) **call_expression** `_tr_init(s)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L388) **call_expression** `lm_init(s)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L390) **return_statement** `return Z_OK;`


### deflateSetHeader — [L394–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L394-L402)

`int ZEXPORT deflateSetHeader (strm, head) z_streamp strm; gz_headerp head;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L398) **binary_expression** `strm == Z_NULL`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L398) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L398) **binary_expression** `strm->state == Z_NULL`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L398) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L398) **return_statement** `return Z_STREAM_ERROR;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L399) **binary_expression** `strm->state->wrap != 2`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L399) **if_statement** `if (strm->state->wrap != 2)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L399) **return_statement** `return Z_STREAM_ERROR;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L400) **assignment_expression** `strm->state->gzhead = head`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L401) **return_statement** `return Z_OK;`


### deflatePrime — [L405–414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L405-L414)

`int ZEXPORT deflatePrime (strm, bits, value) z_streamp strm; int bits; int value;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L410) **binary_expression** `strm == Z_NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L410) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L410) **binary_expression** `strm->state == Z_NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L410) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L410) **return_statement** `return Z_STREAM_ERROR;`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L411) **assignment_expression** `strm->state->bi_valid = bits`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L412) **assignment_expression** `strm->state->bi_buf = (ush)(value & ((1 << bits) - 1))`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L412) **binary_expression** `(1 << bits) - 1`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L412) **binary_expression** `1 << bits`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L412) **binary_expression** `value & ((1 << bits) - 1)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L412) **call_expression** `(ush)(value & ((1 << bits) - 1))`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L413) **return_statement** `return Z_OK;`


### deflateParams — [L417–452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L417-L452)

`int ZEXPORT deflateParams(strm, level, strategy) z_streamp strm; int level; int strategy;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L424) **init_declarator** `err = Z_OK`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L426) **binary_expression** `strm == Z_NULL`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L426) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L426) **binary_expression** `strm->state == Z_NULL`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L426) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L426) **return_statement** `return Z_STREAM_ERROR;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L427) **assignment_expression** `s = strm->state`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L430) **assignment_expression** `level = 1`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L430) **binary_expression** `level != 0`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L430) **if_statement** `if (level != 0)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L432) **assignment_expression** `level = 6`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L432) **binary_expression** `level == Z_DEFAULT_COMPRESSION`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L432) **if_statement** `if (level == Z_DEFAULT_COMPRESSION)`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `level < 0`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `level < 0 \|\| level > 9`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `level < 0 \|\| level > 9 \|\| strategy < 0`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `level < 0 \|\| level > 9 \|\| strategy < 0 \|\| strategy > Z_FIXED`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `level > 9`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `strategy < 0`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **binary_expression** `strategy > Z_FIXED`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L434) **if_statement** `if (level < 0 \|\| level > 9 \|\| strategy < 0 \|\| strategy > Z_FIXED)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L435) **return_statement** `return Z_STREAM_ERROR;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L437) **assignment_expression** `func = configuration_table[s->level].func`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L439) **binary_expression** `func != configuration_table[level].func`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L439) **binary_expression** `func != configuration_table[level].func && strm->total_in != 0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L439) **binary_expression** `strm->total_in != 0`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L439) **if_statement** `if (func != configuration_table[level].func && strm->total_in != 0)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L441) **assignment_expression** `err = deflate(strm, Z_PARTIAL_FLUSH)`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L441) **call_expression** `deflate(strm, Z_PARTIAL_FLUSH)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L443) **binary_expression** `s->level != level`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L443) **if_statement** `if (s->level != level)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L444) **assignment_expression** `s->level = level`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L445) **assignment_expression** `s->max_lazy_match = configuration_table[level].max_lazy`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L446) **assignment_expression** `s->good_match = configuration_table[level].good_length`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L447) **assignment_expression** `s->nice_match = configuration_table[level].nice_length`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L448) **assignment_expression** `s->max_chain_length = configuration_table[level].max_chain`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L450) **assignment_expression** `s->strategy = strategy`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L451) **return_statement** `return err;`


### deflateTune — [L455–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L455-L471)

`int ZEXPORT deflateTune(strm, good_length, max_lazy, nice_length, max_chain) z_streamp strm; int good_length; int max_lazy; int nice_length; int max_chain;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L464) **binary_expression** `strm == Z_NULL`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L464) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L464) **binary_expression** `strm->state == Z_NULL`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L464) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL)`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L464) **return_statement** `return Z_STREAM_ERROR;`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L465) **assignment_expression** `s = strm->state`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L466) **assignment_expression** `s->good_match = good_length`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L467) **assignment_expression** `s->max_lazy_match = max_lazy`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L468) **assignment_expression** `s->nice_match = nice_length`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L469) **assignment_expression** `s->max_chain_length = max_chain`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L470) **return_statement** `return Z_OK;`


### deflateBound — [L490–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L490-L512)

`uLong ZEXPORT deflateBound(strm, sourceLen) z_streamp strm; uLong sourceLen;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L498-L499) **assignment_expression** `destLen = sourceLen + ((sourceLen + 7) >> 3) + ((sourceLen + 63) >> 6) + 11`
- [L498–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L498-L499) **binary_expression** `sourceLen + ((sourceLen + 7) >> 3)`
- [L498–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L498-L499) **binary_expression** `sourceLen + ((sourceLen + 7) >> 3) + ((sourceLen + 63) >> 6)`
- [L498–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L498-L499) **binary_expression** `sourceLen + ((sourceLen + 7) >> 3) + ((sourceLen + 63) >> 6) + 11`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L499) **binary_expression** `(sourceLen + 63) >> 6`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L499) **binary_expression** `(sourceLen + 7) >> 3`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L499) **binary_expression** `sourceLen + 63`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L499) **binary_expression** `sourceLen + 7`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L502) **binary_expression** `strm == Z_NULL`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L502) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L502) **binary_expression** `strm->state == Z_NULL`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L502) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L503) **return_statement** `return destLen;`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L506) **assignment_expression** `s = strm->state`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L507) **binary_expression** `8 + 7`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L507) **binary_expression** `s->hash_bits != 8 + 7`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L507) **binary_expression** `s->w_bits != 15`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L507) **binary_expression** `s->w_bits != 15 \|\| s->hash_bits != 8 + 7`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L507) **if_statement** `if (s->w_bits != 15 \|\| s->hash_bits != 8 + 7)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L508) **return_statement** `return destLen;`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L511) **call_expression** `compressBound(sourceLen)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L511) **return_statement** `return compressBound(sourceLen);`


### putShortMSB — [L519–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L519-L525)

`local void putShortMSB (s, b) deflate_state *s; uInt b;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L523) **binary_expression** `b >> 8`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L523) **call_expression** `(Byte)(b >> 8)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L523) **call_expression** `put_byte(s, (Byte)(b >> 8))`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L524) **binary_expression** `b & 0xff`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L524) **call_expression** `(Byte)(b & 0xff)`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L524) **call_expression** `put_byte(s, (Byte)(b & 0xff))`


### flush_pending — [L533–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L533-L550)

`local void flush_pending(strm) z_streamp strm;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L536) **init_declarator** `len = strm->state->pending`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L538) **assignment_expression** `len = strm->avail_out`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L538) **binary_expression** `len > strm->avail_out`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L538) **if_statement** `if (len > strm->avail_out)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L539) **binary_expression** `len == 0`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L539) **if_statement** `if (len == 0)`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L539) **return_statement** `return;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L541) **call_expression** `zmemcpy(strm->next_out, strm->state->pending_out, len)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L542) **assignment_expression** `strm->next_out += len`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L543) **assignment_expression** `strm->state->pending_out += len`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L544) **assignment_expression** `strm->total_out += len`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L545) **assignment_expression** `strm->avail_out -= len`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L546) **assignment_expression** `strm->state->pending -= len`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L547) **binary_expression** `strm->state->pending == 0`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L547) **if_statement** `if (strm->state->pending == 0)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L548) **assignment_expression** `strm->state->pending_out = strm->state->pending_buf`


### deflate — [L553–857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L553-L857)

`int ZEXPORT deflate (strm, flush) z_streamp strm; int flush;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L560) **binary_expression** `strm == Z_NULL`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L560) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L560) **binary_expression** `strm->state == Z_NULL`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L560) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL \|\| flush > Z_FINISH \|\| flush < 0)`
- [L560–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L560-L561) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| flush > Z_FINISH`
- [L560–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L560-L561) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL \|\| flush > Z_FINISH \|\| flush < 0`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L561) **binary_expression** `flush < 0`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L561) **binary_expression** `flush > Z_FINISH`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L562) **return_statement** `return Z_STREAM_ERROR;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L564) **assignment_expression** `s = strm->state`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L566) **binary_expression** `strm->next_out == Z_NULL`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L566) **if_statement** `if (strm->next_out == Z_NULL \|\| (strm->next_in == Z_NULL && strm->avail_in != 0) \|\| (s->status == FINISH_STATE && flush != Z_FINISH))`
- [L566–567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L566-L567) **binary_expression** `strm->next_out == Z_NULL \|\| (strm->next_in == Z_NULL && strm->avail_in != 0)`
- [L566–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L566-L568) **binary_expression** `strm->next_out == Z_NULL \|\| (strm->next_in == Z_NULL && strm->avail_in != 0) \|\| (s->status == FINISH_STATE && flush != Z_FINISH)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L567) **binary_expression** `strm->avail_in != 0`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L567) **binary_expression** `strm->next_in == Z_NULL`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L567) **binary_expression** `strm->next_in == Z_NULL && strm->avail_in != 0`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L568) **binary_expression** `flush != Z_FINISH`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L568) **binary_expression** `s->status == FINISH_STATE`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L568) **binary_expression** `s->status == FINISH_STATE && flush != Z_FINISH`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L569) **call_expression** `ERR_RETURN(strm, Z_STREAM_ERROR)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L571) **binary_expression** `strm->avail_out == 0`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L571) **call_expression** `ERR_RETURN(strm, Z_BUF_ERROR)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L571) **if_statement** `if (strm->avail_out == 0)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L573) **assignment_expression** `s->strm = strm`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L574) **assignment_expression** `old_flush = s->last_flush`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L575) **assignment_expression** `s->last_flush = flush`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L578) **binary_expression** `s->status == INIT_STATE`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L578) **if_statement** `if (s->status == INIT_STATE)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L580) **binary_expression** `s->wrap == 2`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L580) **if_statement** `if (s->wrap == 2)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L581) **assignment_expression** `strm->adler = crc32(0L, Z_NULL, 0)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L581) **call_expression** `crc32(0L, Z_NULL, 0)`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L582) **call_expression** `put_byte(s, 31)`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L583) **call_expression** `put_byte(s, 139)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L584) **call_expression** `put_byte(s, 8)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L585) **binary_expression** `s->gzhead == NULL`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L585) **if_statement** `if (s->gzhead == NULL)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L586) **call_expression** `put_byte(s, 0)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L587) **call_expression** `put_byte(s, 0)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L588) **call_expression** `put_byte(s, 0)`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L589) **call_expression** `put_byte(s, 0)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L590) **call_expression** `put_byte(s, 0)`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L591) **binary_expression** `s->level == 9`
- [L591–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L591-L593) **call_expression** `put_byte(s, s->level == 9 ? 2 : (s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2 ? 4 : 0))`
- [L591–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L591-L593) **conditional_expression** `s->level == 9 ? 2 : (s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2 ? 4 : 0)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L592) **binary_expression** `s->level < 2`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L592) **binary_expression** `s->strategy >= Z_HUFFMAN_ONLY`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L592) **binary_expression** `s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2`
- [L592–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L592-L593) **conditional_expression** `s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2 ? 4 : 0`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L594) **call_expression** `put_byte(s, OS_CODE)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L595) **assignment_expression** `s->status = BUSY_STATE`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L598) **conditional_expression** `s->gzhead->text ? 1 : 0`
- [L598–599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L598-L599) **binary_expression** `(s->gzhead->text ? 1 : 0) + (s->gzhead->hcrc ? 2 : 0)`
- [L598–600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L598-L600) **binary_expression** `(s->gzhead->text ? 1 : 0) + (s->gzhead->hcrc ? 2 : 0) + (s->gzhead->extra == Z_NULL ? 0 : 4)`
- [L598–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L598-L601) **binary_expression** `(s->gzhead->text ? 1 : 0) + (s->gzhead->hcrc ? 2 : 0) + (s->gzhead->extra == Z_NULL ? 0 : 4) + (s->gzhead->name == Z_NULL ? 0 : 8)`
- [L598–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L598-L602) **binary_expression** `(s->gzhead->text ? 1 : 0) + (s->gzhead->hcrc ? 2 : 0) + (s->gzhead->extra == Z_NULL ? 0 : 4) + (s->gzhead->name == Z_NULL ? 0 : 8) + (s->gzhead->comment == Z_NULL ? 0 : 16)`
- [L598–603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L598-L603) **call_expression** `put_byte(s, (s->gzhead->text ? 1 : 0) + (s->gzhead->hcrc ? 2 : 0) + (s->gzhead->extra == Z_NULL ? 0 : 4) + (s->gzhead->name == Z_NULL ? 0 : 8) + (s->gzhead->comment == Z_NULL ? 0 : 16) )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L599) **conditional_expression** `s->gzhead->hcrc ? 2 : 0`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L600) **binary_expression** `s->gzhead->extra == Z_NULL`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L600) **conditional_expression** `s->gzhead->extra == Z_NULL ? 0 : 4`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L601) **binary_expression** `s->gzhead->name == Z_NULL`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L601) **conditional_expression** `s->gzhead->name == Z_NULL ? 0 : 8`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L602) **binary_expression** `s->gzhead->comment == Z_NULL`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L602) **conditional_expression** `s->gzhead->comment == Z_NULL ? 0 : 16`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L604) **binary_expression** `s->gzhead->time & 0xff`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L604) **call_expression** `(Byte)(s->gzhead->time & 0xff)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L604) **call_expression** `put_byte(s, (Byte)(s->gzhead->time & 0xff))`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L605) **binary_expression** `(s->gzhead->time >> 8) & 0xff`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L605) **binary_expression** `s->gzhead->time >> 8`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L605) **call_expression** `(Byte)((s->gzhead->time >> 8) & 0xff)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L605) **call_expression** `put_byte(s, (Byte)((s->gzhead->time >> 8) & 0xff))`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L606) **binary_expression** `(s->gzhead->time >> 16) & 0xff`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L606) **binary_expression** `s->gzhead->time >> 16`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L606) **call_expression** `(Byte)((s->gzhead->time >> 16) & 0xff)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L606) **call_expression** `put_byte(s, (Byte)((s->gzhead->time >> 16) & 0xff))`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L607) **binary_expression** `(s->gzhead->time >> 24) & 0xff`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L607) **binary_expression** `s->gzhead->time >> 24`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L607) **call_expression** `(Byte)((s->gzhead->time >> 24) & 0xff)`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L607) **call_expression** `put_byte(s, (Byte)((s->gzhead->time >> 24) & 0xff))`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L608) **binary_expression** `s->level == 9`
- [L608–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L608-L610) **call_expression** `put_byte(s, s->level == 9 ? 2 : (s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2 ? 4 : 0))`
- [L608–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L608-L610) **conditional_expression** `s->level == 9 ? 2 : (s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2 ? 4 : 0)`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L609) **binary_expression** `s->level < 2`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L609) **binary_expression** `s->strategy >= Z_HUFFMAN_ONLY`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L609) **binary_expression** `s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2`
- [L609–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L609-L610) **conditional_expression** `s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2 ? 4 : 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L611) **binary_expression** `s->gzhead->os & 0xff`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L611) **call_expression** `put_byte(s, s->gzhead->os & 0xff)`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L612) **binary_expression** `s->gzhead->extra != NULL`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L612) **if_statement** `if (s->gzhead->extra != NULL)`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L613) **binary_expression** `s->gzhead->extra_len & 0xff`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L613) **call_expression** `put_byte(s, s->gzhead->extra_len & 0xff)`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L614) **binary_expression** `(s->gzhead->extra_len >> 8) & 0xff`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L614) **binary_expression** `s->gzhead->extra_len >> 8`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L614) **call_expression** `put_byte(s, (s->gzhead->extra_len >> 8) & 0xff)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L616) **if_statement** `if (s->gzhead->hcrc)`
- [L617–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L617-L618) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf, s->pending)`
- [L617–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L617-L618) **call_expression** `crc32(strm->adler, s->pending_buf, s->pending)`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L619) **assignment_expression** `s->gzindex = 0`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L620) **assignment_expression** `s->status = EXTRA_STATE`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L626) **binary_expression** `(Z_DEFLATED + ((s->w_bits-8)<<4)) << 8`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L626) **binary_expression** `(s->w_bits-8)<<4`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L626) **binary_expression** `Z_DEFLATED + ((s->w_bits-8)<<4)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L626) **binary_expression** `s->w_bits-8`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L626) **init_declarator** `header = (Z_DEFLATED + ((s->w_bits-8)<<4)) << 8`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L629) **binary_expression** `s->level < 2`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L629) **binary_expression** `s->strategy >= Z_HUFFMAN_ONLY`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L629) **binary_expression** `s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L629) **if_statement** `if (s->strategy >= Z_HUFFMAN_ONLY \|\| s->level < 2)`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L630) **assignment_expression** `level_flags = 0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L631) **binary_expression** `s->level < 6`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L631) **if_statement** `if (s->level < 6)`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L632) **assignment_expression** `level_flags = 1`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L633) **binary_expression** `s->level == 6`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L633) **if_statement** `if (s->level == 6)`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L634) **assignment_expression** `level_flags = 2`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L636) **assignment_expression** `level_flags = 3`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L637) **assignment_expression** `header \|= (level_flags << 6)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L637) **binary_expression** `level_flags << 6`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L638) **assignment_expression** `header \|= PRESET_DICT`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L638) **binary_expression** `s->strstart != 0`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L638) **if_statement** `if (s->strstart != 0)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L639) **assignment_expression** `header += 31 - (header % 31)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L639) **binary_expression** `31 - (header % 31)`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L639) **binary_expression** `header % 31`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L641) **assignment_expression** `s->status = BUSY_STATE`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L642) **call_expression** `putShortMSB(s, header)`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L645) **binary_expression** `s->strstart != 0`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L645) **if_statement** `if (s->strstart != 0)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L646) **binary_expression** `strm->adler >> 16`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L646) **call_expression** `(uInt)(strm->adler >> 16)`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L646) **call_expression** `putShortMSB(s, (uInt)(strm->adler >> 16))`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L647) **binary_expression** `strm->adler & 0xffff`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L647) **call_expression** `(uInt)(strm->adler & 0xffff)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L647) **call_expression** `putShortMSB(s, (uInt)(strm->adler & 0xffff))`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L649) **assignment_expression** `strm->adler = adler32(0L, Z_NULL, 0)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L649) **call_expression** `adler32(0L, Z_NULL, 0)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L653) **binary_expression** `s->status == EXTRA_STATE`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L653) **if_statement** `if (s->status == EXTRA_STATE)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L654) **binary_expression** `s->gzhead->extra != NULL`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L654) **if_statement** `if (s->gzhead->extra != NULL)`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L655) **init_declarator** `beg = s->pending`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L657) **binary_expression** `s->gzhead->extra_len & 0xffff`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L657) **binary_expression** `s->gzindex < (s->gzhead->extra_len & 0xffff)`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L657) **while_statement** `while (s->gzindex < (s->gzhead->extra_len & 0xffff))`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L658) **binary_expression** `s->pending == s->pending_buf_size`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L658) **if_statement** `if (s->pending == s->pending_buf_size)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L659) **binary_expression** `s->gzhead->hcrc && s->pending > beg`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L659) **binary_expression** `s->pending > beg`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L659) **if_statement** `if (s->gzhead->hcrc && s->pending > beg)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L660) **binary_expression** `s->pending_buf + beg`
- [L660–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L660-L661) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L660–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L660-L661) **call_expression** `crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L661) **binary_expression** `s->pending - beg`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L662) **call_expression** `flush_pending(strm)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L663) **assignment_expression** `beg = s->pending`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L664) **binary_expression** `s->pending == s->pending_buf_size`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L664) **if_statement** `if (s->pending == s->pending_buf_size)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L665) **break_statement** `break;`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L667) **call_expression** `put_byte(s, s->gzhead->extra[s->gzindex])`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L668) **update_expression** `s->gzindex++`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L670) **binary_expression** `s->gzhead->hcrc && s->pending > beg`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L670) **binary_expression** `s->pending > beg`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L670) **if_statement** `if (s->gzhead->hcrc && s->pending > beg)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L671) **binary_expression** `s->pending_buf + beg`
- [L671–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L671-L672) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L671–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L671-L672) **call_expression** `crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L672) **binary_expression** `s->pending - beg`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L673) **binary_expression** `s->gzindex == s->gzhead->extra_len`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L673) **if_statement** `if (s->gzindex == s->gzhead->extra_len)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L674) **assignment_expression** `s->gzindex = 0`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L675) **assignment_expression** `s->status = NAME_STATE`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L679) **assignment_expression** `s->status = NAME_STATE`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L681) **binary_expression** `s->status == NAME_STATE`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L681) **if_statement** `if (s->status == NAME_STATE)`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L682) **binary_expression** `s->gzhead->name != NULL`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L682) **if_statement** `if (s->gzhead->name != NULL)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L683) **init_declarator** `beg = s->pending`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L686) **do_statement** `do`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L687) **binary_expression** `s->pending == s->pending_buf_size`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L687) **if_statement** `if (s->pending == s->pending_buf_size)`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L688) **binary_expression** `s->gzhead->hcrc && s->pending > beg`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L688) **binary_expression** `s->pending > beg`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L688) **if_statement** `if (s->gzhead->hcrc && s->pending > beg)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L689) **binary_expression** `s->pending_buf + beg`
- [L689–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L689-L690) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L689–690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L689-L690) **call_expression** `crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L690) **binary_expression** `s->pending - beg`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L691) **call_expression** `flush_pending(strm)`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L692) **assignment_expression** `beg = s->pending`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L693) **binary_expression** `s->pending == s->pending_buf_size`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L693) **if_statement** `if (s->pending == s->pending_buf_size)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L694) **assignment_expression** `val = 1`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L695) **break_statement** `break;`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L698) **assignment_expression** `val = s->gzhead->name[s->gzindex++]`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L698) **update_expression** `s->gzindex++`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L699) **call_expression** `put_byte(s, val)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L700) **binary_expression** `val != 0`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L701) **binary_expression** `s->gzhead->hcrc && s->pending > beg`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L701) **binary_expression** `s->pending > beg`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L701) **if_statement** `if (s->gzhead->hcrc && s->pending > beg)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L702) **binary_expression** `s->pending_buf + beg`
- [L702–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L702-L703) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L702–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L702-L703) **call_expression** `crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L703) **binary_expression** `s->pending - beg`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L704) **binary_expression** `val == 0`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L704) **if_statement** `if (val == 0)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L705) **assignment_expression** `s->gzindex = 0`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L706) **assignment_expression** `s->status = COMMENT_STATE`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L710) **assignment_expression** `s->status = COMMENT_STATE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L712) **binary_expression** `s->status == COMMENT_STATE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L712) **if_statement** `if (s->status == COMMENT_STATE)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L713) **binary_expression** `s->gzhead->comment != NULL`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L713) **if_statement** `if (s->gzhead->comment != NULL)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L714) **init_declarator** `beg = s->pending`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L717) **do_statement** `do`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L718) **binary_expression** `s->pending == s->pending_buf_size`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L718) **if_statement** `if (s->pending == s->pending_buf_size)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L719) **binary_expression** `s->gzhead->hcrc && s->pending > beg`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L719) **binary_expression** `s->pending > beg`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L719) **if_statement** `if (s->gzhead->hcrc && s->pending > beg)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L720) **binary_expression** `s->pending_buf + beg`
- [L720–721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L720-L721) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L720–721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L720-L721) **call_expression** `crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L721) **binary_expression** `s->pending - beg`
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L722) **call_expression** `flush_pending(strm)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L723) **assignment_expression** `beg = s->pending`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L724) **binary_expression** `s->pending == s->pending_buf_size`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L724) **if_statement** `if (s->pending == s->pending_buf_size)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L725) **assignment_expression** `val = 1`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L726) **break_statement** `break;`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L729) **assignment_expression** `val = s->gzhead->comment[s->gzindex++]`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L729) **update_expression** `s->gzindex++`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L730) **call_expression** `put_byte(s, val)`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L731) **binary_expression** `val != 0`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L732) **binary_expression** `s->gzhead->hcrc && s->pending > beg`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L732) **binary_expression** `s->pending > beg`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L732) **if_statement** `if (s->gzhead->hcrc && s->pending > beg)`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L733) **binary_expression** `s->pending_buf + beg`
- [L733–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L733-L734) **assignment_expression** `strm->adler = crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L733–734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L733-L734) **call_expression** `crc32(strm->adler, s->pending_buf + beg, s->pending - beg)`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L734) **binary_expression** `s->pending - beg`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L735) **binary_expression** `val == 0`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L735) **if_statement** `if (val == 0)`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L736) **assignment_expression** `s->status = HCRC_STATE`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L739) **assignment_expression** `s->status = HCRC_STATE`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L741) **binary_expression** `s->status == HCRC_STATE`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L741) **if_statement** `if (s->status == HCRC_STATE)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L742) **if_statement** `if (s->gzhead->hcrc)`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L743) **binary_expression** `s->pending + 2`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L743) **binary_expression** `s->pending + 2 > s->pending_buf_size`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L743) **if_statement** `if (s->pending + 2 > s->pending_buf_size)`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L744) **call_expression** `flush_pending(strm)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L745) **binary_expression** `s->pending + 2`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L745) **binary_expression** `s->pending + 2 <= s->pending_buf_size`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L745) **if_statement** `if (s->pending + 2 <= s->pending_buf_size)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L746) **binary_expression** `strm->adler & 0xff`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L746) **call_expression** `(Byte)(strm->adler & 0xff)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L746) **call_expression** `put_byte(s, (Byte)(strm->adler & 0xff))`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L747) **binary_expression** `(strm->adler >> 8) & 0xff`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L747) **binary_expression** `strm->adler >> 8`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L747) **call_expression** `(Byte)((strm->adler >> 8) & 0xff)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L747) **call_expression** `put_byte(s, (Byte)((strm->adler >> 8) & 0xff))`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L748) **assignment_expression** `strm->adler = crc32(0L, Z_NULL, 0)`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L748) **call_expression** `crc32(0L, Z_NULL, 0)`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L749) **assignment_expression** `s->status = BUSY_STATE`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L753) **assignment_expression** `s->status = BUSY_STATE`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L758) **binary_expression** `s->pending != 0`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L758) **if_statement** `if (s->pending != 0)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L759) **call_expression** `flush_pending(strm)`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L760) **binary_expression** `strm->avail_out == 0`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L760) **if_statement** `if (strm->avail_out == 0)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L767) **assignment_expression** `s->last_flush = -1`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L768) **return_statement** `return Z_OK;`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L775) **binary_expression** `flush <= old_flush`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L775) **binary_expression** `strm->avail_in == 0`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L775) **binary_expression** `strm->avail_in == 0 && flush <= old_flush`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L775) **if_statement** `if (strm->avail_in == 0 && flush <= old_flush && flush != Z_FINISH)`
- [L775–776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L775-L776) **binary_expression** `strm->avail_in == 0 && flush <= old_flush && flush != Z_FINISH`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L776) **binary_expression** `flush != Z_FINISH`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L777) **call_expression** `ERR_RETURN(strm, Z_BUF_ERROR)`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L781) **binary_expression** `s->status == FINISH_STATE`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L781) **binary_expression** `s->status == FINISH_STATE && strm->avail_in != 0`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L781) **binary_expression** `strm->avail_in != 0`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L781) **if_statement** `if (s->status == FINISH_STATE && strm->avail_in != 0)`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L782) **call_expression** `ERR_RETURN(strm, Z_BUF_ERROR)`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L787) **binary_expression** `s->lookahead != 0`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L787) **binary_expression** `strm->avail_in != 0`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L787) **binary_expression** `strm->avail_in != 0 \|\| s->lookahead != 0`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L787) **if_statement** `if (strm->avail_in != 0 \|\| s->lookahead != 0 \|\| (flush != Z_NO_FLUSH && s->status != FINISH_STATE))`
- [L787–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L787-L788) **binary_expression** `strm->avail_in != 0 \|\| s->lookahead != 0 \|\| (flush != Z_NO_FLUSH && s->status != FINISH_STATE)`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L788) **binary_expression** `flush != Z_NO_FLUSH`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L788) **binary_expression** `flush != Z_NO_FLUSH && s->status != FINISH_STATE`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L788) **binary_expression** `s->status != FINISH_STATE`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L791) **assignment_expression** `bstate = (*(configuration_table[s->level].func))(s, flush)`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L791) **call_expression** `(*(configuration_table[s->level].func))(s, flush)`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L793) **binary_expression** `bstate == finish_done`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L793) **binary_expression** `bstate == finish_started`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L793) **binary_expression** `bstate == finish_started \|\| bstate == finish_done`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L793) **if_statement** `if (bstate == finish_started \|\| bstate == finish_done)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L794) **assignment_expression** `s->status = FINISH_STATE`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L796) **binary_expression** `bstate == finish_started`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L796) **binary_expression** `bstate == need_more`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L796) **binary_expression** `bstate == need_more \|\| bstate == finish_started`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L796) **if_statement** `if (bstate == need_more \|\| bstate == finish_started)`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L797) **binary_expression** `strm->avail_out == 0`
- [L797](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L797) **if_statement** `if (strm->avail_out == 0)`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L798) **assignment_expression** `s->last_flush = -1`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L800) **return_statement** `return Z_OK;`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L809) **binary_expression** `bstate == block_done`
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L809) **if_statement** `if (bstate == block_done)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L810) **binary_expression** `flush == Z_PARTIAL_FLUSH`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L810) **if_statement** `if (flush == Z_PARTIAL_FLUSH)`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L811) **call_expression** `_tr_align(s)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L813) **call_expression** `_tr_stored_block(s, (char*)0, 0L, 0)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L813) **cast_expression** `(char*)0`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L817) **binary_expression** `flush == Z_FULL_FLUSH`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L817) **if_statement** `if (flush == Z_FULL_FLUSH)`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L818) **call_expression** `CLEAR_HASH(s)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L821) **call_expression** `flush_pending(strm)`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L822) **binary_expression** `strm->avail_out == 0`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L822) **if_statement** `if (strm->avail_out == 0)`
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L823) **assignment_expression** `s->last_flush = -1`
- [L824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L824) **return_statement** `return Z_OK;`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L828) **binary_expression** `strm->avail_out > 0`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L828) **call_expression** `Assert(strm->avail_out > 0, "<string>")`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L830) **binary_expression** `flush != Z_FINISH`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L830) **if_statement** `if (flush != Z_FINISH)`
- [L830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L830) **return_statement** `return Z_OK;`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L831) **binary_expression** `s->wrap <= 0`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L831) **if_statement** `if (s->wrap <= 0)`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L831) **return_statement** `return Z_STREAM_END;`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L835) **binary_expression** `s->wrap == 2`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L835) **if_statement** `if (s->wrap == 2)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L836) **binary_expression** `strm->adler & 0xff`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L836) **call_expression** `(Byte)(strm->adler & 0xff)`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L836) **call_expression** `put_byte(s, (Byte)(strm->adler & 0xff))`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L837) **binary_expression** `(strm->adler >> 8) & 0xff`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L837) **binary_expression** `strm->adler >> 8`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L837) **call_expression** `(Byte)((strm->adler >> 8) & 0xff)`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L837) **call_expression** `put_byte(s, (Byte)((strm->adler >> 8) & 0xff))`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L838) **binary_expression** `(strm->adler >> 16) & 0xff`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L838) **binary_expression** `strm->adler >> 16`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L838) **call_expression** `(Byte)((strm->adler >> 16) & 0xff)`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L838) **call_expression** `put_byte(s, (Byte)((strm->adler >> 16) & 0xff))`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L839) **binary_expression** `(strm->adler >> 24) & 0xff`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L839) **binary_expression** `strm->adler >> 24`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L839) **call_expression** `(Byte)((strm->adler >> 24) & 0xff)`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L839) **call_expression** `put_byte(s, (Byte)((strm->adler >> 24) & 0xff))`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L840) **binary_expression** `strm->total_in & 0xff`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L840) **call_expression** `(Byte)(strm->total_in & 0xff)`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L840) **call_expression** `put_byte(s, (Byte)(strm->total_in & 0xff))`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L841) **binary_expression** `(strm->total_in >> 8) & 0xff`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L841) **binary_expression** `strm->total_in >> 8`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L841) **call_expression** `(Byte)((strm->total_in >> 8) & 0xff)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L841) **call_expression** `put_byte(s, (Byte)((strm->total_in >> 8) & 0xff))`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L842) **binary_expression** `(strm->total_in >> 16) & 0xff`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L842) **binary_expression** `strm->total_in >> 16`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L842) **call_expression** `(Byte)((strm->total_in >> 16) & 0xff)`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L842) **call_expression** `put_byte(s, (Byte)((strm->total_in >> 16) & 0xff))`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L843) **binary_expression** `(strm->total_in >> 24) & 0xff`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L843) **binary_expression** `strm->total_in >> 24`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L843) **call_expression** `(Byte)((strm->total_in >> 24) & 0xff)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L843) **call_expression** `put_byte(s, (Byte)((strm->total_in >> 24) & 0xff))`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L848) **binary_expression** `strm->adler >> 16`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L848) **call_expression** `(uInt)(strm->adler >> 16)`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L848) **call_expression** `putShortMSB(s, (uInt)(strm->adler >> 16))`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L849) **binary_expression** `strm->adler & 0xffff`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L849) **call_expression** `(uInt)(strm->adler & 0xffff)`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L849) **call_expression** `putShortMSB(s, (uInt)(strm->adler & 0xffff))`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L851) **call_expression** `flush_pending(strm)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L855) **assignment_expression** `s->wrap = -s->wrap`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L855) **binary_expression** `s->wrap > 0`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L855) **if_statement** `if (s->wrap > 0)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L855) **unary_expression** `-s->wrap`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L856) **binary_expression** `s->pending != 0`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L856) **conditional_expression** `s->pending != 0 ? Z_OK : Z_STREAM_END`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L856) **return_statement** `return s->pending != 0 ? Z_OK : Z_STREAM_END;`


### deflateEnd — [L860–888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L860-L888)

`int ZEXPORT deflateEnd (strm) z_streamp strm;`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L865) **binary_expression** `strm == Z_NULL`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L865) **binary_expression** `strm == Z_NULL \|\| strm->state == Z_NULL`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L865) **binary_expression** `strm->state == Z_NULL`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L865) **if_statement** `if (strm == Z_NULL \|\| strm->state == Z_NULL)`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ZLib/deflate.c#L865) **return_statement** `return Z_STREAM_ERROR;`
