# RanSource/Lib_Engine/Common/lua_tinker.h — part 1

[Back to file index](lua_tinker.h.md)

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L11) `new` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L13) `string.h` — external/unresolved


## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L10-L11) **preproc_def** `#define _LUA_TINKER_H_`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L18) **declaration** `void init(lua_State *L);`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L20) **declaration** `void init_s64(lua_State *L);`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L21) **declaration** `void init_u64(lua_State *L);`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L24) **declaration** `void dofile(lua_State *L, const char *filename);`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L25) **declaration** `void dostring(lua_State *L, const char* buff);`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L26) **declaration** `void dobuffer(lua_State *L, const char* buff, size_t sz, const char* source=NULL);`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L29) **declaration** `void enum_stack(lua_State *L);`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L30) **declaration** `int on_error(lua_State *L);`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L31) **declaration** `void print_error(lua_State *L, const char* fmt, ...);`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L34) **declaration** `int meta_get(lua_State *L);`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L35) **declaration** `int meta_set(lua_State *L);`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L36) **declaration** `void push_meta(lua_State *L, const char* name);`
- [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L39-L42) **struct_specifier** `lua_value`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L41) **field_declaration** `virtual void to_lua(lua_State *L) = 0;`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L45) **struct_specifier** `class_name`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L46) **struct_specifier** `table`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L48) **struct_specifier** `if_`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L49) **struct_specifier** `if_<true, A, B>`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L49) **type_definition** `typedef A type;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L50) **struct_specifier** `if_<false, A, B>`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L50) **type_definition** `typedef B type;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L53) **field_declaration** `static const bool value = false;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L53) **struct_specifier** `is_ptr`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L55) **field_declaration** `static const bool value = true;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L55) **struct_specifier** `is_ptr<A*>`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L58) **field_declaration** `static const bool value = false;`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L58) **struct_specifier** `is_ref`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L60) **field_declaration** `static const bool value = true;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L60) **struct_specifier** `is_ref<A&>`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L63) **struct_specifier** `remove_const`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L63) **type_definition** `typedef A type;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L65) **struct_specifier** `remove_const<const A>`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L65) **type_definition** `typedef A type;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L68) **struct_specifier** `base_type`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L68) **type_definition** `typedef A type;`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L70) **struct_specifier** `base_type<A*>`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L70) **type_definition** `typedef A type;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L72) **struct_specifier** `base_type<A&>`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L72) **type_definition** `typedef A type;`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L75) **struct_specifier** `class_type`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L75) **type_definition** `typedef typename remove_const<typename base_type<A>::type>::type type;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L78) **field_declaration** `static const bool value = true;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L78) **struct_specifier** `is_obj`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L79) **field_declaration** `static const bool value = false;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L79) **struct_specifier** `is_obj<char>`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L80) **field_declaration** `static const bool value = false;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L80) **struct_specifier** `is_obj<unsigned char>`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L81) **field_declaration** `static const bool value = false;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L81) **struct_specifier** `is_obj<short>`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L82) **field_declaration** `static const bool value = false;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L82) **struct_specifier** `is_obj<unsigned short>`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L83) **field_declaration** `static const bool value = false;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L83) **struct_specifier** `is_obj<long>`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L84) **field_declaration** `static const bool value = false;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L84) **struct_specifier** `is_obj<unsigned long>`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L85) **field_declaration** `static const bool value = false;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L85) **struct_specifier** `is_obj<int>`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L86) **field_declaration** `static const bool value = false;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L86) **struct_specifier** `is_obj<unsigned int>`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L87) **field_declaration** `static const bool value = false;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L87) **struct_specifier** `is_obj<float>`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L88) **field_declaration** `static const bool value = false;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L88) **struct_specifier** `is_obj<double>`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L89) **field_declaration** `static const bool value = false;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L89) **struct_specifier** `is_obj<char*>`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L90) **field_declaration** `static const bool value = false;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L90) **struct_specifier** `is_obj<const char*>`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L91) **field_declaration** `static const bool value = false;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L91) **struct_specifier** `is_obj<bool>`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L92) **field_declaration** `static const bool value = false;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L92) **struct_specifier** `is_obj<lua_value*>`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L93) **field_declaration** `static const bool value = false;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L93) **struct_specifier** `is_obj<long long>`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L94) **field_declaration** `static const bool value = false;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L94) **struct_specifier** `is_obj<unsigned long long>`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L95) **field_declaration** `static const bool value = false;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L95) **struct_specifier** `is_obj<table>`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L98) **enumerator** `no = 1`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L98) **enumerator** `yes = 2`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L99) **type_definition** `typedef char (& no_type )[no];`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L100) **type_definition** `typedef char (& yes_type)[yes];`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L102) **declaration** `int_conv_type(int);`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L102) **struct_specifier** `int_conv_type`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L104) **declaration** `no_type int_conv_tester (...);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L105) **declaration** `yes_type int_conv_tester (int_conv_type);`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L107) **declaration** `no_type vfnd_ptr_tester (const volatile char *);`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L108) **declaration** `no_type vfnd_ptr_tester (const volatile short *);`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L109) **declaration** `no_type vfnd_ptr_tester (const volatile int *);`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L110) **declaration** `no_type vfnd_ptr_tester (const volatile long *);`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L111) **declaration** `no_type vfnd_ptr_tester (const volatile double *);`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L112) **declaration** `no_type vfnd_ptr_tester (const volatile float *);`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L113) **declaration** `no_type vfnd_ptr_tester (const volatile bool *);`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L114) **declaration** `yes_type vfnd_ptr_tester (const volatile void *);`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L116) **declaration** `T* add_ptr(T&);`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L118) **struct_specifier** `bool_to_yesno`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L118) **type_definition** `typedef no_type type;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L119) **struct_specifier** `bool_to_yesno<true>`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L119) **type_definition** `typedef yes_type type;`
- [L122–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L122-L126) **struct_specifier** `is_enum`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L124) **field_declaration** `static T arg;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L125) **field_declaration** `static const bool value = ( (sizeof(int_conv_tester(arg)) == sizeof(yes_type)) && (sizeof(vfnd_ptr_tester(add_ptr(arg))) == sizeof(yes_type)) );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L131) **struct_specifier** `void2val`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L133) **struct_specifier** `void2ptr`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L135) **struct_specifier** `void2ref`
- [L138–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L138-L150) **struct_specifier** `void2type`
- [L152–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L152-L157) **struct_specifier** `user`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L156) **field_declaration** `void* m_p;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L160) **struct_specifier** `user2type`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163) **struct_specifier** `lua2enum`
- [L166–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L166-L177) **struct_specifier** `lua2object`
- [L189–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L189-L209) **struct_specifier** `val2user`
- [L212–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L212-L215) **struct_specifier** `ptr2user`
- [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L218-L221) **struct_specifier** `ref2user`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L225) **struct_specifier** `val2lua`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) **struct_specifier** `ptr2lua`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L229) **struct_specifier** `ref2lua`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L232) **struct_specifier** `enum2lua`
- [L235–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L235-L250) **struct_specifier** `object2lua`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L272) **declaration** `char* read(lua_State *L, int index);`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L273) **declaration** `const char* read(lua_State *L, int index);`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L274) **declaration** `char read(lua_State *L, int index);`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L275) **declaration** `unsigned char read(lua_State *L, int index);`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L276) **declaration** `short read(lua_State *L, int index);`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L277) **declaration** `unsigned short read(lua_State *L, int index);`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L278) **declaration** `long read(lua_State *L, int index);`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L279) **declaration** `unsigned long read(lua_State *L, int index);`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L280) **declaration** `int read(lua_State *L, int index);`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L281) **declaration** `unsigned int read(lua_State *L, int index);`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L282) **declaration** `float read(lua_State *L, int index);`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L283) **declaration** `double read(lua_State *L, int index);`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L284) **declaration** `bool read(lua_State *L, int index);`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L285) **declaration** `void read(lua_State *L, int index);`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L286) **declaration** `long long read(lua_State *L, int index);`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L287) **declaration** `unsigned long long read(lua_State *L, int index);`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L288) **declaration** `table read(lua_State *L, int index);`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L294) **declaration** `void push(lua_State *L, char ret);`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L295) **declaration** `void push(lua_State *L, unsigned char ret);`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L296) **declaration** `void push(lua_State *L, short ret);`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L297) **declaration** `void push(lua_State *L, unsigned short ret);`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L298) **declaration** `void push(lua_State *L, long ret);`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L299) **declaration** `void push(lua_State *L, unsigned long ret);`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L300) **declaration** `void push(lua_State *L, int ret);`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L301) **declaration** `void push(lua_State *L, unsigned int ret);`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L302) **declaration** `void push(lua_State *L, float ret);`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L303) **declaration** `void push(lua_State *L, double ret);`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L304) **declaration** `void push(lua_State *L, char* ret);`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L305) **declaration** `void push(lua_State *L, const char* ret);`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L306) **declaration** `void push(lua_State *L, bool ret);`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L307) **declaration** `void push(lua_State *L, lua_value* ret);`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L308) **declaration** `void push(lua_State *L, long long ret);`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L309) **declaration** `void push(lua_State *L, unsigned long long ret);`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L310) **declaration** `void push(lua_State *L, table ret);`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L316) **declaration** `void pop(lua_State *L);`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L317) **declaration** `table pop(lua_State *L);`
- [L321–324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L321-L324) **struct_specifier** `functor`
- [L327–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L327-L330) **struct_specifier** `functor<RVal,T1,T2,T3,T4>`
- [L333–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L333-L336) **struct_specifier** `functor<RVal,T1,T2,T3>`
- [L339–342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L339-L342) **struct_specifier** `functor<RVal,T1,T2>`
- [L345–348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L345-L348) **struct_specifier** `functor<RVal,T1>`
- [L351–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L351-L354) **struct_specifier** `functor<RVal>`
- [L358–361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L358-L361) **struct_specifier** `functor<void, T1, T2, T3, T4, T5>`
- [L364–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L364-L367) **struct_specifier** `functor<void, T1, T2, T3, T4>`
- [L370–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L370-L373) **struct_specifier** `functor<void, T1, T2, T3>`
- [L376–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L376-L379) **struct_specifier** `functor<void, T1, T2>`
- [L382–385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L382-L385) **struct_specifier** `functor<void, T1>`
- [L388–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L388-L391) **struct_specifier** `functor<void>`
- [L395–398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L395-L398) **struct_specifier** `functor<int, lua_State*, T1>`
- [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L401-L404) **struct_specifier** `functor<int,lua_State*>`
- [L444–448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L444-L448) **struct_specifier** `var_base`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L446) **field_declaration** `virtual void get(lua_State *L) = 0;`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L447) **field_declaration** `virtual void set(lua_State *L) = 0;`
- [L451–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L451-L474) **struct_specifier** `mem_var`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L453) **field_declaration** `V T::*_var;`
- [L478–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L478-L481) **struct_specifier** `mem_functor`
- [L484–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L484-L487) **struct_specifier** `mem_functor<RVal,T,T1,T2,T3,T4>`
- [L490–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L490-L493) **struct_specifier** `mem_functor<RVal,T,T1,T2,T3>`
- [L496–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L496-L499) **struct_specifier** `mem_functor<RVal,T,T1, T2>`
- [L502–505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L502-L505) **struct_specifier** `mem_functor<RVal,T,T1>`
- [L508–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L508-L511) **struct_specifier** `mem_functor<RVal,T>`
- [L515–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L515-L518) **struct_specifier** `mem_functor<void,T,T1,T2,T3,T4,T5>`
- [L521–524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L521-L524) **struct_specifier** `mem_functor<void,T,T1,T2,T3,T4>`
- [L527–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L527-L530) **struct_specifier** `mem_functor<void,T,T1,T2,T3>`
- [L533–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L533-L536) **struct_specifier** `mem_functor<void,T,T1,T2>`
- [L539–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L539-L542) **struct_specifier** `mem_functor<void,T,T1>`
- [L545–548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L545-L548) **struct_specifier** `mem_functor<void,T>`
- [L552–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L552-L555) **struct_specifier** `mem_functor<int,T,lua_State*,T1>`
- [L558–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L558-L561) **struct_specifier** `mem_functor<int,T,lua_State*>`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L831) **declaration** `int meta_get(lua_State *L);`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L832) **declaration** `int meta_set(lua_State *L);`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L833) **declaration** `void push_meta(lua_State *L, const char* name);`
- [L923–939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L923-L939) **struct_specifier** `class_name`
- [L942–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L942-L983) **struct_specifier** `table_obj`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L944) **declaration** `table_obj(lua_State* L, int index);`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L945) **declaration** `~table_obj();`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L947) **field_declaration** `void inc_ref();`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L948) **field_declaration** `void dec_ref();`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L950) **field_declaration** `bool validate();`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L979) **field_declaration** `lua_State* m_L;`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L980) **field_declaration** `int m_index;`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L981) **field_declaration** `const void* m_pointer;`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L982) **field_declaration** `int m_ref;`
- [L986–1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L986-L1007) **struct_specifier** `table`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L988) **declaration** `table(lua_State* L);`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L989) **declaration** `table(lua_State* L, int index);`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L990) **declaration** `table(lua_State* L, const char* name);`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L991) **declaration** `table(const table& input);`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L992) **declaration** `~table();`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L1006) **field_declaration** `table_obj* m_obj;`


## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L9) `#if !defined(_LUA_TINKER_H_)`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L10) `#define _LUA_TINKER_H_`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L456) `#ifdef _MSC_VER`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L458) `#else`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L471) `#endif`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L931) `#ifdef _MSC_VER`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L933) `#else`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L935) `#endif`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L1011) `#endif`


## Function list
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L131) `static T invoke(void* input)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L133) `static T* invoke(void* input)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L135) `static T& invoke(void* input)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L140–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L140-L149) `static T invoke(void* ptr)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L154) `user(void* p) : m_p(p)` → [`user`](../../../symbols/12.md#sym-12dea96fec20593566ab75692c9949596833adc9)
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L155) `virtual ~user()` → [`~user`](../../../symbols/5c.md#sym-5c268317c82bf0d74a7c4a7aaf77ae84442339bb)
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L160) `static T invoke(lua_State *L, int index)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163) `static T invoke(lua_State *L, int index)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L168–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L168-L176) `static T invoke(lua_State *L, int index)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L180–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L180-L186) `T lua2type(lua_State *L, int index)` → [`lua2type`](../../../symbols/d8.md#sym-d80eb1281283ead43058ad2d8a2262abe33b6fde)
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L191) `val2user() : user(new T)` → [`val2user`](../../../symbols/c4.md#sym-c47a5be4eecb4a637a86ed9083a6f0d530920a8d)
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L194) `val2user(T1 t1) : user(new T(t1))` → [`val2user`](../../../symbols/c4.md#sym-c47a5be4eecb4a637a86ed9083a6f0d530920a8d)
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L197) `val2user(T1 t1, T2 t2) : user(new T(t1, t2))` → [`val2user`](../../../symbols/c4.md#sym-c47a5be4eecb4a637a86ed9083a6f0d530920a8d)
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L200) `val2user(T1 t1, T2 t2, T3 t3) : user(new T(t1, t2, t3))` → [`val2user`](../../../symbols/c4.md#sym-c47a5be4eecb4a637a86ed9083a6f0d530920a8d)
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L203) `val2user(T1 t1, T2 t2, T3 t3, T4 t4) : user(new T(t1, t2, t3,t4))` → [`val2user`](../../../symbols/c4.md#sym-c47a5be4eecb4a637a86ed9083a6f0d530920a8d)
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L206) `val2user(T1 t1, T2 t2, T3 t3, T4 t4, T5 t5) : user(new T(t1, t2, t3,t4,t5))` → [`val2user`](../../../symbols/c4.md#sym-c47a5be4eecb4a637a86ed9083a6f0d530920a8d)
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L208) `~val2user()` → [`~val2user`](../../../symbols/25.md#sym-2533fe41a032f54b5c081dd3989d23c48d98ee99)
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L214) `ptr2user(T* t) : user((void*)t)` → [`ptr2user`](../../../symbols/66.md#sym-6633bb50144bc612d10988eef31ba0fdc03d9dd2)
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L220) `ref2user(T& t) : user(&t)` → [`ref2user`](../../../symbols/43.md#sym-43d26e8d6bf7aa862cb91bed91e9ae94c1698a37)
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L225) `static void invoke(lua_State *L, T& input)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) `static void invoke(lua_State *L, T* input)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L229) `static void invoke(lua_State *L, T& input)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L232) `static void invoke(lua_State *L, T val)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L237–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L237-L249) `static void invoke(lua_State *L, T val)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L253–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L253-L259) `void type2lua(lua_State *L, T val)` → [`type2lua`](../../../symbols/a8.md#sym-a8c9dc5dab3243865d04d44d8c8e38727d66f40b)
- [L263–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L263-L266) `T upvalue_(lua_State *L)` → [`upvalue_`](../../../symbols/5e.md#sym-5e4bd2316873f48d28ef32ef8de5d953d7ce4ea2)
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L270) `T read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L292) `void push(lua_State *L, T ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L314) `T pop(lua_State *L)` → [`pop`](../../../symbols/4f.md#sym-4f197c99a78b8411f1cf48ab409a0a6d176b99b7)
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L353) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L384) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L390) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L397) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L403) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L408–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L408-L411) `void push_functor(lua_State *L, RVal (*func)())` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L414–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L414-L417) `void push_functor(lua_State *L, RVal (*func)(T1))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L420–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L420-L423) `void push_functor(lua_State *L, RVal (*func)(T1,T2))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L426–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L426-L429) `void push_functor(lua_State *L, RVal (*func)(T1,T2,T3))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L432–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L432-L435) `void push_functor(lua_State *L, RVal (*func)(T1,T2,T3,T4))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L438–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L438-L441) `void push_functor(lua_State *L, RVal (*func)(T1,T2,T3,T4,T5))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L454) `mem_var(V T::*val) : _var(val)` → [`mem_var`](../../../symbols/b5.md#sym-b5ea13bb0b7074d4f147ce8c90795b2994cad6bd)
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L457) `void get(lua_State *L)` → [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L459–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L459-L470) `void get(lua_State *L)` → [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L473) `void set(lua_State *L)` → [`set`](../../../symbols/65.md#sym-65c10dc3549fe07424148a8a4790a3341ecbc253)
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) `static int invoke(lua_State *L)` → [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5)
- [L565–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L565-L568) `void push_functor(lua_State *L, RVal (T::*func)())` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L571–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L571-L574) `void push_functor(lua_State *L, RVal (T::*func)() const)` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L577–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L577-L580) `void push_functor(lua_State *L, RVal (T::*func)(T1))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L583–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L583-L586) `void push_functor(lua_State *L, RVal (T::*func)(T1) const)` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L589–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L589-L592) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L595–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L595-L598) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2) const)` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L601–604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L601-L604) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L607–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L607-L610) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3) const)` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L613–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L613-L616) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L619–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L619-L622) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4) const)` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L625–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L625-L628) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4,T5))` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L631–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L631-L634) `void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4,T5) const)` → [`push_functor`](../../../symbols/16.md#sym-1617c44a60b1a2d0f25dd3dd100de46cb5d2c834)
- [L638–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L638-L645) `int constructor(lua_State *L)` → [`constructor`](../../../symbols/8a.md#sym-8a1c1339801686eb9bf9a9ac5b4719b8c8b8fc9b)
- [L648–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L648-L655) `int constructor(lua_State *L)` → [`constructor`](../../../symbols/8a.md#sym-8a1c1339801686eb9bf9a9ac5b4719b8c8b8fc9b)
- [L658–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L658-L665) `int constructor(lua_State *L)` → [`constructor`](../../../symbols/8a.md#sym-8a1c1339801686eb9bf9a9ac5b4719b8c8b8fc9b)
- [L668–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L668-L675) `int constructor(lua_State *L)` → [`constructor`](../../../symbols/8a.md#sym-8a1c1339801686eb9bf9a9ac5b4719b8c8b8fc9b)
- [L678–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L678-L685) `int constructor(lua_State *L)` → [`constructor`](../../../symbols/8a.md#sym-8a1c1339801686eb9bf9a9ac5b4719b8c8b8fc9b)
- [L688–695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L688-L695) `int constructor(lua_State *L)` → [`constructor`](../../../symbols/8a.md#sym-8a1c1339801686eb9bf9a9ac5b4719b8c8b8fc9b)
- [L699–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L699-L703) `int destroyer(lua_State *L)` → [`destroyer`](../../../symbols/f6.md#sym-f68ed9945a9f192fc7d1c2aa637eef40b7139761)
- [L707–713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L707-L713) `void def(lua_State* L, const char* name, F func)` → [`def`](../../../symbols/58.md#sym-589c22335a381f122d129225f5c0ba3056ed5811)
- [L717–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L717-L722) `void set(lua_State* L, const char* name, T object)` → [`set`](../../../symbols/65.md#sym-65c10dc3549fe07424148a8a4790a3341ecbc253)
- [L725–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L725-L730) `T get(lua_State* L, const char* name)` → [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L733–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L733-L736) `void decl(lua_State* L, const char* name, T object)` → [`decl`](../../../symbols/33.md#sym-33d13c47148d6513c39fcbed735a1945c52c1844)
- [L740–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L740-L759) `RVal call(lua_State* L, const char* name)` → [`call`](../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L762–781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L762-L781) `RVal call(lua_State* L, const char* name, T1 arg)` → [`call`](../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L784–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L784-L804) `RVal call(lua_State* L, const char* name, T1 arg1, T2 arg2)` → [`call`](../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L807–828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L807-L828) `RVal call(lua_State* L, const char* name, T1 arg1, T2 arg2, T3 arg3)` → [`call`](../../../symbols/bc.md#sym-bc8d8647b02deea0ab3e715c220d041ee78cc19d)
- [L837–861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L837-L861) `void class_add(lua_State* L, const char* name)` → [`class_add`](../../../symbols/32.md#sym-3202c56c6239dad009c5a6fda1d55eda9ef04826)
- [L865–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L865-L875) `void class_inh(lua_State* L)` → [`class_inh`](../../../symbols/e3.md#sym-e3f06e66ecc9974a6431233c31461c9db3fd42c8)
- [L879–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L879-L891) `void class_con(lua_State* L,F func)` → [`class_con`](../../../symbols/3f.md#sym-3ffe7e4a73c85b10d4322068b40fa714f35cdbab)
- [L895–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L895-L906) `void class_def(lua_State* L, const char* name, F func)` → [`class_def`](../../../symbols/9a.md#sym-9a55980270ea60774ac72b4eeac8e7cc9153ef47)
- [L910–920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L910-L920) `void class_mem(lua_State* L, const char* name, VAR BASE::*val)` → [`class_mem`](../../../symbols/d4.md#sym-d4a3ab2f99a3329d1c027699916685b0fa556891)
- [L926–938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L926-L938) `static const char* name(const char* name = NULL)` → [`name`](../../../symbols/6a.md#sym-6ae999552a0d2dca14d62e2bc8b764d377b1dd6c)
- [L953–961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L953-L961) `void set(const char* name, T object)` → [`set`](../../../symbols/65.md#sym-65c10dc3549fe07424148a8a4790a3341ecbc253)
- [L964–977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L964-L977) `T get(const char* name)` → [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)
- [L995–998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L995-L998) `void set(const char* name, T object)` → [`set`](../../../symbols/65.md#sym-65c10dc3549fe07424148a8a4790a3341ecbc253)
- [L1001–1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L1001-L1004) `T get(const char* name)` → [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5)


### invoke — [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L131)

`static T invoke(void* input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L131) **cast_expression** `(T*)input`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L131) **return_statement** `return *(T*)input;`


### invoke — [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L133)

`static T* invoke(void* input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L133) **cast_expression** `(T*)input`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L133) **return_statement** `return (T*)input;`


### invoke — [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L135)

`static T& invoke(void* input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L135) **cast_expression** `(T*)input`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L135) **return_statement** `return *(T*)input;`


### invoke — [L140–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L140-L149)

`static T invoke(void* ptr)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L142-L148) **call_expression** `if_<is_ptr<T>::value ,void2ptr<typename base_type<T>::type> ,typename if_<is_ref<T>::value ,void2ref<typename base_type<T>::type> ,void2val<typename base_type<T>::type> >::type >::type::invoke(ptr)`
- [L142–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L142-L148) **return_statement** `return if_<is_ptr<T>::value ,void2ptr<typename base_type<T>::type> ,typename if_<is_ref<T>::value ,void2ref<typename base_type<T>::type> ,void2val<typename base_type<T>::type> >::type >::type::invoke(ptr);`


### user — [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L154)

`user(void* p) : m_p(p)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### ~user — [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L155)

`virtual ~user()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### invoke — [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L160)

`static T invoke(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L160) **call_expression** `lua_touserdata(L, index)`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L160) **call_expression** `void2type<T>::invoke(lua_touserdata(L, index))`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L160) **return_statement** `return void2type<T>::invoke(lua_touserdata(L, index));`


### invoke — [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163)

`static T invoke(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163) **call_expression** `lua_tonumber(L, index)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163) **cast_expression** `(T)(int)lua_tonumber(L, index)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163) **cast_expression** `(int)lua_tonumber(L, index)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L163) **return_statement** `return (T)(int)lua_tonumber(L, index);`


### invoke — [L168–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L168-L176)

`static T invoke(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L170) **call_expression** `lua_isuserdata(L,index)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L170) **if_statement** `if(!lua_isuserdata(L,index))`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L170) **unary_expression** `!lua_isuserdata(L,index)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L172) **call_expression** `lua_pushstring(L, "<string>")`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L173) **call_expression** `lua_error(L)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L175) **call_expression** `user2type<user*>::invoke(L,index)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L175) **call_expression** `void2type<T>::invoke(user2type<user*>::invoke(L,index)->m_p)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L175) **return_statement** `return void2type<T>::invoke(user2type<user*>::invoke(L,index)->m_p);`


### lua2type — [L180–186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L180-L186)

`T lua2type(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L182-L185) **call_expression** `if_<is_enum<T>::value ,lua2enum<T> ,lua2object<T> >::type::invoke(L, index)`
- [L182–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L182-L185) **return_statement** `return if_<is_enum<T>::value ,lua2enum<T> ,lua2object<T> >::type::invoke(L, index);`


### val2user — [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L191)

`val2user() : user(new T)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L191) **new_expression** `new T`


### val2user — [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L194)

`val2user(T1 t1) : user(new T(t1))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L194) **new_expression** `new T(t1)`


### val2user — [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L197)

`val2user(T1 t1, T2 t2) : user(new T(t1, t2))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L197) **new_expression** `new T(t1, t2)`


### val2user — [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L200)

`val2user(T1 t1, T2 t2, T3 t3) : user(new T(t1, t2, t3))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L200) **new_expression** `new T(t1, t2, t3)`


### val2user — [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L203)

`val2user(T1 t1, T2 t2, T3 t3, T4 t4) : user(new T(t1, t2, t3,t4))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L203) **new_expression** `new T(t1, t2, t3,t4)`


### val2user — [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L206)

`val2user(T1 t1, T2 t2, T3 t3, T4 t4, T5 t5) : user(new T(t1, t2, t3,t4,t5))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L206) **new_expression** `new T(t1, t2, t3,t4,t5)`


### ~val2user — [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L208)

`~val2user()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L208) **cast_expression** `(T*)m_p`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L208) **delete_expression** `delete ((T*)m_p)`


### ptr2user — [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L214)

`ptr2user(T* t) : user((void*)t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L214) **cast_expression** `(void*)t`


### ref2user — [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L220)

`ref2user(T& t) : user(&t)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### invoke — [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L225)

`static void invoke(lua_State *L, T& input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L225) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L225) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>(input)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L225) **sizeof_expression** `sizeof(val2user<T>)`


### invoke — [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227)

`static void invoke(lua_State *L, T* input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) **call_expression** `lua_newuserdata(L, sizeof(ptr2user<T>))`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) **call_expression** `lua_pushnil(L)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) **if_statement** `if(input)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) **new_expression** `new(lua_newuserdata(L, sizeof(ptr2user<T>))) ptr2user<T>(input)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L227) **sizeof_expression** `sizeof(ptr2user<T>)`


### invoke — [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L229)

`static void invoke(lua_State *L, T& input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L229) **call_expression** `lua_newuserdata(L, sizeof(ref2user<T>))`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L229) **new_expression** `new(lua_newuserdata(L, sizeof(ref2user<T>))) ref2user<T>(input)`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L229) **sizeof_expression** `sizeof(ref2user<T>)`


### invoke — [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L232)

`static void invoke(lua_State *L, T val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L232) **call_expression** `lua_pushnumber(L, (int)val)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L232) **cast_expression** `(int)val`


### invoke — [L237–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L237-L249)

`static void invoke(lua_State *L, T val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L239–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L239-L245) **call_expression** `if_<is_ptr<T>::value ,ptr2lua<typename base_type<T>::type> ,typename if_<is_ref<T>::value ,ref2lua<typename base_type<T>::type> ,val2lua<typename base_type<T>::type> >::type >::type::invoke(L, val)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L247) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L247) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L248) **call_expression** `lua_setmetatable(L, -2)`


### type2lua — [L253–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L253-L259)

`void type2lua(lua_State *L, T val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L255–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L255-L258) **call_expression** `if_<is_enum<T>::value ,enum2lua<T> ,object2lua<T> >::type::invoke(L, val)`


### upvalue_ — [L263–266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L263-L266)

`T upvalue_(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L265) **call_expression** `lua_upvalueindex(1)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L265) **call_expression** `user2type<T>::invoke(L, lua_upvalueindex(1))`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L265) **return_statement** `return user2type<T>::invoke(L, lua_upvalueindex(1));`


### read — [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L270)

`T read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L270) **call_expression** `lua2type<T>(L, index)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L270) **return_statement** `return lua2type<T>(L, index);`


### push — [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L292)

`void push(lua_State *L, T ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L292) **call_expression** `type2lua<T>(L, ret)`


### pop — [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L314)

`T pop(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L314) **call_expression** `lua_pop(L, 1)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L314) **call_expression** `read<T>(L, -1)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L314) **init_declarator** `t = read<T>(L, -1)`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L314) **return_statement** `return t;`


### invoke — [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `push(L,upvalue_<RVal(*)(T1,T2,T3,T4,T5)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3),read<T4>(L,4),read<T5>(L,5)))`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `read<T1>(L,1)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `read<T2>(L,2)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `read<T3>(L,3)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `read<T4>(L,4)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `read<T5>(L,5)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `upvalue_<RVal(*)(T1,T2,T3,T4,T5)>(L)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **call_expression** `upvalue_<RVal(*)(T1,T2,T3,T4,T5)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3),read<T4>(L,4),read<T5>(L,5))`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L323) **return_statement** `return 1;`


### invoke — [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `push(L,upvalue_<RVal(*)(T1,T2,T3,T4)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3),read<T4>(L,4)))`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `read<T1>(L,1)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `read<T2>(L,2)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `read<T3>(L,3)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `read<T4>(L,4)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `upvalue_<RVal(*)(T1,T2,T3,T4)>(L)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **call_expression** `upvalue_<RVal(*)(T1,T2,T3,T4)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3),read<T4>(L,4))`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L329) **return_statement** `return 1;`


### invoke — [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **call_expression** `push(L,upvalue_<RVal(*)(T1,T2,T3)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3)))`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **call_expression** `read<T1>(L,1)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **call_expression** `read<T2>(L,2)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **call_expression** `read<T3>(L,3)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **call_expression** `upvalue_<RVal(*)(T1,T2,T3)>(L)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **call_expression** `upvalue_<RVal(*)(T1,T2,T3)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3))`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L335) **return_statement** `return 1;`


### invoke — [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) **call_expression** `push(L,upvalue_<RVal(*)(T1,T2)>(L)(read<T1>(L,1),read<T2>(L,2)))`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) **call_expression** `read<T1>(L,1)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) **call_expression** `read<T2>(L,2)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) **call_expression** `upvalue_<RVal(*)(T1,T2)>(L)`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) **call_expression** `upvalue_<RVal(*)(T1,T2)>(L)(read<T1>(L,1),read<T2>(L,2))`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L341) **return_statement** `return 1;`


### invoke — [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347) **call_expression** `push(L,upvalue_<RVal(*)(T1)>(L)(read<T1>(L,1)))`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347) **call_expression** `read<T1>(L,1)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347) **call_expression** `upvalue_<RVal(*)(T1)>(L)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347) **call_expression** `upvalue_<RVal(*)(T1)>(L)(read<T1>(L,1))`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L347) **return_statement** `return 1;`


### invoke — [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L353)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L353) **call_expression** `push(L,upvalue_<RVal(*)()>(L)())`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L353) **call_expression** `upvalue_<RVal(*)()>(L)`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L353) **call_expression** `upvalue_<RVal(*)()>(L)()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L353) **return_statement** `return 1;`


### invoke — [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `read<T1>(L,1)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `read<T2>(L,2)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `read<T3>(L,3)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `read<T4>(L,4)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `read<T5>(L,5)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `upvalue_<void(*)(T1,T2,T3,T4,T5)>(L)`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **call_expression** `upvalue_<void(*)(T1,T2,T3,T4,T5)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3),read<T4>(L,4),read<T5>(L,5))`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L360) **return_statement** `return 0;`


### invoke — [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **call_expression** `read<T1>(L,1)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **call_expression** `read<T2>(L,2)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **call_expression** `read<T3>(L,3)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **call_expression** `read<T4>(L,4)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **call_expression** `upvalue_<void(*)(T1,T2,T3,T4)>(L)`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **call_expression** `upvalue_<void(*)(T1,T2,T3,T4)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3),read<T4>(L,4))`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L366) **return_statement** `return 0;`


### invoke — [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) **call_expression** `read<T1>(L,1)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) **call_expression** `read<T2>(L,2)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) **call_expression** `read<T3>(L,3)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) **call_expression** `upvalue_<void(*)(T1,T2,T3)>(L)`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) **call_expression** `upvalue_<void(*)(T1,T2,T3)>(L)(read<T1>(L,1),read<T2>(L,2),read<T3>(L,3))`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L372) **return_statement** `return 0;`


### invoke — [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378) **call_expression** `read<T1>(L,1)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378) **call_expression** `read<T2>(L,2)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378) **call_expression** `upvalue_<void(*)(T1,T2)>(L)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378) **call_expression** `upvalue_<void(*)(T1,T2)>(L)(read<T1>(L,1),read<T2>(L,2))`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L378) **return_statement** `return 0;`


### invoke — [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L384)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L384) **call_expression** `read<T1>(L,1)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L384) **call_expression** `upvalue_<void(*)(T1)>(L)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L384) **call_expression** `upvalue_<void(*)(T1)>(L)(read<T1>(L,1))`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L384) **return_statement** `return 0;`


### invoke — [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L390)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L390) **call_expression** `upvalue_<void(*)()>(L)`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L390) **call_expression** `upvalue_<void(*)()>(L)()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L390) **return_statement** `return 0;`


### invoke — [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L397)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L397) **call_expression** `read<T1>(L,1)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L397) **call_expression** `upvalue_<int(*)(lua_State*,T1)>(L)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L397) **call_expression** `upvalue_<int(*)(lua_State*,T1)>(L)(L,read<T1>(L,1))`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L397) **return_statement** `return upvalue_<int(*)(lua_State*,T1)>(L)(L,read<T1>(L,1));`


### invoke — [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L403)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L403) **call_expression** `upvalue_<int(*)(lua_State*)>(L)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L403) **call_expression** `upvalue_<int(*)(lua_State*)>(L)(L)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L403) **return_statement** `return upvalue_<int(*)(lua_State*)>(L)(L);`


### push_functor — [L408–411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L408-L411)

`void push_functor(lua_State *L, RVal (*func)())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L410) **call_expression** `lua_pushcclosure(L, functor<RVal>::invoke, 1)`


### push_functor — [L414–417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L414-L417)

`void push_functor(lua_State *L, RVal (*func)(T1))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L416) **call_expression** `lua_pushcclosure(L, functor<RVal,T1>::invoke, 1)`


### push_functor — [L420–423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L420-L423)

`void push_functor(lua_State *L, RVal (*func)(T1,T2))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L422) **call_expression** `lua_pushcclosure(L, functor<RVal,T1,T2>::invoke, 1)`


### push_functor — [L426–429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L426-L429)

`void push_functor(lua_State *L, RVal (*func)(T1,T2,T3))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L428) **call_expression** `lua_pushcclosure(L, functor<RVal,T1,T2,T3>::invoke, 1)`


