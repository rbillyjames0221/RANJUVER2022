# RanSource/Lib_ClientUI/Interface/BasicTreeNode.h

Source: [RanSource/Lib_ClientUI/Interface/BasicTreeNode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h)

- Encoding: `utf-8-sig`; lines: 67
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Lib_ClientUI.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L2) `list` — external/unresolved
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L4) `UIGroup.h` — basename-candidate: [RanSource/Lib_Engine/GUInterface/UIGroup.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/GUInterface/UIGroup.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L5) `BasicTextBox.h` — relative-exact: [RanSource/Lib_ClientUI/Interface/BasicTextBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTextBox.h)

## Types, fields, declarations, enumerators and macros
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L7) **class_specifier** `CBasicButton`
- [L10–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L10-L67) **class_specifier** `CBasicTreeNode`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L13) **type_definition** `typedef std::list<CBasicTreeNode*> TREENODE_LIST;`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L14) **type_definition** `typedef TREENODE_LIST::iterator TREENODE_LIST_ITER;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L15) **type_definition** `typedef TREENODE_LIST::const_iterator TREENODE_LIST_CITER;`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L20) **enumerator** `TREENODE_EXPAND_BUTTON = NO_ID + 1`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L21) **enumerator** `TREENODE_TEXTBOX`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L25) **declaration** `CBasicTreeNode ();`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L26) **declaration** `virtual ~CBasicTreeNode ();`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L30) **field_declaration** `void SetBranchVisible ( BOOL bBranchVisible );`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L32) **field_declaration** `void CreateButton ( char* szKeyword, char* szFlipKeyword );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L33) **field_declaration** `void CreateLabel ( char* szKeyword );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L38) **field_declaration** `void InsertChildNode ( CBasicTreeNode* pChild );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L39) **field_declaration** `CBasicTreeNode* GetChildNode ();`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L42) **field_declaration** `void SetVisibleChild ( const TREENODE_LIST& list, BOOL bVisible );`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L54) **field_declaration** `virtual void Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L55) **field_declaration** `virtual void TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg );`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L61) **field_declaration** `BOOL m_bBranchVisible;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L62) **field_declaration** `CBasicButton* m_pButton;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L63) **field_declaration** `CBasicTextBox* m_pLabel;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L65) **field_declaration** `CBasicTreeNode* m_pParentNode;`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L66) **field_declaration** `TREENODE_LIST m_ChildList;`

## Function list
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L29) `BOOL IsBranchVisible ()` → [`IsBranchVisible`](../../../symbols/a5.md#sym-a5807aba2237aed8076a72ac112848dc806ecdf1)
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L35) `void SetParentNode ( CBasicTreeNode* pParent )` → [`SetParentNode`](../../../symbols/a4.md#sym-a41b6002d6b64283bf33faaed9996c4ebb20e537)
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L36) `CBasicTreeNode* GetParentNode ()` → [`GetParentNode`](../../../symbols/60.md#sym-6075e6390ebf115d518305876a1c56e2dc565f8f)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L45) `void SetNodeData( DWORD_PTR dwData )` → [`SetNodeData`](../../../symbols/42.md#sym-42bdcab50ed392203b5ec5b9db4cf303810acb02)
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L46) `DWORD_PTR GetNodeData()` → [`GetNodeData`](../../../symbols/3f.md#sym-3f6277c34dbfb91acd27f7eed2bdf913497881fe)
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L49) `void SetLabel ( CString strLabelName )` → [`SetLabel`](../../../symbols/8b.md#sym-8bebbf610ad3a3f23b82ee4f033cb814733f6f8f)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L50) `void SetLabelOverColor ( D3DCOLOR dwColor )` → [`SetLabelOverColor`](../../../symbols/8b.md#sym-8b8bffa41fa6803bc71ed8339e23610d67b2c199)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L51) `void SetLabelUseOverColor( BOOL bUseOverColor )` → [`SetLabelUseOverColor`](../../../symbols/1f.md#sym-1f09295615b6fd5a99430207710f722474989b29)
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L58) `TREENODE_LIST& GetChildList()` → [`GetChildList`](../../../symbols/e0.md#sym-e07ae385b19d0f49bdc92a016c96f40ebbaa6a42)

### IsBranchVisible — [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L29)

`BOOL IsBranchVisible ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L29) **return_statement** `return m_bBranchVisible;`

### SetParentNode — [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L35)

`void SetParentNode ( CBasicTreeNode* pParent )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L35) **assignment_expression** `m_pParentNode = pParent`

### GetParentNode — [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L36)

`CBasicTreeNode* GetParentNode ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L36) **return_statement** `return m_pParentNode;`

### SetNodeData — [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L45)

`void SetNodeData( DWORD_PTR dwData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L45) **call_expression** `m_pLabel->SetTextData( 0, (DWORD)dwData )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L45) **cast_expression** `(DWORD)dwData`

### GetNodeData — [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L46)

`DWORD_PTR GetNodeData()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L46) **call_expression** `m_pLabel->GetTextData( 0 )`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L46) **return_statement** `return m_pLabel->GetTextData( 0 );`

### SetLabel — [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L49)

`void SetLabel ( CString strLabelName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L49) **call_expression** `m_pLabel->SetText ( strLabelName )`

### SetLabelOverColor — [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L50)

`void SetLabelOverColor ( D3DCOLOR dwColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L50) **call_expression** `m_pLabel->SetOverColor ( 0, dwColor )`

### SetLabelUseOverColor — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L51)

`void SetLabelUseOverColor( BOOL bUseOverColor )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L51) **call_expression** `m_pLabel->SetUseOverColor( bUseOverColor )`

### GetChildList — [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L58)

`TREENODE_LIST& GetChildList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L58) **return_statement** `return m_ChildList;`

## Global, member initializer and inline expression evidence
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L20) **binary_expression** `NO_ID + 1`

## Call-name cross-reference candidates
- [`GetTextData`](../../../symbols/76.md#sym-767c553d21584a74ce2d78a4b43b5ff2665f08cf): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L46)
- [`SetOverColor`](../../../symbols/42.md#sym-42ff476de1a73019a549d24453d35c2c78caee50): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L50)
- [`SetText`](../../../symbols/99.md#sym-99d8ecfa8624c7ffb2af1de18c61f71cfdf4423a): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L49)
- [`SetTextData`](../../../symbols/7b.md#sym-7bd2ee54e6c50f1418ade2ae25f1d3f329368ea8): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L45)
- [`SetUseOverColor`](../../../symbols/3b.md#sym-3bbc1c067e80e1c12a46bc3c59e78b82fde4c2a8): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L51)

## Lexical fallback (review macro or parser coverage)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L13) `typedef std::list<CBasicTreeNode*> TREENODE_LIST;`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L32) `void CreateButton ( char* szKeyword, char* szFlipKeyword );`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L33) `void CreateLabel ( char* szKeyword );`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L38) `void InsertChildNode ( CBasicTreeNode* pChild );`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L39) `CBasicTreeNode* GetChildNode ();`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L62) `CBasicButton* m_pButton;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L63) `CBasicTextBox* m_pLabel;`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_ClientUI/Interface/BasicTreeNode.h#L65) `CBasicTreeNode* m_pParentNode;`
