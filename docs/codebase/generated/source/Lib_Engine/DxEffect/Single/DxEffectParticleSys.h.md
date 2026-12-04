# RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h

Source: [RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h)

- Encoding: `cp949`; lines: 644
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L5) `DxEffSingle.h` — relative-exact: [RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSingle.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L7) `dxsimplemeshman.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSimpleMeshMan.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L8) `CMemPool.h` — basename-candidate: [RanSource/Lib_Engine/Common/CMemPool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Common/CMemPool.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L2-L3) **preproc_def** `#define __CPARTICLESYSTEM_H_`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L12-L13) **preproc_def** `#define USERANGE 0x00000001 // 범위 체크`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L13-L14) **preproc_def** `#define USESPHERE 0x00000002 // 구 체크`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L14-L15) **preproc_def** `#define USERANGEHIGH 0x00000004 // 범위 회전 체크`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L15-L16) **preproc_def** `#define USEROTATEL 0x00000008 // 회전 체크`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L16-L17) **preproc_def** `#define USECOLLISION 0x00000020 // 파티클 충돌 체크`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L17-L18) **preproc_def** `#define USEATTRACTION 0x00000040 // 자력`
- [L18–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L18-L19) **preproc_def** `#define USECENTER 0x00000080 // 모이기`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L19-L20) **preproc_def** `#define USEDIRECTION 0x00000100 // 퍼지는 방향이 있죠..`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L20-L21) **preproc_def** `#define USETEXSCALE 0x00000200 // 텍스쳐 늘이기`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L21-L22) **preproc_def** `#define USETEXROTATE 0x00000400 // 텍스쳐 회전`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L22-L23) **preproc_def** `#define USEMESH 0x00000800 // 메쉬 사용 체크`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L23-L24) **preproc_def** `#define USEPARENTROTATEWORLD 0x00001000 // 부모의 회전 매트릭스 적용 함 -_-; 다른 방법 없을까? 월드 에디트 용`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L24-L25) **preproc_def** `#define USEPARENTMOVE 0x00002000 // 부모의 이동 매트릭스 적용 함 -_-; 다른 방법 없을까?`
- [L25–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L25-L26) **preproc_def** `#define USEPARENTROTATE 0x00008000 // 부모의 이동 매트릭스 적용 함 -_-; 다른 방법 없을까?`
- [L26–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L26-L27) **preproc_def** `#define USESEQUENCE 0x00010000 // 시퀀스 효과 삽입`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L27-L28) **preproc_def** `#define USESEQUENCELOOP 0x00020000 // 시퀀스 효과 루프 돌기`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L28-L29) **preproc_def** `#define USEBILLBOARDALL 0x00040000 // 모든 파티클에 빌보드 적용 시키기`
- [L29–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L29-L30) **preproc_def** `#define USEBILLBOARDUP 0x00080000 // 빌보드 했을 때 빠닥 세우기 하자.!!`
- [L30–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L30-L31) **preproc_def** `#define USETEXTURE 0x00100000 // USEMESH, UESTEXTURE, USEMESH+UESTEXTURE 3가지 경우를 만들 수 있다.`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L31-L32) **preproc_def** `#define USEBEZIER_P 0x00200000 // 추가 파티클..( 시간이 너무 짧을 때, 이동 할 때 사용한다. )`
- [L32–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L32-L33) **preproc_def** `#define USEGROUND 0x00400000 // 지면 효과`
- [L33–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L33-L34) **preproc_def** `#define USEFROMTO 0x00800000 // 어디에서 어디로 목표가 이동한다.`
- [L34–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L34-L35) **preproc_def** `#define USEGROUNDATTACH 0x01000000 // 지면에 파티클이 달라 붙는다.`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L35-L36) **preproc_def** `#define USEHEIGHTNO 0x02000000 // 높이값의 변화가 없도록 한다.`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L36-L37) **preproc_def** `#define USENORMAL2 0x04000000 // 노멀`
- [L37–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L37-L38) **preproc_def** `#define USEGROUNDTEX 0x08000000 // 지면 TEX 사용`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L38-L39) **preproc_def** `#define USERANDOMPLAY 0x10000000 // 랜덤한 효과의 생성`
- [L39–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L39-L40) **preproc_def** `#define USERANDOMDIRECT 0x20000000 // 랜덤한 효과의 생성 때의 랜덤 방향`
- [L40–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L40-L41) **preproc_def** `#define USENEWEFF 0x40000000 // 새로운 효과의 생성`
- [L41–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L41-L42) **preproc_def** `#define USENEWEFF_END 0x80000000 // 새로운 효과의 생성.. 부모효과의 끝에 생성시킨다. < 보통은 처음부터 유지 >`
- [L42–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L42-L43) **preproc_def** `#define USENEWEFF_END_STOP 0x00000010 // 새로운 효과의 생성.. 부모효과의 끝에 생성시킨다. 부모는 움직임을 멈춘다.`
- [L45–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L45-L46) **preproc_def** `#define USEGOTOCENTER 0x00004000 // 센터 방향으로 이동 시킴`
- [L47–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L47-L48) **preproc_def** `#define STRING_NUM_256 256`
- [L51–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L51-L52) **preproc_function_def** `#define Clamp(x, min, max) ( x = (x<min ? min : x<max ? x : max) )`
- [L53–339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L53-L339) **struct_specifier** `PARTICLESYS_PROPERTY`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L55) **enumerator** `TYPEID = EFFSINGLE_PARTICE`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L57) **field_declaration** `static const char NAME[];`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L58) **field_declaration** `const static DWORD VERSION;`
- [L63–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L63-L149) **struct_specifier** `PROPERTY`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L67) **field_declaration** `D3DXVECTOR3 m_vGVelocity;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L68) **field_declaration** `D3DXVECTOR3 m_vGGravityStart;`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L69) **field_declaration** `D3DXVECTOR3 m_vGGravityEnd;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L71) **field_declaration** `D3DXVECTOR2 m_vPlayTime;`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L72) **field_declaration** `D3DXVECTOR2 m_vSleepTime;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L74) **field_declaration** `DWORD m_dwFlag;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L76) **field_declaration** `DWORD m_dwDummy;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L78) **field_declaration** `int m_iCenterPoint;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L80) **field_declaration** `D3DXVECTOR3 m_vRange;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L81) **field_declaration** `float m_fRangeRate;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L82) **field_declaration** `float m_fRotateAngel;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L84) **field_declaration** `float m_fRotateLAngel;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L86) **field_declaration** `float m_fRotateLRate1;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L87) **field_declaration** `float m_fRotateLRate2;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L89) **field_declaration** `float m_fLengthStart;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L90) **field_declaration** `float m_fLengthMid1;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L91) **field_declaration** `float m_fLengthMid2;`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L92) **field_declaration** `float m_fLengthEnd;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L94) **field_declaration** `DWORD m_uParticlesPerSec;`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L96) **field_declaration** `char m_szTexture[STRING_NUM_256];`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L97) **field_declaration** `char m_szMeshFile[STRING_NUM_256];`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L98) **field_declaration** `char m_szEffFile[STRING_NUM_256];`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L102) **field_declaration** `D3DXVECTOR3 m_vWindDir;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L104) **field_declaration** `float m_fTexRotateAngel;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L106) **field_declaration** `D3DXVECTOR4 m_vTexScale;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L108) **field_declaration** `float m_fGravityStart;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L109) **field_declaration** `float m_fGravityVar;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L110) **field_declaration** `float m_fGravityEnd;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L112) **field_declaration** `float m_fSizeStart;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L113) **field_declaration** `float m_fSizeVar;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L114) **field_declaration** `float m_fSizeEnd;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L116) **field_declaration** `float m_fAlphaRate1;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L117) **field_declaration** `float m_fAlphaRate2;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L119) **field_declaration** `float m_fAlphaStart;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L120) **field_declaration** `float m_fAlphaMid1;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L121) **field_declaration** `float m_fAlphaMid2;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L122) **field_declaration** `float m_fAlphaEnd;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L124) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L125) **field_declaration** `D3DXCOLOR m_cColorVar;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L126) **field_declaration** `D3DXCOLOR m_cColorEnd;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L128) **field_declaration** `float m_fSpeed;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L129) **field_declaration** `float m_fSpeedVar;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L131) **field_declaration** `float m_fLife;`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L132) **field_declaration** `float m_fLifeVar;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L134) **field_declaration** `float m_fTheta;`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L136) **field_declaration** `int m_nCol;`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L137) **field_declaration** `int m_nRow;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L138) **field_declaration** `float m_fAniTime;`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L140) **field_declaration** `int m_nBlend;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L141) **field_declaration** `int m_nPower;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L155) **field_declaration** `PROPERTY m_Property;`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L160) **field_declaration** `D3DXVECTOR3 m_vGVelocity;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L161) **field_declaration** `D3DXVECTOR3 m_vGGravityStart;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L162) **field_declaration** `D3DXVECTOR3 m_vGGravityEnd;`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L164) **field_declaration** `D3DXVECTOR2 m_vPlayTime;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L165) **field_declaration** `D3DXVECTOR2 m_vSleepTime;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L167) **field_declaration** `DWORD m_dwFlag;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L169) **field_declaration** `DWORD m_dwDummy;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L171) **field_declaration** `int m_iCenterPoint;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L173) **field_declaration** `D3DXVECTOR3 m_vRange;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L174) **field_declaration** `float m_fRangeRate;`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L175) **field_declaration** `float m_fRotateAngel;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L177) **field_declaration** `float m_fRotateLAngel;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L179) **field_declaration** `float m_fRotateLRate1;`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L180) **field_declaration** `float m_fRotateLRate2;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L182) **field_declaration** `float m_fLengthStart;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L183) **field_declaration** `float m_fLengthMid1;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L184) **field_declaration** `float m_fLengthMid2;`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L185) **field_declaration** `float m_fLengthEnd;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L187) **field_declaration** `DWORD m_uParticlesPerSec;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L189) **field_declaration** `char m_szTexture[STRING_NUM_256];`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L190) **field_declaration** `char m_szMeshFile[STRING_NUM_256];`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L191) **field_declaration** `char m_szEffFile[STRING_NUM_256];`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L195) **field_declaration** `D3DXVECTOR3 m_vWindDir;`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L197) **field_declaration** `float m_fTexRotateAngel;`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L199) **field_declaration** `D3DXVECTOR4 m_vTexScale;`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L201) **field_declaration** `float m_fGravityStart;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L202) **field_declaration** `float m_fGravityVar;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L203) **field_declaration** `float m_fGravityEnd;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L205) **field_declaration** `float m_fSizeStart;`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L206) **field_declaration** `float m_fSizeVar;`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L207) **field_declaration** `float m_fSizeEnd;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L209) **field_declaration** `float m_fAlphaRate1;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L210) **field_declaration** `float m_fAlphaRate2;`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L212) **field_declaration** `float m_fAlphaStart;`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L213) **field_declaration** `float m_fAlphaMid1;`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L214) **field_declaration** `float m_fAlphaMid2;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L215) **field_declaration** `float m_fAlphaEnd;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L217) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L218) **field_declaration** `D3DXCOLOR m_cColorVar;`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L219) **field_declaration** `D3DXCOLOR m_cColorEnd;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L221) **field_declaration** `float m_fSpeed;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L222) **field_declaration** `float m_fSpeedVar;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L224) **field_declaration** `float m_fLife;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L225) **field_declaration** `float m_fLifeVar;`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L227) **field_declaration** `float m_fTheta;`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L229) **field_declaration** `int m_nCol;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L230) **field_declaration** `int m_nRow;`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L231) **field_declaration** `float m_fAniTime;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L233) **field_declaration** `int m_nBlend;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L234) **field_declaration** `int m_nPower;`
- [L238–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L238-L245) **struct_specifier** `D3DMESHVERTEX`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L240) **field_declaration** `D3DXVECTOR3 vPos;`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L241) **field_declaration** `D3DXVECTOR3 vNormal;`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L242) **field_declaration** `float tu, tv;`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L244) **field_declaration** `static const DWORD FVF;`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L248) **field_declaration** `DxSimMesh* m_pMesh;`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L249) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L250) **field_declaration** `EFF_PROPGROUP* m_pPropGroup;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L254) **field_declaration** `virtual DxEffSingle* NEWOBJ ();`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L255) **field_declaration** `virtual HRESULT LoadFile ( basestream &SFile, LPDIRECT3DDEVICEQ pd3dDevice );`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L256) **field_declaration** `virtual HRESULT SaveFile ( CSerialFile &SFile );`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L258) **field_declaration** `virtual HRESULT InitDeviceObjects(LPDIRECT3DDEVICEQ pd3dDevice);`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L259) **field_declaration** `virtual HRESULT DeleteDeviceObjects();`
- [L341–642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L341-L642) **class_specifier** `DxEffectParticleSys`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L346) **field_declaration** `const static DWORD TYPEID;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L347) **field_declaration** `const static DWORD FLAG;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L348) **field_declaration** `const static char NAME[];`
- [L358–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L358-L365) **struct_specifier** `D3DVERTEX`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L360) **field_declaration** `D3DXVECTOR3 vPos;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L361) **field_declaration** `D3DCOLOR Diffuse;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L362) **field_declaration** `D3DXVECTOR2 vTex;`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L364) **field_declaration** `static const DWORD FVF;`
- [L367–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L367-L374) **struct_specifier** `D3DPARTICLEVERTEX`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L369) **field_declaration** `D3DXVECTOR3 vPos;`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L370) **field_declaration** `float fSize;`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L371) **field_declaration** `D3DXVECTOR4 Diffuse;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L373) **field_declaration** `static const DWORD FVF;`
- [L376–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L376-L433) **struct_specifier** `PARTICLE`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L379) **field_declaration** `D3DXVECTOR3 m_vPrevLocation;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L380) **field_declaration** `D3DXVECTOR3 m_vLocation;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L381) **field_declaration** `D3DXVECTOR3 m_vVelocity;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L383) **field_declaration** `float m_fAlphaTime1;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L384) **field_declaration** `float m_fAlphaTime2;`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L386) **field_declaration** `float m_fAlpha;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L387) **field_declaration** `float m_fAlphaDelta1;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L388) **field_declaration** `float m_fAlphaDelta2;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L389) **field_declaration** `float m_fAlphaDelta3;`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L391) **field_declaration** `D3DXVECTOR4 m_cColor;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L392) **field_declaration** `D3DXVECTOR3 m_cColorDelta;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L394) **field_declaration** `float m_fAge;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L395) **field_declaration** `float m_fLifetime;`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L397) **field_declaration** `float m_fSize;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L398) **field_declaration** `float m_fSizeDelta;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L400) **field_declaration** `float m_fGravity;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L401) **field_declaration** `float m_fGravityDelta;`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L403) **field_declaration** `D3DXVECTOR2 m_vTexScale;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L404) **field_declaration** `D3DXVECTOR2 m_vTexScaleDelta;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L406) **field_declaration** `float m_fTexRotateAngel;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L407) **field_declaration** `float m_fTexRotateAngelSum;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L409) **field_declaration** `int m_nNowSprite;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L410) **field_declaration** `BOOL m_bSequenceRoop;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L412) **field_declaration** `D3DXMATRIX m_matRotate;`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L414) **field_declaration** `bool m_bCollision;`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L416) **field_declaration** `D3DXVECTOR3 m_vForceFull;`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L417) **field_declaration** `float m_fForceVar;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L419) **field_declaration** `BOOL m_bPlay;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L420) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L421) **field_declaration** `DxEffSingleGroup* m_pSingleGroup;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L424) **declaration** `PARTICLE();`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L425) **declaration** `~PARTICLE();`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L428) **field_declaration** `BOOL FrameMove( float fTimeDelta, D3DXVECTOR3 *pAttractLoc, D3DXVECTOR3 *pGravity, BOOL bFromTo, DWORD dwFlag );`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L429) **field_declaration** `void CreateSingleGroup( LPDIRECT3DDEVICEQ pd3dDevice, EFF_PROPGROUP* pPropGroup );`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L432) **field_declaration** `PARTICLE *m_pNext;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L434) **type_definition** `typedef PARTICLE* LPPARTICLE;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L436) **type_definition** `typedef CMemPool<DxEffectParticleSys::PARTICLE> PARTICLEPOOL;`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L441) **field_declaration** `static const float MIN_SPEED;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L442) **field_declaration** `static const float MIN_LIFETIME;`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L443) **field_declaration** `static const float MIN_SIZE;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L444) **field_declaration** `static const float MIN_GRAVITY;`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L445) **field_declaration** `static const float MIN_ALPHA;`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L447) **field_declaration** `static const float MAX_SPEED;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L448) **field_declaration** `static const float MAX_LIFETIME;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L449) **field_declaration** `static const float MAX_SIZE;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L450) **field_declaration** `static const float MAX_GRAVITY;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L451) **field_declaration** `static const float MAX_ALPHA;`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L453) **field_declaration** `static const float _SCALEFACT_PAR;`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L458) **field_declaration** `static BOOL VAILEDDEVICE;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L459) **field_declaration** `static const DWORD MAX_PARTICLES;`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L460) **field_declaration** `static LPDIRECT3DINDEXBUFFERQ m_pIBuffer;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L462) **field_declaration** `static D3DVERTEX* m_pVertices;`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L464) **field_declaration** `static const char m_strParticle[];`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L465) **field_declaration** `static const DWORD m_dwParticleVertexShader[];`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L466) **field_declaration** `static DWORD m_dwPointSpriteSh;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L468) **field_declaration** `static PARTICLEPOOL* m_pParticlePool;`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L470) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedRenderStats;`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L471) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawRenderStats;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L473) **field_declaration** `static D3DXVECTOR3 START_POS;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L474) **field_declaration** `static D3DXVECTOR3 TARGET_POS;`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L477) **field_declaration** `static HRESULT CreateDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L478) **field_declaration** `static HRESULT ReleaseDevice ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L479) **field_declaration** `static void OnInitDevice_STATIC();`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L480) **field_declaration** `static void OnDeleteDevice_STATIC();`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L482) **field_declaration** `static void PutSleepParticle ( PARTICLE* pParticle );`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L483) **field_declaration** `static void PutSleepParticles ( PARTICLE* pParticles );`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L489) **declaration** `DxEffectParticleSys ();`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L490) **declaration** `virtual ~DxEffectParticleSys ();`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L493) **field_declaration** `void NewParticleCreate( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX &matComb, D3DXVECTOR3 vPos_NowPrev );`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L494) **field_declaration** `void SetMatrix( D3DXMATRIX &matWorld, D3DXMATRIX &matComb );`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L497) **field_declaration** `virtual void CheckAABBBox( D3DXVECTOR3& vMax, D3DXVECTOR3& vMin );`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L500) **field_declaration** `virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L501) **field_declaration** `virtual HRESULT InvalidateDeviceObjects ();`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L504) **field_declaration** `virtual HRESULT FrameMove ( float fTime, float fElapsedTime );`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L505) **field_declaration** `virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice, D3DXMATRIX &matComb );`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L507) **field_declaration** `virtual HRESULT FinalCleanup();`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L517) **field_declaration** `DWORD m_uParticlesAlive;`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L519) **field_declaration** `DWORD m_uParticlesCreated;`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L521) **field_declaration** `float m_fElapsedTime;`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L524) **field_declaration** `float m_fEmissionResidue;`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L525) **field_declaration** `LPPARTICLE m_pParticleHead;`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L527) **field_declaration** `LPDIRECT3DDEVICEQ m_pd3dDevice;`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L528) **field_declaration** `D3DXMATRIX m_matWorld;`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L530) **field_declaration** `float m_fRotateAngelSum;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L531) **field_declaration** `float m_fRotateLAngelSum;`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L532) **field_declaration** `float m_fElapsedTimeSum;`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L534) **field_declaration** `float m_fAlphaDelta1;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L535) **field_declaration** `float m_fAlphaDelta2;`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L536) **field_declaration** `float m_fAlphaDelta3;`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L538) **field_declaration** `float m_fAlphaTime1;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L539) **field_declaration** `float m_fAlphaTime2;`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L541) **field_declaration** `float m_fRotateLDelta1;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L542) **field_declaration** `float m_fRotateLDelta2;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L543) **field_declaration** `float m_fRotateLDelta3;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L545) **field_declaration** `float m_fRotateLTime1;`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L546) **field_declaration** `float m_fRotateLTime2;`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L548) **field_declaration** `D3DXVECTOR2 m_vTexScale;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L549) **field_declaration** `D3DXVECTOR2 m_vTexScaleDelta;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L556) **field_declaration** `D3DXVECTOR3 m_vGLocation;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L557) **field_declaration** `D3DXVECTOR3 m_vGPrevLocation;`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L559) **field_declaration** `D3DXVECTOR3 m_vGVelocity;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L561) **field_declaration** `D3DXVECTOR3 m_vGGravity;`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L562) **field_declaration** `D3DXVECTOR3 m_vGGravityDelta;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L564) **field_declaration** `DWORD m_dwFlag;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L565) **field_declaration** `int m_iCenterPoint;`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L567) **field_declaration** `D3DXVECTOR3 m_vRange;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L568) **field_declaration** `float m_fRangeRate;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L569) **field_declaration** `float m_fRotateAngel;`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L571) **field_declaration** `float m_fRotateLAngel;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L573) **field_declaration** `float m_fLength;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L575) **field_declaration** `int m_nPower;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L576) **field_declaration** `int m_nBlend;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L578) **field_declaration** `BOOL m_bRandomPlay;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L579) **field_declaration** `float m_fRandomPlayTime;`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L580) **field_declaration** `D3DXVECTOR3 m_vPlayTime;`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L581) **field_declaration** `D3DXVECTOR3 m_vSleepTime;`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L582) **field_declaration** `int m_nCountR;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L583) **field_declaration** `D3DXMATRIX m_matRandomR;`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L586) **field_declaration** `DxSimMesh* m_pMesh;`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L587) **field_declaration** `EFF_PROPGROUP* m_pPropGroup;`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L589) **field_declaration** `std::string m_strTexture;`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L590) **field_declaration** `LPDIRECT3DTEXTUREQ m_pTexture;`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L591) **field_declaration** `std::string m_szCollTex;`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L592) **field_declaration** `LPDIRECT3DTEXTUREQ m_pCollTEX;`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L597) **field_declaration** `DWORD m_uParticlesPerSec;`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L599) **field_declaration** `D3DXVECTOR3 m_vWindDir;`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L601) **field_declaration** `float m_fTexRotateAngel;`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L603) **field_declaration** `float m_fGravityStart;`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L604) **field_declaration** `float m_fGravityVar;`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L605) **field_declaration** `float m_fGravityEnd;`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L607) **field_declaration** `float m_fSizeStart;`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L608) **field_declaration** `float m_fSizeVar;`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L609) **field_declaration** `float m_fSizeEnd;`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L611) **field_declaration** `float m_fAlpha;`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L613) **field_declaration** `D3DXCOLOR m_cColorStart;`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L614) **field_declaration** `D3DXCOLOR m_cColorVar;`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L615) **field_declaration** `D3DXCOLOR m_cColorEnd;`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L617) **field_declaration** `float m_fSpeed;`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L618) **field_declaration** `float m_fSpeedVar;`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L620) **field_declaration** `float m_fLife;`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L621) **field_declaration** `float m_fLifeVar;`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L623) **field_declaration** `D3DXMATRIX m_matRotate;`
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L625) **field_declaration** `float m_fTheta;`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L627) **field_declaration** `int m_nCol;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L628) **field_declaration** `int m_nRow;`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L629) **field_declaration** `float m_fAniTime;`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L631) **field_declaration** `int m_nAllSprite;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L632) **field_declaration** `float m_fTimeSum;`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L634) **field_declaration** `float m_fForceVar;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L637) **field_declaration** `D3DXMATRIX matPrevComb;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L640) **type_definition** `typedef CMemPool<DxEffectParticleSys> PARTICLESYSPOOL;`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L641) **field_declaration** `static PARTICLESYSPOOL* m_pPool;`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L1) `#ifndef __CPARTICLESYSTEM_H_`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L2) `#define __CPARTICLESYSTEM_H_`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L12) `#define USERANGE 0x00000001`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L13) `#define USESPHERE 0x00000002`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L14) `#define USERANGEHIGH 0x00000004`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L15) `#define USEROTATEL 0x00000008`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L16) `#define USECOLLISION 0x00000020`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L17) `#define USEATTRACTION 0x00000040`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L18) `#define USECENTER 0x00000080`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L19) `#define USEDIRECTION 0x00000100`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L20) `#define USETEXSCALE 0x00000200`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L21) `#define USETEXROTATE 0x00000400`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L22) `#define USEMESH 0x00000800`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L23) `#define USEPARENTROTATEWORLD 0x00001000`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L24) `#define USEPARENTMOVE 0x00002000`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L25) `#define USEPARENTROTATE 0x00008000`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L26) `#define USESEQUENCE 0x00010000`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L27) `#define USESEQUENCELOOP 0x00020000`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L28) `#define USEBILLBOARDALL 0x00040000`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L29) `#define USEBILLBOARDUP 0x00080000`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L30) `#define USETEXTURE 0x00100000`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L31) `#define USEBEZIER_P 0x00200000`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L32) `#define USEGROUND 0x00400000`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L33) `#define USEFROMTO 0x00800000`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L34) `#define USEGROUNDATTACH 0x01000000`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L35) `#define USEHEIGHTNO 0x02000000`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L36) `#define USENORMAL2 0x04000000`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L37) `#define USEGROUNDTEX 0x08000000`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L38) `#define USERANDOMPLAY 0x10000000`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L39) `#define USERANDOMDIRECT 0x20000000`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L40) `#define USENEWEFF 0x40000000`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L41) `#define USENEWEFF_END 0x80000000`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L42) `#define USENEWEFF_END_STOP 0x00000010`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L45) `#define USEGOTOCENTER 0x00004000`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L47) `#define STRING_NUM_256 256`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L51) `#define Clamp(x, min, max) ( x = (x<min ? min : x<max ? x : max) )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L644) `#endif`

