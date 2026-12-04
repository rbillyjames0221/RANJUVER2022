# RanSource/Lib_Engine/DxCommon/DxObjectMRS.h

Source: [RanSource/Lib_Engine/DxCommon/DxObjectMRS.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h)

- Encoding: `cp949`; lines: 195
- Parsed function definitions: 8; syntax errors: 0
- Project membership: [RanSource/Lib_Engine/Lib_Engine.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Lib_Engine.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L3–4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L3-L4) **preproc_def** `#define OBECTMRS_I 0 // 이때만 픽킹 가능`
- [L4–5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L4-L5) **preproc_def** `#define OBECTMRS_M 1`
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L5-L6) **preproc_def** `#define OBECTMRS_R 2`
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L6-L7) **preproc_def** `#define OBECTMRS_S 3`
- [L8–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L8-L9) **preproc_def** `#define OBECTMRS_WORLD 0`
- [L9–10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L9-L10) **preproc_def** `#define OBECTMRS_VIEW 1`
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L10-L11) **preproc_def** `#define OBECTMRS_LOCAL 2`
- [L12–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L12-L13) **preproc_def** `#define OBECTMRS_YELLOW 0`
- [L13–14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L13-L14) **preproc_def** `#define OBECTMRS_RED 1`
- [L14–15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L14-L15) **preproc_def** `#define OBECTMRS_GREEN 2`
- [L15–16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L15-L16) **preproc_def** `#define OBECTMRS_BLUE 3`
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L16-L17) **preproc_def** `#define OBECTMRS_GREY1 4`
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L17-L18) **preproc_def** `#define OBECTMRS_GREY2 5`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L19-L20) **preproc_def** `#define CIRCLE_FACE_NUM 64`
- [L22–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L22-L194) **class_specifier** `DxObjectMRS`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L25) **field_declaration** `int m_nMode;`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L26) **field_declaration** `int m_nWVL;`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L27) **field_declaration** `BOOL m_bClone;`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L28) **field_declaration** `BOOL m_bClick;`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L29) **field_declaration** `D3DXMATRIX* m_pmatWorld;`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L30) **field_declaration** `D3DXMATRIX m_matBackUp;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L35) **enumerator** `EM_MOVE_0 = 0`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L36) **enumerator** `EM_MOVE_X = 1`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L37) **enumerator** `EM_MOVE_Y = 2`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L38) **enumerator** `EM_MOVE_Z = 3`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L39) **enumerator** `EM_MOVE_XY = 4`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L40) **enumerator** `EM_MOVE_XZ = 5`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L41) **enumerator** `EM_MOVE_YZ = 6`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L46) **enumerator** `EM_ROTATE_0 = 0`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L47) **enumerator** `EM_ROTATE_X = 1`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L48) **enumerator** `EM_ROTATE_Y = 2`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L49) **enumerator** `EM_ROTATE_Z = 3`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L54) **enumerator** `EM_SCALE_0 = 0`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L55) **enumerator** `EM_SCALE_X = 1`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L56) **enumerator** `EM_SCALE_Y = 2`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L57) **enumerator** `EM_SCALE_Z = 3`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L58) **enumerator** `EM_SCALE_XY = 4`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L59) **enumerator** `EM_SCALE_XZ = 5`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L60) **enumerator** `EM_SCALE_YZ = 6`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L61) **enumerator** `EM_SCALE_XYZ = 7`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L65) **field_declaration** `int m_nMoveMode_Check;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L66) **field_declaration** `int m_nMoveMode_Click;`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L67) **field_declaration** `D3DXVECTOR3 m_vLineX[2];`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L68) **field_declaration** `D3DXVECTOR3 m_vLineY[2];`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L69) **field_declaration** `D3DXVECTOR3 m_vLineZ[2];`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L70) **field_declaration** `D3DXVECTOR3 m_vSqrtXY[4];`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L71) **field_declaration** `D3DXVECTOR3 m_vSqrtXZ[4];`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L72) **field_declaration** `D3DXVECTOR3 m_vSqrtYZ[4];`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L75) **field_declaration** `int m_nRotateMode_Check;`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L76) **field_declaration** `int m_nRotateMode_Click;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L77) **field_declaration** `D3DXVECTOR3 m_vCircleCenter;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L78) **field_declaration** `D3DXVECTOR3 m_vCircleX[CIRCLE_FACE_NUM + 1];`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L79) **field_declaration** `D3DXVECTOR3 m_vCircleY[CIRCLE_FACE_NUM + 1];`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L80) **field_declaration** `D3DXVECTOR3 m_vCircleZ[CIRCLE_FACE_NUM + 1];`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L81) **field_declaration** `int m_nCheckFace_R;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L82) **field_declaration** `int m_nClickFace_R;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L83) **field_declaration** `D3DXVECTOR3 m_vCircleAngle;`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L86) **field_declaration** `int m_nScaleMode_Check;`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L87) **field_declaration** `int m_nScaleMode_Click;`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L88) **field_declaration** `D3DXVECTOR3 m_vScaleXY[3];`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L89) **field_declaration** `D3DXVECTOR3 m_vScaleXZ[3];`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L90) **field_declaration** `D3DXVECTOR3 m_vScaleYZ[3];`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L91) **field_declaration** `D3DXVECTOR3 m_vScaleXYZ[3];`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L92) **field_declaration** `D3DXVECTOR3 m_vScaleValue;`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L93) **field_declaration** `D3DXVECTOR3 m_vScaleBOX[8];`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L96) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pSavedSB;`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L97) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pDrawSB;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L98) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pADDSavedSB;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L99) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pADDDrawSB;`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L100) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pAlphaSavedSB;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L101) **field_declaration** `static LPDIRECT3DSTATEBLOCK9 m_pAlphaDrawSB;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L107) **field_declaration** `void SetMatrix( LPD3DXMATRIX pMatrix );`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L110) **field_declaration** `D3DXVECTOR3 GetPosition();`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L122) **field_declaration** `void OnResetDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L123) **field_declaration** `void OnLostDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L126) **field_declaration** `void Render( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L127) **field_declaration** `void Render_Temp( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matWorld );`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L130) **field_declaration** `void CreateSqrt( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matWorld );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L131) **field_declaration** `void CreateArrow( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matWorld );`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L132) **field_declaration** `void CreateCircle( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matWorld );`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L133) **field_declaration** `void CreateTriangle( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matWorld );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L134) **field_declaration** `void CreateBox( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX& matWorld );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L137) **field_declaration** `void CheckMoveMode( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L138) **field_declaration** `void CheckMoveMode_Arrow( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L139) **field_declaration** `void CheckMoveMode_Sqrt( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L140) **field_declaration** `void CheckRotateMode( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L141) **field_declaration** `void CheckScaleMode( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L144) **field_declaration** `void Move_Object();`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L145) **field_declaration** `void MoveObject( const D3DXVECTOR3& vCenter, const D3DXVECTOR3& vTarget, const D3DXVECTOR2& vCenterPt, const D3DXVECTOR2& vTargetPt, BOOL b2Direct );`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L146) **field_declaration** `void Rotate_Object();`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L147) **field_declaration** `float RotateObject( const D3DXVECTOR3& vCenter, const D3DXVECTOR3& vTarget );`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L148) **field_declaration** `void Scale_Object();`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L149) **field_declaration** `float ScaleObject( const D3DXVECTOR3& vCenter, const D3DXVECTOR3& vTarget );`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L152) **field_declaration** `void Render_Move( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L153) **field_declaration** `void Render_Move_World( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L154) **field_declaration** `void Render_Move_Local( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L157) **field_declaration** `void Render_Rotate( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L158) **field_declaration** `void Render_Rotate_World( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L159) **field_declaration** `void Render_Rotate_Local( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L162) **field_declaration** `void Render_Scale( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L163) **field_declaration** `void Render_Scale_World( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L164) **field_declaration** `void Render_Scale_Local( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L167) **field_declaration** `void Render_Move_Object( LPDIRECT3DDEVICEQ pd3dDevice, const int& nMode );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L168) **field_declaration** `void Render_Move_Object_Temp( LPDIRECT3DDEVICEQ pd3dDevice, DWORD dwColor );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L169) **field_declaration** `void Render_Rotate_Object( LPDIRECT3DDEVICEQ pd3dDevice, const int& nMode );`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L170) **field_declaration** `void Render_Scale_Object( LPDIRECT3DDEVICEQ pd3dDevice, const int& nMode );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L173) **field_declaration** `void Render_Arrow( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXVECTOR3& vCenter, const D3DXVECTOR3& vTarget, int nType );`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L174) **field_declaration** `void Render_Sqrt( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 Sqrt[] );`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L175) **field_declaration** `void Render_Circle( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 sCircle[] );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L176) **field_declaration** `void Render_Angle( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 sCircle[], float fAngle );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L177) **field_declaration** `void Render_Triangle( LPDIRECT3DDEVICEQ pd3dDevice, D3DXVECTOR3 sTriangle[] );`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L178) **field_declaration** `void Render_Box( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L179) **field_declaration** `void Render_STR_X( LPDIRECT3DDEVICEQ pd3dDevice, float X, float Y );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L180) **field_declaration** `void Render_STR_Y( LPDIRECT3DDEVICEQ pd3dDevice, float X, float Y );`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L181) **field_declaration** `void Render_STR_Z( LPDIRECT3DDEVICEQ pd3dDevice, float X, float Y );`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L184) **field_declaration** `BOOL IsCollisionCircle( D3DXVECTOR3 sCircle[], int &nCheckFace );`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L185) **field_declaration** `BOOL IsCollisionLine( D3DXVECTOR2 vPoint, D3DXVECTOR3 vP1, D3DXVECTOR3 vP2, float fLength );`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L186) **field_declaration** `BOOL IsCollisionTriangle( const D3DXVECTOR2& vPoint, const D3DXVECTOR3& vP1, const D3DXVECTOR3& vP2, const D3DXVECTOR3& vP3 );`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L187) **field_declaration** `BOOL IsEqualNormal( const D3DXVECTOR2& vP1, const D3DXVECTOR2& vP2, const D3DXVECTOR2& vN1, const D3DXVECTOR2& vN2 );`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L192) **declaration** `DxObjectMRS();`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L193) **declaration** `~DxObjectMRS();`