### push_functor — [L432–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L432-L435)

`void push_functor(lua_State *L, RVal (*func)(T1,T2,T3,T4))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L434) **call_expression** `lua_pushcclosure(L, functor<RVal,T1,T2,T3,T4>::invoke, 1)`


### push_functor — [L438–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L438-L441)

`void push_functor(lua_State *L, RVal (*func)(T1,T2,T3,T4,T5))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L440) **call_expression** `lua_pushcclosure(L, functor<RVal,T1,T2,T3,T4,T5>::invoke, 1)`


### mem_var — [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L454)

`mem_var(V T::*val) : _var(val)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### get — [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L457)

`void get(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L457) **binary_expression** `read<T*>(L,1)->*(_var)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L457) **call_expression** `push<if_<is_obj<V>::value,V&,V>::type>(L, read<T*>(L,1)->*(_var))`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L457) **call_expression** `read<T*>(L,1)`


### get — [L459–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L459-L470)

`void get(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L461) **if_statement** `if (is_obj<V>::value)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L463) **binary_expression** `read<T*>(L,1)->*(_var)`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L463) **call_expression** `push<V&>(L, read<T*>(L,1)->*(_var))`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L463) **call_expression** `read<T*>(L,1)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L467) **binary_expression** `read<T*>(L,1)->*(_var)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L467) **call_expression** `push<V>(L, read<T*>(L,1)->*(_var))`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L467) **call_expression** `read<T*>(L,1)`


### set — [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L473)

`void set(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L473) **assignment_expression** `(_var) = read<V>(L, 3)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L473) **binary_expression** `read<T*>(L,1)->*(_var) = read<V>(L, 3)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L473) **call_expression** `read<T*>(L,1)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L473) **call_expression** `read<V>(L, 3)`


### invoke — [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4,T5)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4,T5)>(L)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4,T5)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5),read<T5>(L,6))`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `RVal(T::*)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `RVal(T::*)(T1,T2,T3,T4,T5)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `push(L,(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4,T5)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5),read<T5>(L,6)))`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `read<T*>(L,1)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `read<T1>(L,2)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `read<T2>(L,3)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `read<T3>(L,4)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `read<T4>(L,5)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **call_expression** `read<T5>(L,6)`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L480) **return_statement** `return 1;`


### invoke — [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4)>(L)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5))`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `RVal(T::*)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `RVal(T::*)(T1,T2,T3,T4)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `push(L,(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3,T4)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5)))`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `read<T*>(L,1)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `read<T1>(L,2)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `read<T2>(L,3)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `read<T3>(L,4)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **call_expression** `read<T4>(L,5)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L486) **return_statement** `return 1;`


### invoke — [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3)>(L)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4))`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `RVal(T::*)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `RVal(T::*)(T1,T2,T3)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `push(L,(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2,T3)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4)))`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `read<T*>(L,1)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `read<T1>(L,2)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `read<T2>(L,3)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **call_expression** `read<T3>(L,4)`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L492) **return_statement** `return 1;`


### invoke — [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2)>(L)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2)>(L))(read<T1>(L,2),read<T2>(L,3))`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `RVal(T::*)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `RVal(T::*)(T1,T2)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `push(L,(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1,T2)>(L))(read<T1>(L,2),read<T2>(L,3)))`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `read<T*>(L,1)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `read<T1>(L,2)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **call_expression** `read<T2>(L,3)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L498) **return_statement** `return 1;`


### invoke — [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)(T1)>(L)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **call_expression** `(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1)>(L))(read<T1>(L,2))`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **call_expression** `RVal(T::*)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **call_expression** `RVal(T::*)(T1)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **call_expression** `push(L,(read<T*>(L,1)->*upvalue_<RVal(T::*)(T1)>(L))(read<T1>(L,2)))`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **call_expression** `read<T*>(L,1)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **call_expression** `read<T1>(L,2)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L504) **return_statement** `return 1;`


### invoke — [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **binary_expression** `read<T*>(L,1)->*upvalue_<RVal(T::*)()>(L)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **call_expression** `(read<T*>(L,1)->*upvalue_<RVal(T::*)()>(L))()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **call_expression** `RVal(T::*)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **call_expression** `RVal(T::*)()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **call_expression** `push(L,(read<T*>(L,1)->*upvalue_<RVal(T::*)()>(L))())`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **call_expression** `read<T*>(L,1)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L510) **return_statement** `return 1;`