## Function list
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L60) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L61) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L143–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L143-L148) `PROPERTY()` → [`PROPERTY`](../../../../symbols/27.md#sym-270be4f67efbcd132dfcd88a1e60b5ca9c489764)
- [L261–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L261-L338) `PARTICLESYS_PROPERTY () : EFF_PROPERTY(), m_vGVelocity(0,0,0), m_vGGravityStart(0.f,0.f,0.f), m_vGGravityEnd(0.f,0.f,0.f), m_vPlayTime(0.5f,5.f), m_vSleepTime(0.5f,5.f), m_vRange(5.f,0.f,5.f), m_fRangeRate(0.0f), m_fRotateAngel(200.f), m_fRotateLAngel(2.f), m_fRotateLRate1(25.f), m_fRotateLRate2(75.f), m_fLengthStart(0.f), m_fLengthMid1(2.f), m_fLengthMid2(1.f), m_fLengthEnd(0.f), m_uParticlesPerSec(10), m_vWindDir(0.f,0.f,0.f), m_fTexRotateAngel(10.f), m_vTexScale(1.f,1.f,1.f,30.f), // m_fGravityStart(0.0f), m_fGravityVar(0.0f), m_fGravityEnd(0.0f), m_fSizeStart(15.0f), m_fSizeVar(0.0f), m_fSizeEnd(15.0f), m_fAlphaRate1(25.0f), m_fAlphaRate2(75.0f), m_fAlphaStart(0.0f), m_fAlphaMid1(1.0f), m_fAlphaMid2(1.0f), m_fAlphaEnd(0.0f), m_cColorStart(1.0f,1.0f,1.0f,1.0f), m_cColorVar(0.0f,0.0f,0.0f,0.0f), m_cColorEnd(1.0f,1.0f,1.0f,1.0f), m_fSpeed(5.0f), m_fSpeedVar(0.0f), m_fLife(2.0f), m_fLifeVar(0.5f), m_fTheta(360.f), m_nCol(4), // 행 m_nRow(4), // 열 m_fAniTime(0.03f), // 설정 시간 m_nPower(1), m_nBlend(0), m_pMesh(NULL), m_pTexture(NULL), m_pPropGroup(NULL), m_dwDummy(0)` → [`PARTICLESYS_PROPERTY`](../../../../symbols/9e.md#sym-9e6a2255b17ab92db58ad8587249c1b1e8b5a5d2)
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L351) `virtual DWORD GetTypeID ()` → [`GetTypeID`](../../../../symbols/a7.md#sym-a7268ec1393e685a1acca00d489708a0893f0dff)
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L352) `virtual DWORD GetFlag ()` → [`GetFlag`](../../../../symbols/f5.md#sym-f576cd270458ab637742f67325fc1ed7b9255fb2)
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L353) `virtual const char* GetName ()` → [`GetName`](../../../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6)
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L485) `static PARTICLEPOOL* GetParticlePool ()` → [`GetParticlePool`](../../../../symbols/ef.md#sym-efd7c1ff95878cebbddf6e81a354b5c4104435e4)
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L511) `BOOL IsAttractive ()` → [`IsAttractive`](../../../../symbols/7d.md#sym-7d09b45b18ce78c48750eb3cc8ec6f11330cc7bd)
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L513) `void GetLocation ( D3DVECTOR& vLocation )` → [`GetLocation`](../../../../symbols/d3.md#sym-d356ec9f3ec666a876aea7047a2ce9f3d2993dac)
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L514) `DWORD NumParticles ()` → [`NumParticles`](../../../../symbols/62.md#sym-62156c2c4bb966822bfb84f677b2f83dffb10fa5)

### GetTypeID — [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L60)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L60) **return_statement** `return TYPEID;`

### GetName — [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L61)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L61) **return_statement** `return NAME;`

### PROPERTY — [L143–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L143-L148)

`PROPERTY()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L145) **binary_expression** `sizeof(char)*STRING_NUM_256`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L145) **call_expression** `memset( m_szTexture, 0, sizeof(char)*STRING_NUM_256 )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L145) **sizeof_expression** `sizeof(char)`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L146) **binary_expression** `sizeof(char)*STRING_NUM_256`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L146) **call_expression** `memset( m_szMeshFile, 0, sizeof(char)*STRING_NUM_256 )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L146) **sizeof_expression** `sizeof(char)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L147) **binary_expression** `sizeof(char)*STRING_NUM_256`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L147) **call_expression** `memset( m_szEffFile, 0, sizeof(char)*STRING_NUM_256 )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L147) **sizeof_expression** `sizeof(char)`

### PARTICLESYS_PROPERTY — [L261–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L261-L338)

`PARTICLESYS_PROPERTY () : EFF_PROPERTY(), m_vGVelocity(0,0,0), m_vGGravityStart(0.f,0.f,0.f), m_vGGravityEnd(0.f,0.f,0.f), m_vPlayTime(0.5f,5.f), m_vSleepTime(0.5f,5.f), m_vRange(5.f,0.f,5.f), m_fRangeRate(0.0f), m_fRotateAngel(200.f), m_fRotateLAngel(2.f), m_fRotateLRate1(25.f), m_fRotateLRate2(75.f), m_fLengthStart(0.f), m_fLengthMid1(2.f), m_fLengthMid2(1.f), m_fLengthEnd(0.f), m_uParticlesPerSec(10), m_vWindDir(0.f,0.f,0.f), m_fTexRotateAngel(10.f), m_vTexScale(1.f,1.f,1.f,30.f), // m_fGravityStart(0.0f), m_fGravityVar(0.0f), m_fGravityEnd(0.0f), m_fSizeStart(15.0f), m_fSizeVar(0.0f), m_fSizeEnd(15.0f), m_fAlphaRate1(25.0f), m_fAlphaRate2(75.0f), m_fAlphaStart(0.0f), m_fAlphaMid1(1.0f), m_fAlphaMid2(1.0f), m_fAlphaEnd(0.0f), m_cColorStart(1.0f,1.0f,1.0f,1.0f), m_cColorVar(0.0f,0.0f,0.0f,0.0f), m_cColorEnd(1.0f,1.0f,1.0f,1.0f), m_fSpeed(5.0f), m_fSpeedVar(0.0f), m_fLife(2.0f), m_fLifeVar(0.5f), m_fTheta(360.f), m_nCol(4), // 행 m_nRow(4), // 열 m_fAniTime(0.03f), // 설정 시간 m_nPower(1), m_nBlend(0), m_pMesh(NULL), m_pTexture(NULL), m_pPropGroup(NULL), m_dwDummy(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L331) **assignment_expression** `m_dwFlag = 0`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L332) **assignment_expression** `m_dwFlag \|= USETEXTURE`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L333) **assignment_expression** `m_iCenterPoint = 1`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L335) **call_expression** `StringCchCopy( m_szTexture, STRING_NUM_256, "<string>" )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L336) **call_expression** `StringCchCopy( m_szMeshFile, STRING_NUM_256, "<string>" )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L337) **call_expression** `StringCchCopy( m_szEffFile, STRING_NUM_256, "<string>" )`

