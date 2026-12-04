# RanSource/Lib_Engine/Common/lua_tinker.cpp — part 1

[Back to file index](lua_tinker.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L1) `stdafx.h` — basename-candidate: [RanSource/BugTrap/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/stdafx.h), [RanSource/CryptionRCC/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/CryptionRCC/stdafx.h), [RanSource/EditGenItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditGenItem/stdafx.h), [RanSource/EditorActivity/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorActivity/stdafx.h), [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h), [RanSource/EditorItemMix/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItemMix/stdafx.h), [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h), [RanSource/EditorMapsList/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMapsList/stdafx.h), [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h), [RanSource/EditorNpcAction/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorNpcAction/stdafx.h), [RanSource/EditorQuest/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorQuest/stdafx.h), [RanSource/EditorSkill/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkill/stdafx.h), [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h), [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h), [RanSource/EditorTaxi/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorTaxi/stdafx.h), [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h), [RanSource/FileCrypt/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/FileCrypt/stdafx.h), [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h), [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h), [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h), [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h), [RanSource/Lib_Client/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/stdafx.h), [RanSource/Lib_ClientUI/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/stdafx.h), [RanSource/Lib_Engine/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/stdafx.h), [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h), [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h), [RanSource/ServerAgent/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerAgent/stdafx.h), [RanSource/ServerField/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerField/stdafx.h), [RanSource/ServerLogin/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerLogin/stdafx.h), [RanSource/ServerSession/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/ServerSession/stdafx.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L9) `iostream` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L13) `include/lua.h` — basename-candidate: [RanSource/Tik/Lua/include/lua.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lua.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L14) `include/lualib.h` — basename-candidate: [RanSource/Tik/Lua/include/lualib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lualib.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L15) `include/lauxlib.h` — basename-candidate: [RanSource/Tik/Lua/include/lauxlib.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Tik/Lua/include/lauxlib.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L17) `lua_tinker.h` — relative-exact: [RanSource/Lib_Engine/Common/lua_tinker.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.h)