### invoke — [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3,T4,T5)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3,T4,T5)>(L)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `(read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3,T4,T5)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5),read<T5>(L,6))`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `read<T*>(L,1)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `read<T1>(L,2)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `read<T2>(L,3)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `read<T3>(L,4)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `read<T4>(L,5)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `read<T5>(L,6)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `void(T::*)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **call_expression** `void(T::*)(T1,T2,T3,T4,T5)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L517) **return_statement** `return 0;`


### invoke — [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3,T4)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3,T4)>(L)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `(read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3,T4)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5))`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `read<T*>(L,1)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `read<T1>(L,2)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `read<T2>(L,3)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `read<T3>(L,4)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `read<T4>(L,5)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `void(T::*)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **call_expression** `void(T::*)(T1,T2,T3,T4)`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L523) **return_statement** `return 0;`


### invoke — [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3)>(L)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `(read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2,T3)>(L))(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4))`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `read<T*>(L,1)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `read<T1>(L,2)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `read<T2>(L,3)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `read<T3>(L,4)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `void(T::*)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **call_expression** `void(T::*)(T1,T2,T3)`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L529) **return_statement** `return 0;`


### invoke — [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2)>(L)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **call_expression** `(read<T*>(L,1)->*upvalue_<void(T::*)(T1,T2)>(L))(read<T1>(L,2),read<T2>(L,3))`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **call_expression** `read<T*>(L,1)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **call_expression** `read<T1>(L,2)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **call_expression** `read<T2>(L,3)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **call_expression** `void(T::*)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **call_expression** `void(T::*)(T1,T2)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L535) **return_statement** `return 0;`