## Conditional compilation and directives
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L3) `#define OBECTMRS_I 0`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L4) `#define OBECTMRS_M 1`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L5) `#define OBECTMRS_R 2`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L6) `#define OBECTMRS_S 3`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L8) `#define OBECTMRS_WORLD 0`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L9) `#define OBECTMRS_VIEW 1`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L10) `#define OBECTMRS_LOCAL 2`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L12) `#define OBECTMRS_YELLOW 0`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L13) `#define OBECTMRS_RED 1`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L14) `#define OBECTMRS_GREEN 2`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L15) `#define OBECTMRS_BLUE 3`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L16) `#define OBECTMRS_GREY1 4`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L17) `#define OBECTMRS_GREY2 5`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L19) `#define CIRCLE_FACE_NUM 64`

## Function list
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L104) `void SetMode( int nMode )` → [`SetMode`](../../../symbols/3f.md#sym-3f5b76d3b5ca2c8ad5e10d822e27d3ecbc4b6a83)
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L105) `int GetMode()` → [`GetMode`](../../../symbols/36.md#sym-3697a4737c8fbaa2cce626ba55878d95d2108c70)
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L106) `void SetWVL( int nWVL )` → [`SetWVL`](../../../symbols/ad.md#sym-ad0b60cb82287801f06f2f854f5cf59f292364ee)
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L108) `void SetClick( BOOL bUse )` → [`SetClick`](../../../symbols/ea.md#sym-ea36567e1f928d75f3fe67c2c45618d8c3a9bb3e)
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L109) `BOOL IsCollMode()` → [`IsCollMode`](../../../symbols/f0.md#sym-f0fe8e3465df89233417e6f99f799a87eb56e37d)
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L111) `BOOL IsClone()` → [`IsClone`](../../../symbols/57.md#sym-572f18e25f4972976a7e4ccd5cbdf23fd8b18cdf)
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L112) `LPD3DXMATRIX& GetMatrix()` → [`GetMatrix`](../../../symbols/80.md#sym-807a706d8eba277a66f21a8cf7ea2ffaa45786a1)
- [L113–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L113-L119) `void NotClick_SetOBECTMRS_I()` → [`NotClick_SetOBECTMRS_I`](../../../symbols/fc.md#sym-fccfb8e20f939b922ad451cbf3aea44626c8a5e0)

### SetMode — [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L104)

`void SetMode( int nMode )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L104) **assignment_expression** `m_nMode = nMode`

### GetMode — [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L105)

`int GetMode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L105) **return_statement** `return m_nMode;`

### SetWVL — [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L106)

`void SetWVL( int nWVL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L106) **assignment_expression** `m_nWVL = nWVL`

### SetClick — [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L108)

`void SetClick( BOOL bUse )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L108) **assignment_expression** `m_bClick = bUse`