## Function list
- [L23–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L23-L27) `void lua_tinker::init(lua_State *L)` → [`init`](../../../symbols/fd.md#sym-fd62812fbd9ec4c7f99aa4f6253fead2388eb238)
- [L32–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L32-L44) `static int tostring_s64(lua_State *L)` → [`tostring_s64`](../../../symbols/c8.md#sym-c8d8a23a6a24b768cee1806de5ac237d75b538dc)
- [L47–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L47-L51) `static int eq_s64(lua_State *L)` → [`eq_s64`](../../../symbols/eb.md#sym-eba9706d78788ce358cf694d1f0cdfd33a6254ca)
- [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L54-L58) `static int lt_s64(lua_State *L)` → [`lt_s64`](../../../symbols/60.md#sym-602701c5c4bbc4bb0ff2ba2fd390ba27e1f7582b)
- [L61–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L61-L65) `static int le_s64(lua_State *L)` → [`le_s64`](../../../symbols/6d.md#sym-6d79256104ed752c2be3e8788252cd6084118843)
- [L68–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L68-L95) `void lua_tinker::init_s64(lua_State *L)` → [`init_s64`](../../../symbols/55.md#sym-5518946e04441e909d79bb1ed5e5f27c36d32cb2)
- [L100–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L100-L111) `static int tostring_u64(lua_State *L)` → [`tostring_u64`](../../../symbols/e0.md#sym-e03aada78db1285ee9f16f68e3f0736eeb297f69)
- [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L114-L118) `static int eq_u64(lua_State *L)` → [`eq_u64`](../../../symbols/6b.md#sym-6bb27d1ecaf4b80cf23308a00507a56208153743)
- [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L121-L125) `static int lt_u64(lua_State *L)` → [`lt_u64`](../../../symbols/a2.md#sym-a24c869bd024d8c6dbb5733a146ae8f6906560b5)
- [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L128-L132) `static int le_u64(lua_State *L)` → [`le_u64`](../../../symbols/ac.md#sym-acd67e45828e95ef314fa239388b4c7ea533d656)
- [L135–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L135-L162) `void lua_tinker::init_u64(lua_State *L)` → [`init_u64`](../../../symbols/dc.md#sym-dcd153562d38d62da76bd17bedad1f6607905915)
- [L167–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L167-L183) `void lua_tinker::dofile(lua_State *L, const char *filename)` → [`dofile`](../../../symbols/b8.md#sym-b83b3134593095b465544087062cef61a82724bd)
- [L186–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L186-L189) `void lua_tinker::dostring(lua_State *L, const char* buff)` → [`dostring`](../../../symbols/f0.md#sym-f0fb63b221870fb337ccc2209b2a11f35688c17a)
- [L192–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L192-L210) `void lua_tinker::dobuffer(lua_State *L, const char* buff, size_t len, const char* source)` → [`dobuffer`](../../../symbols/f9.md#sym-f93649b94039aa50abfc2cba15bbd8c488bdc3b1)
- [L215–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L215-L240) `static void call_stack(lua_State* L, int n)` → [`call_stack`](../../../symbols/98.md#sym-98185d5609ef6aa5149fdc107629309ffb17f29c)
- [L243–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L243-L250) `int lua_tinker::on_error(lua_State *L)` → [`on_error`](../../../symbols/3b.md#sym-3b97386dbb6e343d0e3fbf42e2ed837172104dea)
- [L253–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L253-L279) `void lua_tinker::print_error(lua_State *L, const char* fmt, ...)` → [`print_error`](../../../symbols/42.md#sym-426efffde996acbb902940683eb549fd69f00c86)
- [L282–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L282-L319) `void lua_tinker::enum_stack(lua_State *L)` → [`enum_stack`](../../../symbols/ea.md#sym-ea0005761d0cf4bdb6b8f6d9ab5592e19fbe9482)
- [L325–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L325-L328) `char* lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L331–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L331-L334) `const char* lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L337–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L337-L340) `char lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L343–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L343-L346) `unsigned char lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L349-L352) `short lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L355–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L355-L358) `unsigned short lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L361–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L361-L364) `long lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L367–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L367-L370) `unsigned long lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L373–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L373-L376) `int lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L379–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L379-L382) `unsigned int lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L385–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L385-L388) `float lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L391–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L391-L394) `double lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L397–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L397-L403) `bool lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L406–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L406-L409) `void lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L412–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L412-L418) `long long lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L420–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L420-L426) `unsigned long long lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L429–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L429-L432) `lua_tinker::table lua_tinker::read(lua_State *L, int index)` → [`read`](../../../symbols/a7.md#sym-a7afddb68260a60f86c02a021efba7f216c2e7cf)
- [L438–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L438-L441) `void lua_tinker::push(lua_State *L, char ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L444–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L444-L447) `void lua_tinker::push(lua_State *L, unsigned char ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L450–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L450-L453) `void lua_tinker::push(lua_State *L, short ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L456–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L456-L459) `void lua_tinker::push(lua_State *L, unsigned short ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L462–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L462-L465) `void lua_tinker::push(lua_State *L, long ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L468–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L468-L471) `void lua_tinker::push(lua_State *L, unsigned long ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L474–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L474-L477) `void lua_tinker::push(lua_State *L, int ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L480–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L480-L483) `void lua_tinker::push(lua_State *L, unsigned int ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L486–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L486-L489) `void lua_tinker::push(lua_State *L, float ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L492–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L492-L495) `void lua_tinker::push(lua_State *L, double ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L498–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L498-L501) `void lua_tinker::push(lua_State *L, char* ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L504–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L504-L507) `void lua_tinker::push(lua_State *L, const char* ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L510–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L510-L513) `void lua_tinker::push(lua_State *L, bool ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L516–519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L516-L519) `void lua_tinker::push(lua_State *L, lua_value* ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L522–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L522-L528) `void lua_tinker::push(lua_State *L, long long ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L530–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L530-L536) `void lua_tinker::push(lua_State *L, unsigned long long ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L539–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L539-L542) `void lua_tinker::push(lua_State *L, lua_tinker::table ret)` → [`push`](../../../symbols/dc.md#sym-dc867c03d6f1f4385a2475b4be1137e585036dd1)
- [L548–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L548-L551) `void lua_tinker::pop(lua_State *L)` → [`pop`](../../../symbols/4f.md#sym-4f197c99a78b8411f1cf48ab409a0a6d176b99b7)
- [L554–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L554-L557) `lua_tinker::table lua_tinker::pop(lua_State *L)` → [`pop`](../../../symbols/4f.md#sym-4f197c99a78b8411f1cf48ab409a0a6d176b99b7)
- [L562–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L562-L581) `static void invoke_parent(lua_State *L)` → [`invoke_parent`](../../../symbols/de.md#sym-de262381a0665a72fdb209f72979d5ccb97cc175)
- [L584–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L584-L609) `int lua_tinker::meta_get(lua_State *L)` → [`meta_get`](../../../symbols/07.md#sym-072c917676a7d7d0434c1467e150778e42451341)
- [L612–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L612-L630) `int lua_tinker::meta_set(lua_State *L)` → [`meta_set`](../../../symbols/0a.md#sym-0a5e5dfa7fa5d614fb5c4642ca54b36bb9187833)
- [L633–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L633-L637) `void lua_tinker::push_meta(lua_State *L, const char* name)` → [`push_meta`](../../../symbols/14.md#sym-149bfd1bdc9f9e7564a362a9811022dd580a9e5e)
- [L642–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L642-L656) `lua_tinker::table_obj::table_obj(lua_State* L, int index) :m_L(L) ,m_index(index) ,m_ref(0)` → [`table_obj`](../../../symbols/06.md#sym-06c7df7d933fdff790b9cef326768e3fe1f3076b)
- [L658–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L658-L664) `lua_tinker::table_obj::~table_obj()` → [`~table_obj`](../../../symbols/e6.md#sym-e67e9edbab590c9bf7086895486b04a68d6eee38)
- [L666–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L666-L669) `void lua_tinker::table_obj::inc_ref()` → [`inc_ref`](../../../symbols/81.md#sym-814b283559373a62449d65eb88155c78d4b36630)
- [L671–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L671-L675) `void lua_tinker::table_obj::dec_ref()` → [`dec_ref`](../../../symbols/93.md#sym-936a4fb5976cb23550639826ca6178a021568ea4)
- [L677–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L677-L706) `bool lua_tinker::table_obj::validate()` → [`validate`](../../../symbols/e2.md#sym-e204d28a2874f6123747650d3e4003d4357d75eb)
- [L711–718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L711-L718) `lua_tinker::table::table(lua_State* L)` → [`table`](../../../symbols/c3.md#sym-c3ee137d4f22eb06ed1351d644f3674592c90836)
- [L720–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L720-L736) `lua_tinker::table::table(lua_State* L, const char* name)` → [`table`](../../../symbols/c3.md#sym-c3ee137d4f22eb06ed1351d644f3674592c90836)
- [L738–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L738-L748) `lua_tinker::table::table(lua_State* L, int index)` → [`table`](../../../symbols/c3.md#sym-c3ee137d4f22eb06ed1351d644f3674592c90836)
- [L750–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L750-L755) `lua_tinker::table::table(const table& input)` → [`table`](../../../symbols/c3.md#sym-c3ee137d4f22eb06ed1351d644f3674592c90836)
- [L757–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L757-L760) `lua_tinker::table::~table()` → [`~table`](../../../symbols/65.md#sym-6556efd55f3f0862ad6f31a938f76a8b37624355)


### lua_tinker::init — [L23–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L23-L27)

`void lua_tinker::init(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L25) **call_expression** `init_s64(L)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L26) **call_expression** `init_u64(L)`


### tostring_s64 — [L32–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L32-L44)

`static int tostring_s64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L39) **call_expression** `lua_topointer(L, 1)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L39) **call_expression** `sprintf(temp, "<string>", *(long long*)lua_topointer(L, 1))`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L39) **cast_expression** `(long long*)lua_topointer(L, 1)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L42) **call_expression** `lua_pushstring(L, temp)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L43) **return_statement** `return 1;`


### eq_s64 — [L47–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L47-L51)

`static int eq_s64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49) **binary_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long)) == 0`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49) **call_expression** `lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long)) == 0)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49) **call_expression** `lua_topointer(L, 1)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49) **call_expression** `lua_topointer(L, 2)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49) **call_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long))`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49) **sizeof_expression** `sizeof(long long)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L50) **return_statement** `return 1;`


### lt_s64 — [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L54-L58)

`static int lt_s64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56) **binary_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long)) < 0`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56) **call_expression** `lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long)) < 0)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56) **call_expression** `lua_topointer(L, 1)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56) **call_expression** `lua_topointer(L, 2)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56) **call_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56) **sizeof_expression** `sizeof(long long)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L57) **return_statement** `return 1;`


### le_s64 — [L61–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L61-L65)

`static int le_s64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63) **binary_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long)) <= 0`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63) **call_expression** `lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long)) <= 0)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63) **call_expression** `lua_topointer(L, 1)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63) **call_expression** `lua_topointer(L, 2)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63) **call_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(long long))`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63) **sizeof_expression** `sizeof(long long)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L64) **return_statement** `return 1;`


### lua_tinker::init_s64 — [L68–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L68-L95)

`void lua_tinker::init_s64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L70) **init_declarator** `* name = "<string>"`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L71) **call_expression** `lua_pushstring(L, name)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L72) **call_expression** `lua_newtable(L)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L74) **call_expression** `lua_pushstring(L, "<string>")`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L75) **call_expression** `lua_pushstring(L, name)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L76) **call_expression** `lua_rawset(L, -3)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L78) **call_expression** `lua_pushstring(L, "<string>")`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L79) **call_expression** `lua_pushcclosure(L, tostring_s64, 0)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L80) **call_expression** `lua_rawset(L, -3)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L82) **call_expression** `lua_pushstring(L, "<string>")`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L83) **call_expression** `lua_pushcclosure(L, eq_s64, 0)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L84) **call_expression** `lua_rawset(L, -3)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L86) **call_expression** `lua_pushstring(L, "<string>")`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L87) **call_expression** `lua_pushcclosure(L, lt_s64, 0)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L88) **call_expression** `lua_rawset(L, -3)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L90) **call_expression** `lua_pushstring(L, "<string>")`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L91) **call_expression** `lua_pushcclosure(L, le_s64, 0)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L92) **call_expression** `lua_rawset(L, -3)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L94) **call_expression** `lua_settable(L, LUA_GLOBALSINDEX)`


### tostring_u64 — [L100–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L100-L111)

`static int tostring_u64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L107) **call_expression** `lua_topointer(L, 1)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L107) **call_expression** `sprintf(temp, "<string>", *(unsigned long long*)lua_topointer(L, 1))`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L107) **cast_expression** `(unsigned long long*)lua_topointer(L, 1)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L109) **call_expression** `lua_pushstring(L, temp)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L110) **return_statement** `return 1;`


### eq_u64 — [L114–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L114-L118)

`static int eq_u64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116) **binary_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long)) == 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116) **call_expression** `lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long)) == 0)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116) **call_expression** `lua_topointer(L, 1)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116) **call_expression** `lua_topointer(L, 2)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116) **call_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long))`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116) **sizeof_expression** `sizeof(unsigned long long)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L117) **return_statement** `return 1;`


### lt_u64 — [L121–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L121-L125)

`static int lt_u64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123) **binary_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long)) < 0`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123) **call_expression** `lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long)) < 0)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123) **call_expression** `lua_topointer(L, 1)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123) **call_expression** `lua_topointer(L, 2)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123) **call_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long))`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123) **sizeof_expression** `sizeof(unsigned long long)`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L124) **return_statement** `return 1;`


### le_u64 — [L128–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L128-L132)

`static int le_u64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130) **binary_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long)) <= 0`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130) **call_expression** `lua_pushboolean(L, memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long)) <= 0)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130) **call_expression** `lua_topointer(L, 1)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130) **call_expression** `lua_topointer(L, 2)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130) **call_expression** `memcmp(lua_topointer(L, 1), lua_topointer(L, 2), sizeof(unsigned long long))`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130) **sizeof_expression** `sizeof(unsigned long long)`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L131) **return_statement** `return 1;`