### invoke — [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)(T1)>(L)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **call_expression** `(read<T*>(L,1)->*upvalue_<void(T::*)(T1)>(L))(read<T1>(L,2))`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **call_expression** `read<T*>(L,1)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **call_expression** `read<T1>(L,2)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **call_expression** `void(T::*)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **call_expression** `void(T::*)(T1)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L541) **return_statement** `return 0;`


### invoke — [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **binary_expression** `read<T*>(L,1)->*upvalue_<void(T::*)()>(L)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **call_expression** `(read<T*>(L,1)->*upvalue_<void(T::*)()>(L))()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **call_expression** `read<T*>(L,1)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **call_expression** `void(T::*)`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **call_expression** `void(T::*)()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L547) **return_statement** `return 0;`


### invoke — [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **binary_expression** `lua_State*,T1`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **binary_expression** `read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*,T1)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **binary_expression** `read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*,T1)>(L)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **call_expression** `(read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*,T1)>(L))(L, read<T1>(L,2))`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **call_expression** `int(T::*)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **call_expression** `int(T::*)(lua_State*,T1)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **call_expression** `read<T*>(L,1)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **call_expression** `read<T1>(L,2)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L554) **return_statement** `return (read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*,T1)>(L))(L, read<T1>(L,2));`


### invoke — [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560)