### IsCollMode — [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L109)

`BOOL IsCollMode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L109) **binary_expression** `m_nMode==OBECTMRS_I`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L109) **conditional_expression** `(m_nMode==OBECTMRS_I) ? TRUE : FALSE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L109) **return_statement** `return (m_nMode==OBECTMRS_I) ? TRUE : FALSE;`

### IsClone — [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L111)

`BOOL IsClone()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L111) **return_statement** `return m_bClone;`

### GetMatrix — [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L112)

`LPD3DXMATRIX& GetMatrix()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L112) **return_statement** `return m_pmatWorld;`

### NotClick_SetOBECTMRS_I — [L113–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L113-L119)

`void NotClick_SetOBECTMRS_I()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L115) **binary_expression** `!m_nMoveMode_Click && !m_nRotateMode_Click`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L115) **binary_expression** `!m_nMoveMode_Click && !m_nRotateMode_Click && !m_nScaleMode_Click`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L115) **if_statement** `if( !m_nMoveMode_Click && !m_nRotateMode_Click && !m_nScaleMode_Click )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L115) **unary_expression** `!m_nMoveMode_Click`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L115) **unary_expression** `!m_nRotateMode_Click`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L115) **unary_expression** `!m_nScaleMode_Click`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L117) **assignment_expression** `m_nMode = OBECTMRS_I`