### lua_tinker::init_u64 — [L135–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L135-L162)

`void lua_tinker::init_u64(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L137) **init_declarator** `* name = "<string>"`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L138) **call_expression** `lua_pushstring(L, name)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L139) **call_expression** `lua_newtable(L)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L141) **call_expression** `lua_pushstring(L, "<string>")`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L142) **call_expression** `lua_pushstring(L, name)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L143) **call_expression** `lua_rawset(L, -3)`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L145) **call_expression** `lua_pushstring(L, "<string>")`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L146) **call_expression** `lua_pushcclosure(L, tostring_u64, 0)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L147) **call_expression** `lua_rawset(L, -3)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L149) **call_expression** `lua_pushstring(L, "<string>")`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L150) **call_expression** `lua_pushcclosure(L, eq_u64, 0)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L151) **call_expression** `lua_rawset(L, -3)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L153) **call_expression** `lua_pushstring(L, "<string>")`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L154) **call_expression** `lua_pushcclosure(L, lt_u64, 0)`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L155) **call_expression** `lua_rawset(L, -3)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L157) **call_expression** `lua_pushstring(L, "<string>")`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L158) **call_expression** `lua_pushcclosure(L, le_u64, 0)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L159) **call_expression** `lua_rawset(L, -3)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L161) **call_expression** `lua_settable(L, LUA_GLOBALSINDEX)`


### lua_tinker::dofile — [L167–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L167-L183)

`void lua_tinker::dofile(lua_State *L, const char *filename)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L169) **call_expression** `lua_pushcclosure(L, on_error, 0)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L170) **call_expression** `lua_gettop(L)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L170) **init_declarator** `errfunc = lua_gettop(L)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L172) **binary_expression** `luaL_loadfile(L, filename) == 0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L172) **call_expression** `luaL_loadfile(L, filename)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L172) **if_statement** `if(luaL_loadfile(L, filename) == 0)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L174) **call_expression** `lua_pcall(L, 0, 1, errfunc)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L178) **call_expression** `lua_tostring(L, -1)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L178) **call_expression** `print_error(L, "<string>", lua_tostring(L, -1))`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L181) **call_expression** `lua_remove(L, errfunc)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L182) **call_expression** `lua_pop(L, 1)`


### lua_tinker::dostring — [L186–189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L186-L189)

`void lua_tinker::dostring(lua_State *L, const char* buff)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L188) **call_expression** `lua_tinker::dobuffer(L, buff, strlen(buff))`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L188) **call_expression** `strlen(buff)`


### lua_tinker::dobuffer — [L192–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L192-L210)