`static int invoke(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **binary_expression** `lua_State*`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **binary_expression** `read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **binary_expression** `read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*)>(L)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **call_expression** `(read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*)>(L))(L)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **call_expression** `int(T::*)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **call_expression** `int(T::*)(lua_State*)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **call_expression** `read<T*>(L,1)`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L560) **return_statement** `return (read<T*>(L,1)->*upvalue_<int(T::*)(lua_State*)>(L))(L);`


### push_functor — [L565–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L565-L568)

`void push_functor(lua_State *L, RVal (T::*func)())`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L567) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T>::invoke, 1)`


### push_functor — [L571–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L571-L574)

`void push_functor(lua_State *L, RVal (T::*func)() const)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L573) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T>::invoke, 1)`


### push_functor — [L577–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L577-L580)

`void push_functor(lua_State *L, RVal (T::*func)(T1))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L579) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1>::invoke, 1)`


### push_functor — [L583–586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L583-L586)

`void push_functor(lua_State *L, RVal (T::*func)(T1) const)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L585) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1>::invoke, 1)`


### push_functor — [L589–592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L589-L592)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L591) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2>::invoke, 1)`


### push_functor — [L595–598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L595-L598)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2) const)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L597) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2>::invoke, 1)`


### push_functor — [L601–604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L601-L604)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L603) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2,T3>::invoke, 1)`