### GetTypeID — [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L351)

`virtual DWORD GetTypeID ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L351) **return_statement** `return TYPEID;`

### GetFlag — [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L352)

`virtual DWORD GetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L352) **return_statement** `return FLAG;`

### GetName — [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L353)

`virtual const char* GetName ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L353) **return_statement** `return NAME;`

### GetParticlePool — [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L485)

`static PARTICLEPOOL* GetParticlePool ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L485) **return_statement** `return m_pParticlePool;`

### IsAttractive — [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L511)

`BOOL IsAttractive ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L511) **binary_expression** `m_dwFlag & USEATTRACTION`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L511) **return_statement** `return (m_dwFlag & USEATTRACTION);`

### GetLocation — [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L513)

`void GetLocation ( D3DVECTOR& vLocation )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L513) **assignment_expression** `vLocation = m_vGLocation`

### NumParticles — [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L514)

`DWORD NumParticles ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L514) **return_statement** `return m_uParticlesAlive;`

## Call-name cross-reference candidates
- [`StringCchCopy`](../../../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L335), [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L336), [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L337)
- [`memset`](../../../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L145), [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L146), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L147)

## Lexical fallback (review macro or parser coverage)
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L55) `enum { TYPEID = EFFSINGLE_PARTICE, };`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L248) `DxSimMesh* m_pMesh;`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L250) `EFF_PROPGROUP* m_pPropGroup;`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L254) `virtual DxEffSingle* NEWOBJ ();`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L421) `DxEffSingleGroup* m_pSingleGroup;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L428) `BOOL FrameMove( float fTimeDelta, D3DXVECTOR3 *pAttractLoc, D3DXVECTOR3 *pGravity, BOOL bFromTo, DWORD dwFlag );`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L429) `void CreateSingleGroup( LPDIRECT3DDEVICEQ pd3dDevice, EFF_PROPGROUP* pPropGroup );`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L432) `PARTICLE *m_pNext;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L434) `typedef PARTICLE* LPPARTICLE;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L462) `static D3DVERTEX* m_pVertices;`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L468) `static PARTICLEPOOL* m_pParticlePool;`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L482) `static void PutSleepParticle ( PARTICLE* pParticle );`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L483) `static void PutSleepParticles ( PARTICLE* pParticles );`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L586) `DxSimMesh* m_pMesh;`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L587) `EFF_PROPGROUP* m_pPropGroup;`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffectParticleSys.h#L641) `static PARTICLESYSPOOL* m_pPool;`