`void lua_tinker::dobuffer(lua_State *L, const char* buff, size_t len, const char* source)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L194) **call_expression** `lua_pushcclosure(L, on_error, 0)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L195) **call_expression** `lua_gettop(L)`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L195) **init_declarator** `errfunc = lua_gettop(L)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L196) **binary_expression** `source == NULL`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L196) **if_statement** `if(source == NULL)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L197) **assignment_expression** `source = "<string>"`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L199) **binary_expression** `luaL_loadbuffer(L, buff, len, source) == 0`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L199) **call_expression** `luaL_loadbuffer(L, buff, len, source)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L199) **if_statement** `if(luaL_loadbuffer(L, buff, len, source) == 0)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L201) **call_expression** `lua_pcall(L, 0, 1, errfunc)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L205) **call_expression** `lua_tostring(L, -1)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L205) **call_expression** `print_error(L, "<string>", lua_tostring(L, -1))`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L208) **call_expression** `lua_remove(L, errfunc)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L209) **call_expression** `lua_pop(L, 1)`


### call_stack — [L215–240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L215-L240)

`static void call_stack(lua_State* L, int n)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L218) **binary_expression** `lua_getstack(L, n, &ar) == 1`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L218) **call_expression** `lua_getstack(L, n, &ar)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L218) **if_statement** `if(lua_getstack(L, n, &ar) == 1)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L220) **call_expression** `lua_getinfo(L, "<string>", &ar)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L223) **binary_expression** `n == 0`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L223) **if_statement** `if(n == 0)`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L225) **assignment_expression** `indent = "<string>"`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L226) **call_expression** `lua_tinker::print_error(L, "<string>")`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L230) **assignment_expression** `indent = "<string>"`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L233) **if_statement** `if(ar.name)`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L234) **call_expression** `lua_tinker::print_error(L, "<string>", indent, ar.name, ar.currentline, ar.source, ar.linedefined)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L236) **call_expression** `lua_tinker::print_error(L, "<string>", indent, ar.currentline, ar.source, ar.linedefined)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L238) **binary_expression** `n+1`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L238) **call_expression** `call_stack(L, n+1)`


### lua_tinker::on_error — [L243–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L243-L250)

`int lua_tinker::on_error(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L245) **call_expression** `lua_tostring(L, -1)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L245) **call_expression** `print_error(L, "<string>", lua_tostring(L, -1))`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L247) **call_expression** `call_stack(L, 0)`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L249) **return_statement** `return 0;`


### lua_tinker::print_error — [L253–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L253-L279)

`void lua_tinker::print_error(lua_State *L, const char* fmt, ...)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L258) **call_expression** `va_start(args, fmt)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L263) **call_expression** `vsprintf(text, fmt, args)`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L265) **call_expression** `va_end(args)`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L267) **call_expression** `lua_pushstring(L, "<string>")`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L268) **call_expression** `lua_gettable(L, LUA_GLOBALSINDEX)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L269) **call_expression** `lua_isfunction(L, -1)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L269) **if_statement** `if(lua_isfunction(L, -1))`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L271) **call_expression** `lua_pushstring(L, text)`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L272) **call_expression** `lua_call(L, 1, 0)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L276) **call_expression** `printf("<string>", text)`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L277) **call_expression** `lua_pop(L, 1)`


### lua_tinker::enum_stack — [L282–319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L282-L319)

`void lua_tinker::enum_stack(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L284) **call_expression** `lua_gettop(L)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L284) **init_declarator** `top = lua_gettop(L)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L285) **call_expression** `print_error(L, "<string>", top)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L286) **binary_expression** `i<=lua_gettop(L)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L286) **call_expression** `lua_gettop(L)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L286) **for_statement** `for(int i=1; i<=lua_gettop(L); ++i)`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L286) **init_declarator** `i=1`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L286) **update_expression** `++i`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L288) **call_expression** `lua_type(L, i)`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L288) **switch_statement** `switch(lua_type(L, i))`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L290) **case_statement** `case LUA_TNIL`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L291) **call_expression** `lua_type(L, i)`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L291) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L291) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)))`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L292) **break_statement** `break;`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L293) **case_statement** `case LUA_TBOOLEAN`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294) **call_expression** `lua_toboolean(L, i)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294) **call_expression** `lua_type(L, i)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_toboolean(L, i)?"<string>":"<string>")`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294) **conditional_expression** `lua_toboolean(L, i)?"<string>":"<string>"`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L295) **break_statement** `break;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L296) **case_statement** `case LUA_TLIGHTUSERDATA`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297) **call_expression** `lua_topointer(L, i)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297) **call_expression** `lua_type(L, i)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L298) **break_statement** `break;`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L299) **case_statement** `case LUA_TNUMBER`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300) **call_expression** `lua_tonumber(L, i)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300) **call_expression** `lua_type(L, i)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_tonumber(L, i))`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L301) **break_statement** `break;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L302) **case_statement** `case LUA_TSTRING`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303) **call_expression** `lua_tostring(L, i)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303) **call_expression** `lua_type(L, i)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_tostring(L, i))`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L304) **break_statement** `break;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L305) **case_statement** `case LUA_TTABLE`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306) **call_expression** `lua_topointer(L, i)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306) **call_expression** `lua_type(L, i)`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L307) **break_statement** `break;`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L308) **case_statement** `case LUA_TFUNCTION`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309) **call_expression** `lua_topointer(L, i)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309) **call_expression** `lua_type(L, i)`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L310) **break_statement** `break;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L311) **case_statement** `case LUA_TUSERDATA`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312) **call_expression** `lua_topointer(L, i)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312) **call_expression** `lua_type(L, i)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)), lua_topointer(L, i))`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L313) **break_statement** `break;`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L314) **case_statement** `case LUA_TTHREAD`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L315) **call_expression** `lua_type(L, i)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L315) **call_expression** `lua_typename(L, lua_type(L, i))`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L315) **call_expression** `print_error(L, "<string>", lua_typename(L, lua_type(L, i)))`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L316) **break_statement** `break;`


### lua_tinker::read — [L325–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L325-L328)

`char* lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L327) **call_expression** `lua_tostring(L, index)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L327) **cast_expression** `(char*)lua_tostring(L, index)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L327) **return_statement** `return (char*)lua_tostring(L, index);`


### lua_tinker::read — [L331–334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L331-L334)

`const char* lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L333) **call_expression** `lua_tostring(L, index)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L333) **cast_expression** `(const char*)lua_tostring(L, index)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L333) **return_statement** `return (const char*)lua_tostring(L, index);`


### lua_tinker::read — [L337–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L337-L340)

`char lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L339) **call_expression** `lua_tonumber(L, index)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L339) **cast_expression** `(char)lua_tonumber(L, index)`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L339) **return_statement** `return (char)lua_tonumber(L, index);`


### lua_tinker::read — [L343–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L343-L346)

`unsigned char lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L345) **call_expression** `lua_tonumber(L, index)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L345) **cast_expression** `(unsigned char)lua_tonumber(L, index)`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L345) **return_statement** `return (unsigned char)lua_tonumber(L, index);`


### lua_tinker::read — [L349–352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L349-L352)

`short lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L351) **call_expression** `lua_tonumber(L, index)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L351) **cast_expression** `(short)lua_tonumber(L, index)`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L351) **return_statement** `return (short)lua_tonumber(L, index);`


### lua_tinker::read — [L355–358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L355-L358)

`unsigned short lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L357) **call_expression** `lua_tonumber(L, index)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L357) **cast_expression** `(unsigned short)lua_tonumber(L, index)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L357) **return_statement** `return (unsigned short)lua_tonumber(L, index);`


### lua_tinker::read — [L361–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L361-L364)

`long lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L363) **call_expression** `lua_tonumber(L, index)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L363) **cast_expression** `(long)lua_tonumber(L, index)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L363) **return_statement** `return (long)lua_tonumber(L, index);`


### lua_tinker::read — [L367–370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L367-L370)