### push_functor — [L607–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L607-L610)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3) const)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L609) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2,T3>::invoke, 1)`


### push_functor — [L613–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L613-L616)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L615) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2,T3,T4>::invoke, 1)`


### push_functor — [L619–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L619-L622)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4) const)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L621) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2,T3,T4>::invoke, 1)`


### push_functor — [L625–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L625-L628)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4,T5))`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L627) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2,T3,T4,T5>::invoke, 1)`


### push_functor — [L631–634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L631-L634)

`void push_functor(lua_State *L, RVal (T::*func)(T1,T2,T3,T4,T5) const)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L633) **call_expression** `lua_pushcclosure(L, mem_functor<RVal,T,T1,T2,T3,T4,T5>::invoke, 1)`


### constructor — [L638–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L638-L645)

`int constructor(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **call_expression** `read<T1>(L,2)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **call_expression** `read<T2>(L,3)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **call_expression** `read<T3>(L,4)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **call_expression** `read<T4>(L,5)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **call_expression** `read<T5>(L,6)`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5),read<T5>(L,6))`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L640) **sizeof_expression** `sizeof(val2user<T>)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L641) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L641) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L642) **call_expression** `lua_setmetatable(L, -2)`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L644) **return_statement** `return 1;`


### constructor — [L648–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L648-L655)