## Global, member initializer and inline expression evidence
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L78) **binary_expression** `CIRCLE_FACE_NUM + 1`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L79) **binary_expression** `CIRCLE_FACE_NUM + 1`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L80) **binary_expression** `CIRCLE_FACE_NUM + 1`

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L29) `D3DXMATRIX* m_pmatWorld;`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L35) `EM_MOVE_0 = 0,`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L36) `EM_MOVE_X = 1,`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L37) `EM_MOVE_Y = 2,`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L38) `EM_MOVE_Z = 3,`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L39) `EM_MOVE_XY = 4,`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L40) `EM_MOVE_XZ = 5,`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L41) `EM_MOVE_YZ = 6`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L46) `EM_ROTATE_0 = 0,`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L47) `EM_ROTATE_X = 1,`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L48) `EM_ROTATE_Y = 2,`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L49) `EM_ROTATE_Z = 3,`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L54) `EM_SCALE_0 = 0,`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L55) `EM_SCALE_X = 1,`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L56) `EM_SCALE_Y = 2,`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L57) `EM_SCALE_Z = 3,`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L58) `EM_SCALE_XY = 4,`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L59) `EM_SCALE_XZ = 5,`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L60) `EM_SCALE_YZ = 6,`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon/DxObjectMRS.h#L61) `EM_SCALE_XYZ = 7`