`unsigned long lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L369) **call_expression** `lua_tonumber(L, index)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L369) **cast_expression** `(unsigned long)lua_tonumber(L, index)`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L369) **return_statement** `return (unsigned long)lua_tonumber(L, index);`


### lua_tinker::read — [L373–376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L373-L376)

`int lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L375) **call_expression** `lua_tonumber(L, index)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L375) **cast_expression** `(int)lua_tonumber(L, index)`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L375) **return_statement** `return (int)lua_tonumber(L, index);`


### lua_tinker::read — [L379–382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L379-L382)

`unsigned int lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L381) **call_expression** `lua_tonumber(L, index)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L381) **cast_expression** `(unsigned int)lua_tonumber(L, index)`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L381) **return_statement** `return (unsigned int)lua_tonumber(L, index);`


### lua_tinker::read — [L385–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L385-L388)

`float lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L387) **call_expression** `lua_tonumber(L, index)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L387) **cast_expression** `(float)lua_tonumber(L, index)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L387) **return_statement** `return (float)lua_tonumber(L, index);`


### lua_tinker::read — [L391–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L391-L394)

`double lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L393) **call_expression** `lua_tonumber(L, index)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L393) **cast_expression** `(double)lua_tonumber(L, index)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L393) **return_statement** `return (double)lua_tonumber(L, index);`


### lua_tinker::read — [L397–403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L397-L403)

`bool lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L399) **call_expression** `lua_isboolean(L, index)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L399) **if_statement** `if(lua_isboolean(L, index))`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L400) **binary_expression** `lua_toboolean(L, index) != 0`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L400) **call_expression** `lua_toboolean(L, index)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L400) **return_statement** `return lua_toboolean(L, index) != 0;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L402) **binary_expression** `lua_tonumber(L, index) != 0`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L402) **call_expression** `lua_tonumber(L, index)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L402) **return_statement** `return lua_tonumber(L, index) != 0;`


### lua_tinker::read — [L406–409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L406-L409)

`void lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L408) **return_statement** `return;`


### lua_tinker::read — [L412–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L412-L418)

`long long lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L414) **call_expression** `lua_isnumber(L,index)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L414) **if_statement** `if(lua_isnumber(L,index))`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L415) **call_expression** `lua_tonumber(L, index)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L415) **cast_expression** `(long long)lua_tonumber(L, index)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L415) **return_statement** `return (long long)lua_tonumber(L, index);`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L417) **call_expression** `lua_touserdata(L, index)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L417) **cast_expression** `(long long*)lua_touserdata(L, index)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L417) **return_statement** `return *(long long*)lua_touserdata(L, index);`


### lua_tinker::read — [L420–426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L420-L426)

`unsigned long long lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L422) **call_expression** `lua_isnumber(L,index)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L422) **if_statement** `if(lua_isnumber(L,index))`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L423) **call_expression** `lua_tonumber(L, index)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L423) **cast_expression** `(unsigned long long)lua_tonumber(L, index)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L423) **return_statement** `return (unsigned long long)lua_tonumber(L, index);`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L425) **call_expression** `lua_touserdata(L, index)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L425) **cast_expression** `(unsigned long long*)lua_touserdata(L, index)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L425) **return_statement** `return *(unsigned long long*)lua_touserdata(L, index);`


### lua_tinker::read — [L429–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L429-L432)

`lua_tinker::table lua_tinker::read(lua_State *L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L431) **call_expression** `table(L, index)`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L431) **return_statement** `return table(L, index);`


### lua_tinker::push — [L438–441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L438-L441)

`void lua_tinker::push(lua_State *L, char ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L440) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L444–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L444-L447)

`void lua_tinker::push(lua_State *L, unsigned char ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L446) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L450–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L450-L453)

`void lua_tinker::push(lua_State *L, short ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L452) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L456–459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L456-L459)

`void lua_tinker::push(lua_State *L, unsigned short ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L458) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L462–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L462-L465)

`void lua_tinker::push(lua_State *L, long ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L464) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L468–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L468-L471)

`void lua_tinker::push(lua_State *L, unsigned long ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L470) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L474–477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L474-L477)

`void lua_tinker::push(lua_State *L, int ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L476) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L480–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L480-L483)

`void lua_tinker::push(lua_State *L, unsigned int ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L482) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L486–489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L486-L489)

`void lua_tinker::push(lua_State *L, float ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L488) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L492–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L492-L495)

`void lua_tinker::push(lua_State *L, double ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L494) **call_expression** `lua_pushnumber(L, ret)`


### lua_tinker::push — [L498–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L498-L501)

`void lua_tinker::push(lua_State *L, char* ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L500) **call_expression** `lua_pushstring(L, ret)`


### lua_tinker::push — [L504–507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L504-L507)

`void lua_tinker::push(lua_State *L, const char* ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L506) **call_expression** `lua_pushstring(L, ret)`


### lua_tinker::push — [L510–513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L510-L513)

`void lua_tinker::push(lua_State *L, bool ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L512) **call_expression** `lua_pushboolean(L, ret)`


### lua_tinker::push — [L516–519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L516-L519)

`void lua_tinker::push(lua_State *L, lua_value* ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L518) **call_expression** `lua_pushnil(L)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L518) **call_expression** `ret->to_lua(L)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L518) **if_statement** `if(ret)`


### lua_tinker::push — [L522–528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L522-L528)

`void lua_tinker::push(lua_State *L, long long ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L524) **assignment_expression** `*(long long*)lua_newuserdata(L, sizeof(long long)) = ret`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L524) **call_expression** `lua_newuserdata(L, sizeof(long long))`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L524) **cast_expression** `(long long*)lua_newuserdata(L, sizeof(long long))`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L524) **sizeof_expression** `sizeof(long long)`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L525) **call_expression** `lua_pushstring(L, "<string>")`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L526) **call_expression** `lua_gettable(L, LUA_GLOBALSINDEX)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L527) **call_expression** `lua_setmetatable(L, -2)`


### lua_tinker::push — [L530–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L530-L536)

`void lua_tinker::push(lua_State *L, unsigned long long ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L532) **assignment_expression** `*(unsigned long long*)lua_newuserdata(L, sizeof(unsigned long long)) = ret`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L532) **call_expression** `lua_newuserdata(L, sizeof(unsigned long long))`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L532) **cast_expression** `(unsigned long long*)lua_newuserdata(L, sizeof(unsigned long long))`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L532) **sizeof_expression** `sizeof(unsigned long long)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L533) **call_expression** `lua_pushstring(L, "<string>")`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L534) **call_expression** `lua_gettable(L, LUA_GLOBALSINDEX)`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L535) **call_expression** `lua_setmetatable(L, -2)`


### lua_tinker::push — [L539–542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L539-L542)

`void lua_tinker::push(lua_State *L, lua_tinker::table ret)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L541) **call_expression** `lua_pushvalue(L, ret.m_obj->m_index)`