`int constructor(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **call_expression** `read<T1>(L,2)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **call_expression** `read<T2>(L,3)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **call_expression** `read<T3>(L,4)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **call_expression** `read<T4>(L,5)`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4),read<T4>(L,5))`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L650) **sizeof_expression** `sizeof(val2user<T>)`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L651) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L651) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L652) **call_expression** `lua_setmetatable(L, -2)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L654) **return_statement** `return 1;`


### constructor — [L658–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L658-L665)

`int constructor(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L660) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L660) **call_expression** `read<T1>(L,2)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L660) **call_expression** `read<T2>(L,3)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L660) **call_expression** `read<T3>(L,4)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L660) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>(read<T1>(L,2),read<T2>(L,3),read<T3>(L,4))`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L660) **sizeof_expression** `sizeof(val2user<T>)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L661) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L661) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L662) **call_expression** `lua_setmetatable(L, -2)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L664) **return_statement** `return 1;`


### constructor — [L668–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L668-L675)

`int constructor(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L670) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L670) **call_expression** `read<T1>(L,2)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L670) **call_expression** `read<T2>(L,3)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L670) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>(read<T1>(L,2),read<T2>(L,3))`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L670) **sizeof_expression** `sizeof(val2user<T>)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L671) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L671) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L672) **call_expression** `lua_setmetatable(L, -2)`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L674) **return_statement** `return 1;`


### constructor — [L678–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L678-L685)

`int constructor(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L680) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L680) **call_expression** `read<T1>(L,2)`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L680) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>(read<T1>(L,2))`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L680) **sizeof_expression** `sizeof(val2user<T>)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L681) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L681) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L682) **call_expression** `lua_setmetatable(L, -2)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L684) **return_statement** `return 1;`


### constructor — [L688–695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L688-L695)

`int constructor(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L690) **call_expression** `lua_newuserdata(L, sizeof(val2user<T>))`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L690) **new_expression** `new(lua_newuserdata(L, sizeof(val2user<T>))) val2user<T>()`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L690) **sizeof_expression** `sizeof(val2user<T>)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L691) **call_expression** `class_name<typename class_type<T>::type>::name()`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L691) **call_expression** `push_meta(L, class_name<typename class_type<T>::type>::name())`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L692) **call_expression** `lua_setmetatable(L, -2)`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L694) **return_statement** `return 1;`


### destroyer — [L699–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L699-L703)

`int destroyer(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L701) **call_expression** `((user*)lua_touserdata(L, 1))->~user()`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L701) **call_expression** `lua_touserdata(L, 1)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L701) **cast_expression** `(user*)lua_touserdata(L, 1)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L702) **return_statement** `return 0;`


### def — [L707–713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L707-L713)

`void def(lua_State* L, const char* name, F func)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L709) **call_expression** `lua_pushstring(L, name)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L710) **call_expression** `lua_pushlightuserdata(L, (void*)func)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L710) **cast_expression** `(void*)func`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L711) **call_expression** `push_functor(L, func)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L712) **call_expression** `lua_settable(L, LUA_GLOBALSINDEX)`


### set — [L717–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L717-L722)

`void set(lua_State* L, const char* name, T object)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L719) **call_expression** `lua_pushstring(L, name)`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L720) **call_expression** `push(L, object)`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L721) **call_expression** `lua_settable(L, LUA_GLOBALSINDEX)`


### get — [L725–730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L725-L730)

`T get(lua_State* L, const char* name)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L727) **call_expression** `lua_pushstring(L, name)`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L728) **call_expression** `lua_gettable(L, LUA_GLOBALSINDEX)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L729) **call_expression** `pop<T>(L)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L729) **return_statement** `return pop<T>(L);`


### decl — [L733–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L733-L736)

`void decl(lua_State* L, const char* name, T object)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h#L735) **call_expression** `set(L, name, object)`