### lua_tinker::pop — [L548–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L548-L551)

`void lua_tinker::pop(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L550) **call_expression** `lua_pop(L, 1)`


### lua_tinker::pop — [L554–557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L554-L557)

`lua_tinker::table lua_tinker::pop(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L556) **call_expression** `lua_gettop(L)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L556) **call_expression** `table(L, lua_gettop(L))`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L556) **return_statement** `return table(L, lua_gettop(L));`


### invoke_parent — [L562–581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L562-L581)

`static void invoke_parent(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L564) **call_expression** `lua_pushstring(L, "<string>")`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L565) **call_expression** `lua_rawget(L, -2)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L566) **call_expression** `lua_istable(L,-1)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L566) **if_statement** `if(lua_istable(L,-1))`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L568) **call_expression** `lua_pushvalue(L,2)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L569) **call_expression** `lua_rawget(L, -2)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L570) **call_expression** `lua_isnil(L,-1)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L570) **if_statement** `if(!lua_isnil(L,-1))`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L570) **unary_expression** `!lua_isnil(L,-1)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L572) **call_expression** `lua_remove(L,-2)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L576) **call_expression** `lua_remove(L, -1)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L577) **call_expression** `invoke_parent(L)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L578) **call_expression** `lua_remove(L,-2)`


### lua_tinker::meta_get — [L584–609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L584-L609)

`int lua_tinker::meta_get(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L586) **call_expression** `lua_getmetatable(L,1)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L587) **call_expression** `lua_pushvalue(L,2)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L588) **call_expression** `lua_rawget(L,-2)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L590) **call_expression** `lua_isuserdata(L,-1)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L590) **if_statement** `if(lua_isuserdata(L,-1))`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L592) **call_expression** `user2type<var_base*>::invoke(L,-1)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L592) **call_expression** `user2type<var_base*>::invoke(L,-1)->get(L)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L593) **call_expression** `lua_remove(L, -2)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L595) **call_expression** `lua_isnil(L,-1)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L595) **if_statement** `if(lua_isnil(L,-1))`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L597) **call_expression** `lua_remove(L,-1)`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L598) **call_expression** `invoke_parent(L)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L599) **call_expression** `lua_isnil(L,-1)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L599) **if_statement** `if(lua_isnil(L,-1))`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L601) **call_expression** `lua_pushfstring(L, "<string>", lua_tostring(L, 2))`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L601) **call_expression** `lua_tostring(L, 2)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L602) **call_expression** `lua_error(L)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L606) **call_expression** `lua_remove(L,-2)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L608) **return_statement** `return 1;`


### lua_tinker::meta_set — [L612–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L612-L630)

`int lua_tinker::meta_set(lua_State *L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L614) **call_expression** `lua_getmetatable(L,1)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L615) **call_expression** `lua_pushvalue(L,2)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L616) **call_expression** `lua_rawget(L,-2)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L618) **call_expression** `lua_isuserdata(L,-1)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L618) **if_statement** `if(lua_isuserdata(L,-1))`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L620) **call_expression** `user2type<var_base*>::invoke(L,-1)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L620) **call_expression** `user2type<var_base*>::invoke(L,-1)->set(L)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L622) **call_expression** `lua_isnil(L, -1)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L622) **if_statement** `if(lua_isnil(L, -1))`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L624) **call_expression** `lua_pushvalue(L,2)`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L625) **call_expression** `lua_pushvalue(L,3)`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L626) **call_expression** `lua_rawset(L, -4)`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L628) **call_expression** `lua_settop(L, 3)`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L629) **return_statement** `return 0;`


### lua_tinker::push_meta — [L633–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L633-L637)

`void lua_tinker::push_meta(lua_State *L, const char* name)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L635) **call_expression** `lua_pushstring(L, name)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L636) **call_expression** `lua_gettable(L, LUA_GLOBALSINDEX)`


### lua_tinker::table_obj::table_obj — [L642–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L642-L656)

`lua_tinker::table_obj::table_obj(lua_State* L, int index) :m_L(L) ,m_index(index) ,m_ref(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L647) **call_expression** `lua_isnil(m_L, m_index)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L647) **if_statement** `if(lua_isnil(m_L, m_index))`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L649) **assignment_expression** `m_pointer = NULL`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L650) **call_expression** `lua_remove(m_L, m_index)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L654) **assignment_expression** `m_pointer = lua_topointer(m_L, m_index)`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L654) **call_expression** `lua_topointer(m_L, m_index)`


### lua_tinker::table_obj::~table_obj — [L658–664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L658-L664)

`lua_tinker::table_obj::~table_obj()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L660) **call_expression** `validate()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L660) **if_statement** `if(validate())`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L662) **call_expression** `lua_remove(m_L, m_index)`


### lua_tinker::table_obj::inc_ref — [L666–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L666-L669)

`void lua_tinker::table_obj::inc_ref()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L668) **update_expression** `++m_ref`


### lua_tinker::table_obj::dec_ref — [L671–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L671-L675)

`void lua_tinker::table_obj::dec_ref()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L673) **binary_expression** `--m_ref == 0`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L673) **if_statement** `if(--m_ref == 0)`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L673) **update_expression** `--m_ref`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L674) **delete_expression** `delete this`


### lua_tinker::table_obj::validate — [L677–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L677-L706)

`bool lua_tinker::table_obj::validate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L679) **binary_expression** `m_pointer != NULL`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L679) **if_statement** `if(m_pointer != NULL)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L681) **binary_expression** `m_pointer == lua_topointer(m_L, m_index)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L681) **call_expression** `lua_topointer(m_L, m_index)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L681) **if_statement** `if(m_pointer == lua_topointer(m_L, m_index))`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L683) **return_statement** `return true;`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L687) **call_expression** `lua_gettop(m_L)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L687) **init_declarator** `top = lua_gettop(m_L)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L689) **binary_expression** `i<=top`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L689) **for_statement** `for(int i=1; i<=top; ++i)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L689) **init_declarator** `i=1`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L689) **update_expression** `++i`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L691) **binary_expression** `m_pointer == lua_topointer(m_L, i)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L691) **call_expression** `lua_topointer(m_L, i)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L691) **if_statement** `if(m_pointer == lua_topointer(m_L, i))`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L693) **assignment_expression** `m_index = i`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L694) **return_statement** `return true;`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L698) **assignment_expression** `m_pointer = NULL`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L699) **return_statement** `return false;`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L704) **return_statement** `return false;`


### lua_tinker::table::table — [L711–718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L711-L718)

`lua_tinker::table::table(lua_State* L)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L713) **call_expression** `lua_newtable(L)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L715) **assignment_expression** `m_obj = new table_obj(L, lua_gettop(L))`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L715) **call_expression** `lua_gettop(L)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L715) **new_expression** `new table_obj(L, lua_gettop(L))`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L717) **call_expression** `m_obj->inc_ref()`


### lua_tinker::table::table — [L720–736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L720-L736)

`lua_tinker::table::table(lua_State* L, const char* name)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L722) **call_expression** `lua_pushstring(L, name)`
- [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L723) **call_expression** `lua_gettable(L, LUA_GLOBALSINDEX)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L725) **binary_expression** `lua_istable(L, -1) == 0`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L725) **call_expression** `lua_istable(L, -1)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L725) **if_statement** `if(lua_istable(L, -1) == 0)`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L727) **call_expression** `lua_pop(L, 1)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L729) **call_expression** `lua_newtable(L)`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L730) **call_expression** `lua_pushstring(L, name)`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L731) **call_expression** `lua_pushvalue(L, -2)`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L732) **call_expression** `lua_settable(L, LUA_GLOBALSINDEX)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L735) **assignment_expression** `m_obj = new table_obj(L, lua_gettop(L))`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L735) **call_expression** `lua_gettop(L)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L735) **new_expression** `new table_obj(L, lua_gettop(L))`


### lua_tinker::table::table — [L738–748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L738-L748)

`lua_tinker::table::table(lua_State* L, int index)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L740) **binary_expression** `index < 0`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L740) **if_statement** `if(index < 0)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L742) **assignment_expression** `index = lua_gettop(L) + index + 1`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L742) **binary_expression** `lua_gettop(L) + index`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L742) **binary_expression** `lua_gettop(L) + index + 1`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L742) **call_expression** `lua_gettop(L)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L745) **assignment_expression** `m_obj = new table_obj(L, index)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L745) **new_expression** `new table_obj(L, index)`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L747) **call_expression** `m_obj->inc_ref()`


### lua_tinker::table::table — [L750–755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L750-L755)

`lua_tinker::table::table(const table& input)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L752) **assignment_expression** `m_obj = input.m_obj`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L754) **call_expression** `m_obj->inc_ref()`


### lua_tinker::table::~table — [L757–760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L757-L760)

`lua_tinker::table::~table()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L759) **call_expression** `m_obj->dec_ref()`


## Call-name cross-reference candidates
- [`call_stack`](../../../symbols/98.md#sym-98185d5609ef6aa5149fdc107629309ffb17f29c): [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L238), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L247)
- [`dec_ref`](../../../symbols/93.md#sym-936a4fb5976cb23550639826ca6178a021568ea4): [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L759)
- [`dobuffer`](../../../symbols/f9.md#sym-f93649b94039aa50abfc2cba15bbd8c488bdc3b1): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L188)
- [`get`](../../../symbols/78.md#sym-783923e57ba5e8f1044632c31fd806ee24814bb5): [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L592)
- [`inc_ref`](../../../symbols/81.md#sym-814b283559373a62449d65eb88155c78d4b36630): [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L717), [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L747), [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L754)
- [`init_s64`](../../../symbols/55.md#sym-5518946e04441e909d79bb1ed5e5f27c36d32cb2): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L25)
- [`init_u64`](../../../symbols/dc.md#sym-dcd153562d38d62da76bd17bedad1f6607905915): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L26)
- [`invoke`](../../../symbols/d6.md#sym-d6aa1f3a789f3f3108666e0ac807ca5ca7dc5fa5): [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L592), [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L620)
- [`invoke_parent`](../../../symbols/de.md#sym-de262381a0665a72fdb209f72979d5ccb97cc175): [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L577), [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L598)
- [`luaL_loadbuffer`](../../../symbols/69.md#sym-69dbf01dbfc26d3db2fdbbeaee75362fdc212064): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L199)
- [`luaL_loadfile`](../../../symbols/4d.md#sym-4d6d55445f32719fc15456f49f40569b17194693): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L172)
- [`lua_call`](../../../symbols/f6.md#sym-f632e91bf017fe483ee7d01018e8213e050e067f): [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L272)
- [`lua_error`](../../../symbols/6f.md#sym-6f6b8d5bbb52329665fa70c1bfccd43af4f503ee): [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L602)
- [`lua_getinfo`](../../../symbols/79.md#sym-798a12cf117b1ca3279d26f5421416c25cb5f514): [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L220)
- [`lua_getmetatable`](../../../symbols/62.md#sym-621a9a90e02a612851f12fd473537473e80625c5): [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L586), [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L614)
- [`lua_getstack`](../../../symbols/8f.md#sym-8f121752dc757b89a3f2a270a37fbf085b98d6ba): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L218)
- [`lua_gettable`](../../../symbols/93.md#sym-937eea36347440e5fcf0e3a2d49b2473af0a84b8): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L268), [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L526), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L534), [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L636), [L723](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L723)
- [`lua_gettop`](../../../symbols/41.md#sym-41d075f1c4d1e79b6e07a116869f81c0509a1144): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L170), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L195), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L284), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L286), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L556), [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L687), [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L715), [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L735), [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L742)
- [`lua_isboolean`](../../../symbols/ba.md#sym-bad021c0e6b6e2f88801b358c1156c2afebd46e5): [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L399)
- [`lua_isfunction`](../../../symbols/1a.md#sym-1a328c044b4418685c504472ab8ae6aff3c82cea): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L269)
- [`lua_isnil`](../../../symbols/00.md#sym-0026560db7f4b72c4db0a74d6bd1fe162b94e209): [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L570), [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L595), [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L599), [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L622), [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L647)
- [`lua_isnumber`](../../../symbols/7b.md#sym-7ba04ce1c8cc281d1dc3c6bd698b19aff622a6bd): [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L414), [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L422)
- [`lua_istable`](../../../symbols/b5.md#sym-b56fdad36d8abdd8710b8f448d398d0bcd23865d): [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L566), [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L725)
- [`lua_isuserdata`](../../../symbols/c3.md#sym-c3c76d4b1f3291f64519beeaf88f373ed5b9c403): [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L590), [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L618)
- [`lua_newtable`](../../../symbols/91.md#sym-9196bd91bb7576b1be5ae997b06cab1bd82ba057): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L72), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L139), [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L713), [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L729)
- [`lua_newuserdata`](../../../symbols/36.md#sym-3641d0dc55f76e80e98aafc9425f1fc69dc9e177): [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L524), [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L532)
- [`lua_pcall`](../../../symbols/6b.md#sym-6b2414cca69b6a6d7734952e4479c4c7e40bc602): [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L174), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L201)
- [`lua_pop`](../../../symbols/3a.md#sym-3a84abf2ad1bc67eb677f8b2792cbaec7ee8765c): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L182), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L209), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L277), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L550), [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L727)
- [`lua_pushboolean`](../../../symbols/cb.md#sym-cb9a249b1f89670444f2bf5a75f348f58c2dbe61): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130), [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L512)
- [`lua_pushcclosure`](../../../symbols/12.md#sym-12298529697a9cf1b73fb5edbd3345bf587b0cf9): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L79), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L83), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L87), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L91), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L146), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L150), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L154), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L158), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L169), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L194)
- [`lua_pushfstring`](../../../symbols/7e.md#sym-7ef4c94cea99414e5f266156046081afe490b907): [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L601)
- [`lua_pushnil`](../../../symbols/95.md#sym-958e215cf7c85e0d8236a3fe61ca66d0998b32e5): [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L518)
- [`lua_pushnumber`](../../../symbols/75.md#sym-7547c248fba599e1a298075a9327c7b9dfd5dcf8): [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L440), [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L446), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L452), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L458), [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L464), [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L470), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L476), [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L482), [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L488), [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L494)
- [`lua_pushstring`](../../../symbols/84.md#sym-847d0db960681b04aaa6ac56045731f9625a81fd): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L42), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L71), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L75), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L78), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L82), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L86), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L90), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L109), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L138), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L141), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L142), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L145), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L149), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L153), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L157), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L267), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L271), [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L500), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L506), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L525), [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L533), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L564), [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L635), [L722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L722), [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L730)
- [`lua_pushvalue`](../../../symbols/33.md#sym-33bd34e2746e2230c9cb2ac61466183cbcec65d7): [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L541), [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L568), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L587), [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L615), [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L624), [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L625), [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L731)
- [`lua_rawget`](../../../symbols/45.md#sym-453f3ff0805e03b9ca41ac071befa0c7401b3faf): [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L565), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L569), [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L588), [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L616)
- [`lua_rawset`](../../../symbols/ce.md#sym-cedb8fcb8980649442a0db7ce7ee9782b6383f3d): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L76), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L80), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L84), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L88), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L92), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L143), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L147), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L151), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L155), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L159), [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L626)
- [`lua_remove`](../../../symbols/96.md#sym-96f6042d1e7aa1eaf1c4e46041e7c1dbfc5b39c9): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L181), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L208), [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L572), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L576), [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L578), [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L593), [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L597), [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L606), [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L650), [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L662)
- [`lua_setmetatable`](../../../symbols/30.md#sym-30090be00782afa9fca6b89da01c624eef7c9153): [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L527), [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L535)
- [`lua_settable`](../../../symbols/ed.md#sym-ed12596bd702bbef0d60edeed3c1c0512606b7a7): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L94), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L161), [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L732)
- [`lua_settop`](../../../symbols/fd.md#sym-fd95b29fdac9ae3a5f2f9ff1e180bf4a20288f10): [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L628)
- [`lua_toboolean`](../../../symbols/6f.md#sym-6fcb8673b5734e44237a477ecc4a0686703c74bc): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294), [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L400)
- [`lua_tonumber`](../../../symbols/d7.md#sym-d778b38e96455e8c69c322b30a66a5f671d303b0): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L339), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L345), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L351), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L357), [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L363), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L369), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L375), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L381), [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L387), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L393), [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L402), [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L415), [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L423)
- [`lua_topointer`](../../../symbols/95.md#sym-95c8672f426f34974458893768a9e552e6d7f15b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L39), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L107), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L654), [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L681), [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L691)
- [`lua_tostring`](../../../symbols/29.md#sym-2985285b05e8fad33f14c145232f9d2b47b2907d): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L178), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L205), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L245), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L327), [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L333), [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L601)
- [`lua_touserdata`](../../../symbols/4f.md#sym-4fca87a78b0d16f1d9efad32a4ae73995549c9c6): [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L417), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L425)
- [`lua_type`](../../../symbols/9f.md#sym-9f7e019adf4e9ca6d493a2cabae66253575e86e5): [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L288), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L291), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L315)
- [`lua_typename`](../../../symbols/eb.md#sym-eb78378595576e6f2ea13fdee5dff47a9344a2a1): [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L291), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L315)
- [`memcmp`](../../../symbols/f7.md#sym-f7d1d081ce689f65415b0bb7b2c869f919d84e2f): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L49), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L56), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L63), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L116), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L123), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L130)
- [`print_error`](../../../symbols/42.md#sym-426efffde996acbb902940683eb549fd69f00c86): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L178), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L205), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L226), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L234), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L236), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L245), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L285), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L291), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L294), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L297), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L300), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L303), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L306), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L309), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L312), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L315)
- [`printf`](../../../symbols/df.md#sym-df39b4caf493869772ff3a0f95cca6a9ae7934dc): [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L276)
- [`set`](../../../symbols/65.md#sym-65c10dc3549fe07424148a8a4790a3341ecbc253): [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L620)
- [`sprintf`](../../../symbols/28.md#sym-28e7617692334dfe7e5fa6201d64cc35b4288116): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L39), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L107)
- [`strlen`](../../../symbols/6c.md#sym-6c19df52f4536474beeb594b4c186a34750bfbba): [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L188)
- [`table`](../../../symbols/c3.md#sym-c3ee137d4f22eb06ed1351d644f3674592c90836): [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L431), [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L556)
- [`to_lua`](../../../symbols/92.md#sym-9248af106a5719aab0637202c3e3d85682d189d1): [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L518)
- [`va_end`](../../../symbols/5a.md#sym-5a3ba1f41fca8224bf489cd8b80fbede9b391857): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L265)
- [`va_start`](../../../symbols/de.md#sym-de59d14e3fe43a9f2e74cffa7e24dd9a0320e01d): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L258)
- [`validate`](../../../symbols/e2.md#sym-e204d28a2874f6123747650d3e4003d4357d75eb): [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L660)
- [`vsprintf`](../../../symbols/63.md#sym-63c5f354d8b9c1fe97e8fd16a956a42f77bf54e8): [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L263)


## Lexical fallback (review macro or parser coverage)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L23) `void lua_tinker::init(lua_State *L)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L32) `static int tostring_s64(lua_State *L)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L47) `static int eq_s64(lua_State *L)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L54) `static int lt_s64(lua_State *L)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L61) `static int le_s64(lua_State *L)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L68) `void lua_tinker::init_s64(lua_State *L)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L100) `static int tostring_u64(lua_State *L)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L114) `static int eq_u64(lua_State *L)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L121) `static int lt_u64(lua_State *L)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L128) `static int le_u64(lua_State *L)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L135) `void lua_tinker::init_u64(lua_State *L)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L167) `void lua_tinker::dofile(lua_State *L, const char *filename)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L176) `else`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L186) `void lua_tinker::dostring(lua_State *L, const char* buff)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L192) `void lua_tinker::dobuffer(lua_State *L, const char* buff, size_t len, const char* source)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/lua_tinker.cpp#L203) `else`
