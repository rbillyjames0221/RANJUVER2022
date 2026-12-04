# RanSource/Lib_Engine/DxCommon9/DXUTgui.h — part 1

[Back to file index](DXUTgui.h.md)

## Includes
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L11) `usp10.h` — external/unresolved
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L13) `dimm.h` — external/unresolved


## Types, fields, declarations, enumerators and macros
- [L10–11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L10-L11) **preproc_def** `#define DXUT_GUI_H`
- [L19–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L19-L20) **preproc_def** `#define EVENT_BUTTON_CLICKED 0x0101`
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L20-L21) **preproc_def** `#define EVENT_COMBOBOX_SELECTION_CHANGED 0x0201`
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L21-L22) **preproc_def** `#define EVENT_RADIOBUTTON_CHANGED 0x0301`
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L22-L23) **preproc_def** `#define EVENT_CHECKBOX_CHANGED 0x0401`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L23-L24) **preproc_def** `#define EVENT_SLIDER_VALUE_CHANGED 0x0501`
- [L24–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L24-L25) **preproc_def** `#define EVENT_EDITBOX_STRING 0x0601`
- [L27–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L27-L28) **preproc_def** `#define EVENT_EDITBOX_CHANGE 0x0602`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L28-L29) **preproc_def** `#define EVENT_LISTBOX_ITEM_DBLCLK 0x0701`
- [L31–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L31-L32) **preproc_def** `#define EVENT_LISTBOX_SELECTION 0x0702`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L37) **class_specifier** `CDXUTDialogResourceManager`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L38) **class_specifier** `CDXUTControl`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L39) **class_specifier** `CDXUTButton`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L40) **class_specifier** `CDXUTStatic`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L41) **class_specifier** `CDXUTCheckBox`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L42) **class_specifier** `CDXUTRadioButton`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L43) **class_specifier** `CDXUTComboBox`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L44) **class_specifier** `CDXUTSlider`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L45) **class_specifier** `CDXUTEditBox`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L46) **class_specifier** `CDXUTIMEEditBox`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L47) **class_specifier** `CDXUTListBox`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L48) **class_specifier** `CDXUTScrollBar`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L49) **class_specifier** `CDXUTElement`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L50) **struct_specifier** `DXUTElementHolder`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L51) **struct_specifier** `DXUTTextureNode`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L52) **struct_specifier** `DXUTFontNode`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L53) **type_definition** `typedef VOID (CALLBACK *PCALLBACKDXUTGUIEVENT) ( UINT nEvent, int nControlID, CDXUTControl* pControl, void* pUserContext );`
- [L59–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L59-L71) **enum_specifier** `DXUT_CONTROL_TYPE`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L61) **enumerator** `DXUT_CONTROL_BUTTON`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L62) **enumerator** `DXUT_CONTROL_STATIC`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L63) **enumerator** `DXUT_CONTROL_CHECKBOX`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L64) **enumerator** `DXUT_CONTROL_RADIOBUTTON`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L65) **enumerator** `DXUT_CONTROL_COMBOBOX`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L66) **enumerator** `DXUT_CONTROL_SLIDER`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L67) **enumerator** `DXUT_CONTROL_EDITBOX`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L68) **enumerator** `DXUT_CONTROL_IMEEDITBOX`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L69) **enumerator** `DXUT_CONTROL_LISTBOX`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L70) **enumerator** `DXUT_CONTROL_SCROLLBAR`
- [L73–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L73-L81) **enum_specifier** `DXUT_CONTROL_STATE`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L75) **enumerator** `DXUT_STATE_NORMAL = 0`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L76) **enumerator** `DXUT_STATE_DISABLED`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L77) **enumerator** `DXUT_STATE_HIDDEN`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L78) **enumerator** `DXUT_STATE_FOCUS`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L79) **enumerator** `DXUT_STATE_MOUSEOVER`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L80) **enumerator** `DXUT_STATE_PRESSED`
- [L83–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L83-L84) **preproc_def** `#define MAX_CONTROL_STATES 6`
- [L85–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L85-L92) **struct_specifier** `DXUTBlendColor`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L87) **field_declaration** `void Init( D3DCOLOR defaultColor, D3DCOLOR disabledColor = D3DCOLOR_ARGB(200, 128, 128, 128), D3DCOLOR hiddenColor = 0 );`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L88) **field_declaration** `void Blend( UINT iState, float fElapsedTime, float fRate = 0.7f );`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L90) **field_declaration** `D3DCOLOR States[ MAX_CONTROL_STATES ];`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L91) **field_declaration** `D3DXCOLOR Current;`
- [L98–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L98-L114) **class_specifier** `CDXUTElement`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L101) **field_declaration** `void SetTexture( UINT iTexture, RECT* prcTexture, D3DCOLOR defaultTextureColor = D3DCOLOR_ARGB(255, 255, 255, 255) );`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L102) **field_declaration** `void SetFont( UINT iFont, D3DCOLOR defaultFontColor = D3DCOLOR_ARGB(255, 255, 255, 255), DWORD dwTextFormat = DT_CENTER \| DT_VCENTER );`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L104) **field_declaration** `void Refresh();`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L106) **field_declaration** `UINT iTexture;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L107) **field_declaration** `UINT iFont;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L108) **field_declaration** `DWORD dwTextFormat;`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L110) **field_declaration** `RECT rcTexture;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L112) **field_declaration** `DXUTBlendColor TextureColor;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L113) **field_declaration** `DXUTBlendColor FontColor;`
- [L121–287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L121-L287) **class_specifier** `CDXUTDialog`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L124) **declaration** `CDXUTDialog();`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L125) **declaration** `~CDXUTDialog();`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L128) **field_declaration** `void Init( CDXUTDialogResourceManager* pManager );`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L131) **field_declaration** `bool MsgProc( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L134) **field_declaration** `HRESULT AddStatic( int ID, LPCWSTR strText, int x, int y, int width, int height, bool bIsDefault=false, CDXUTStatic** ppCreated=NULL );`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L135) **field_declaration** `HRESULT AddButton( int ID, LPCWSTR strText, int x, int y, int width, int height, UINT nHotkey=0, bool bIsDefault=false, CDXUTButton** ppCreated=NULL );`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L136) **field_declaration** `HRESULT AddCheckBox( int ID, LPCWSTR strText, int x, int y, int width, int height, bool bChecked=false, UINT nHotkey=0, bool bIsDefault=false, CDXUTCheckBox** ppCreated=NULL );`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L137) **field_declaration** `HRESULT AddRadioButton( int ID, UINT nButtonGroup, LPCWSTR strText, int x, int y, int width, int height, bool bChecked=false, UINT nHotkey=0, bool bIsDefault=false, CDXUTRadioButton** ppCreated=NULL );`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L138) **field_declaration** `HRESULT AddComboBox( int ID, int x, int y, int width, int height, UINT nHotKey=0, bool bIsDefault=false, CDXUTComboBox** ppCreated=NULL );`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L139) **field_declaration** `HRESULT AddSlider( int ID, int x, int y, int width, int height, int min=0, int max=100, int value=50, bool bIsDefault=false, CDXUTSlider** ppCreated=NULL );`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L140) **field_declaration** `HRESULT AddEditBox( int ID, LPCWSTR strText, int x, int y, int width, int height, bool bIsDefault=false, CDXUTEditBox** ppCreated=NULL );`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L141) **field_declaration** `HRESULT AddIMEEditBox( int ID, LPCWSTR strText, int x, int y, int width, int height, bool bIsDefault=false, CDXUTIMEEditBox** ppCreated=NULL );`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L142) **field_declaration** `HRESULT AddListBox( int ID, int x, int y, int width, int height, DWORD dwStyle=0, CDXUTListBox** ppCreated=NULL );`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L143) **field_declaration** `HRESULT AddControl( CDXUTControl* pControl );`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L144) **field_declaration** `HRESULT InitControl( CDXUTControl* pControl );`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L157) **field_declaration** `CDXUTControl* GetControl( int ID );`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L158) **field_declaration** `CDXUTControl* GetControl( int ID, UINT nControlType );`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L159) **field_declaration** `CDXUTControl* GetControlAtPoint( POINT pt );`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L161) **field_declaration** `bool GetControlEnabled( int ID );`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L162) **field_declaration** `void SetControlEnabled( int ID, bool bEnabled );`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L164) **field_declaration** `void ClearRadioButtonGroup( UINT nGroup );`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L165) **field_declaration** `void ClearComboBox( int ID );`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L168) **field_declaration** `HRESULT SetDefaultElement( UINT nControlType, UINT iElement, CDXUTElement* pElement );`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L169) **field_declaration** `CDXUTElement* GetDefaultElement( UINT nControlType, UINT iElement );`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L172) **field_declaration** `void SendEvent( UINT nEvent, bool bTriggeredByUser, CDXUTControl* pControl );`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L173) **field_declaration** `void RequestFocus( CDXUTControl* pControl );`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L176) **field_declaration** `HRESULT DrawRect( RECT* pRect, D3DCOLOR color );`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L177) **field_declaration** `HRESULT DrawPolyLine( POINT* apPoints, UINT nNumPoints, D3DCOLOR color );`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L178) **field_declaration** `HRESULT DrawSprite( CDXUTElement* pElement, RECT* prcDest );`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L179) **field_declaration** `HRESULT CalcTextRect( LPCWSTR strText, CDXUTElement* pElement, RECT* prcDest, int nCount = -1 );`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L180) **field_declaration** `HRESULT DrawText( LPCWSTR strText, CDXUTElement* pElement, RECT* prcDest, bool bShadow = false, int nCount = -1 );`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L188) **field_declaration** `void SetBackgroundColors( D3DCOLOR colorTopLeft, D3DCOLOR colorTopRight, D3DCOLOR colorBottomLeft, D3DCOLOR colorBottomRight );`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L199) **field_declaration** `void SetNextDialog( CDXUTDialog* pNextDialog );`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L203) **field_declaration** `static CDXUTControl* GetNextControl( CDXUTControl* pControl );`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L204) **field_declaration** `static CDXUTControl* GetPrevControl( CDXUTControl* pControl );`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L206) **field_declaration** `void RemoveControl( int ID );`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L207) **field_declaration** `void RemoveAllControls();`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L210) **field_declaration** `void SetCallback( PCALLBACKDXUTGUIEVENT pCallback, void* pUserContext = NULL );`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L216) **field_declaration** `void Refresh();`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L217) **field_declaration** `HRESULT OnRender( float fElapsedTime );`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L221) **field_declaration** `HRESULT SetFont( UINT index, LPCWSTR strFaceName, LONG height, LONG weight );`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L222) **field_declaration** `DXUTFontNode* GetFont( UINT index );`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L224) **field_declaration** `HRESULT SetTexture( UINT index, LPCWSTR strFilename );`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L225) **field_declaration** `DXUTTextureNode* GetTexture( UINT index );`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L229) **field_declaration** `static void ClearFocus();`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L230) **field_declaration** `void FocusDefaultControl();`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L232) **field_declaration** `bool m_bNonUserEvents;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L233) **field_declaration** `bool m_bKeyboardInput;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L234) **field_declaration** `bool m_bMouseInput;`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L237) **field_declaration** `int m_nDefaultControlID;`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L239) **field_declaration** `static double s_fTimeRefresh;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L240) **field_declaration** `double m_fTimeLastRefresh;`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L243) **field_declaration** `void InitDefaultElements();`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L246) **field_declaration** `void OnMouseMove( POINT pt );`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L247) **field_declaration** `void OnMouseUp( POINT pt );`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L250) **field_declaration** `bool OnCycleFocus( bool bForward );`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L252) **field_declaration** `static CDXUTControl* s_pControlFocus;`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L253) **field_declaration** `static CDXUTControl* s_pControlPressed;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L255) **field_declaration** `CDXUTControl* m_pControlMouseOver;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L257) **field_declaration** `bool m_bVisible;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L258) **field_declaration** `bool m_bCaption;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L259) **field_declaration** `bool m_bMinimized;`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L260) **field_declaration** `WCHAR m_wszCaption[256];`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L262) **field_declaration** `int m_x;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L263) **field_declaration** `int m_y;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L264) **field_declaration** `int m_width;`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L265) **field_declaration** `int m_height;`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L266) **field_declaration** `int m_nCaptionHeight;`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L268) **field_declaration** `D3DCOLOR m_colorTopLeft;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L269) **field_declaration** `D3DCOLOR m_colorTopRight;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L270) **field_declaration** `D3DCOLOR m_colorBottomLeft;`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L271) **field_declaration** `D3DCOLOR m_colorBottomRight;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L273) **field_declaration** `CDXUTDialogResourceManager* m_pManager;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L274) **field_declaration** `PCALLBACKDXUTGUIEVENT m_pCallbackEvent;`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L275) **field_declaration** `void* m_pCallbackEventUserContext;`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L277) **field_declaration** `CGrowableArray< int > m_Textures;`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L278) **field_declaration** `CGrowableArray< int > m_Fonts;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L280) **field_declaration** `CGrowableArray< CDXUTControl* > m_Controls;`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L281) **field_declaration** `CGrowableArray< DXUTElementHolder* > m_DefaultElements;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L283) **field_declaration** `CDXUTElement m_CapElement;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L285) **field_declaration** `CDXUTDialog* m_pNextDialog;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L286) **field_declaration** `CDXUTDialog* m_pPrevDialog;`
- [L293–299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L293-L299) **struct_specifier** `DXUTTextureNode`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L295) **field_declaration** `WCHAR strFilename[MAX_PATH];`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L296) **field_declaration** `IDirect3DTexture9* pTexture;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L297) **field_declaration** `DWORD dwWidth;`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L298) **field_declaration** `DWORD dwHeight;`
- [L301–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L301-L307) **struct_specifier** `DXUTFontNode`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L303) **field_declaration** `WCHAR strFace[MAX_PATH];`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L304) **field_declaration** `ID3DXFont* pFont;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L305) **field_declaration** `LONG nHeight;`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L306) **field_declaration** `LONG nWeight;`
- [L313–345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L313-L345) **class_specifier** `CDXUTDialogResourceManager`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L316) **declaration** `CDXUTDialogResourceManager();`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L317) **declaration** `~CDXUTDialogResourceManager();`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L319) **field_declaration** `HRESULT OnCreateDevice( LPDIRECT3DDEVICEQ pd3dDevice );`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L320) **field_declaration** `HRESULT OnResetDevice();`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L321) **field_declaration** `void OnLostDevice();`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L322) **field_declaration** `void OnDestroyDevice();`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L323) **field_declaration** `bool MsgProc( HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L325) **field_declaration** `int AddFont( LPCWSTR strFaceName, LONG height, LONG weight );`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L326) **field_declaration** `int AddTexture( LPCWSTR strFilename );`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L333) **field_declaration** `IDirect3DStateBlock9* m_pStateBlock;`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L334) **field_declaration** `ID3DXSprite* m_pSprite;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L337) **field_declaration** `CGrowableArray< DXUTTextureNode* > m_TextureCache;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L338) **field_declaration** `CGrowableArray< DXUTFontNode* > m_FontCache;`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L340) **field_declaration** `IDirect3DDevice9* m_pd3dDevice;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L343) **field_declaration** `HRESULT CreateFont( UINT index );`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L344) **field_declaration** `HRESULT CreateTexture( UINT index );`
- [L351–425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L351-L425) **class_specifier** `CDXUTControl`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L354) **declaration** `CDXUTControl( CDXUTDialog *pDialog = NULL );`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L355) **declaration** `virtual ~CDXUTControl();`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L358) **field_declaration** `virtual void Refresh();`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L359) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime ) { };`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L395) **field_declaration** `virtual void SetTextColor( D3DCOLOR Color );`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L397) **field_declaration** `HRESULT SetElement( UINT iElement, CDXUTElement* pElement);`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L399) **field_declaration** `bool m_bVisible;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L400) **field_declaration** `bool m_bMouseOver;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L401) **field_declaration** `bool m_bHasFocus;`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L402) **field_declaration** `bool m_bIsDefault;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L405) **field_declaration** `int m_x, m_y;`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L406) **field_declaration** `int m_width, m_height;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L409) **field_declaration** `CDXUTDialog* m_pDialog;`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L410) **field_declaration** `UINT m_Index;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L412) **field_declaration** `CGrowableArray< CDXUTElement* > m_Elements;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L415) **field_declaration** `virtual void UpdateRects();`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L417) **field_declaration** `int m_ID;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L418) **field_declaration** `DXUT_CONTROL_TYPE m_Type;`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L419) **field_declaration** `UINT m_nHotkey;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L420) **field_declaration** `void *m_pUserData;`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L422) **field_declaration** `bool m_bEnabled;`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L424) **field_declaration** `RECT m_rcBoundingBox;`
- [L431–437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L431-L437) **struct_specifier** `DXUTElementHolder`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L433) **field_declaration** `UINT nControlType;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L434) **field_declaration** `UINT iElement;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L436) **field_declaration** `CDXUTElement Element;`
- [L443–458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L443-L458) **class_specifier** `CDXUTStatic`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L446) **declaration** `CDXUTStatic( CDXUTDialog *pDialog = NULL );`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L448) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L451) **field_declaration** `HRESULT GetTextCopy( LPWSTR strDest, UINT bufferCount );`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L453) **field_declaration** `HRESULT SetText( LPCWSTR strText );`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L457) **field_declaration** `WCHAR m_strText[MAX_PATH];`
- [L464–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L464-L480) **class_specifier** `CDXUTButton`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L467) **declaration** `CDXUTButton( CDXUTDialog *pDialog = NULL );`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L469) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L470) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L476) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L479) **field_declaration** `bool m_bPressed;`
- [L486–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L486-L509) **class_specifier** `CDXUTCheckBox`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L489) **declaration** `CDXUTCheckBox( CDXUTDialog *pDialog = NULL );`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L491) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L492) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L495) **field_declaration** `virtual BOOL ContainsPoint( POINT pt );`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L496) **field_declaration** `virtual void UpdateRects();`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L498) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L504) **field_declaration** `virtual void SetCheckedInternal( bool bChecked, bool bFromInput );`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L506) **field_declaration** `bool m_bChecked;`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L507) **field_declaration** `RECT m_rcButton;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L508) **field_declaration** `RECT m_rcText;`
- [L515–531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L515-L531) **class_specifier** `CDXUTRadioButton`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L518) **declaration** `CDXUTRadioButton( CDXUTDialog *pDialog = NULL );`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L520) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L521) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L529) **field_declaration** `virtual void SetCheckedInternal( bool bChecked, bool bClearGroup, bool bFromInput );`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L530) **field_declaration** `UINT m_nButtonGroup;`
- [L537–582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L537-L582) **class_specifier** `CDXUTScrollBar`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L540) **declaration** `CDXUTScrollBar( CDXUTDialog *pDialog = NULL );`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L541) **declaration** `virtual ~CDXUTScrollBar();`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L543) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L544) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L546) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L547) **field_declaration** `virtual void UpdateRects();`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L549) **field_declaration** `void SetTrackRange( int nStart, int nEnd );`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L555) **field_declaration** `void Scroll( int nDelta );`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L556) **field_declaration** `void ShowItem( int nIndex );`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L565) **enum_specifier** `ARROWSTATE`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L565) **enumerator** `CLEAR`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L565) **enumerator** `CLICKED_DOWN`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L565) **enumerator** `CLICKED_UP`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L565) **enumerator** `HELD_DOWN`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L565) **enumerator** `HELD_UP`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L567) **field_declaration** `void UpdateThumbRect();`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L568) **field_declaration** `void Cap();`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L570) **field_declaration** `bool m_bShowThumb;`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L571) **field_declaration** `RECT m_rcUpButton;`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L572) **field_declaration** `RECT m_rcDownButton;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L573) **field_declaration** `RECT m_rcTrack;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L574) **field_declaration** `RECT m_rcThumb;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L575) **field_declaration** `int m_nPosition;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L576) **field_declaration** `int m_nPageSize;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L577) **field_declaration** `int m_nStart;`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L578) **field_declaration** `int m_nEnd;`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L579) **field_declaration** `POINT m_LastMouse;`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L580) **field_declaration** `ARROWSTATE m_Arrow;`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L581) **field_declaration** `double m_dArrowTS;`
- [L588–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L588-L595) **struct_specifier** `DXUTListBoxItem`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L590) **field_declaration** `WCHAR strText[256];`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L591) **field_declaration** `void* pData;`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L593) **field_declaration** `RECT rcActive;`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L594) **field_declaration** `bool bSelected;`
- [L597–644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L597-L644) **class_specifier** `CDXUTListBox`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L600) **declaration** `CDXUTListBox( CDXUTDialog *pDialog = NULL );`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L601) **declaration** `virtual ~CDXUTListBox();`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L605) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L606) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L608) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L609) **field_declaration** `virtual void UpdateRects();`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L616) **field_declaration** `HRESULT AddItem( const WCHAR *wszText, void *pData );`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L617) **field_declaration** `HRESULT InsertItem( int nIndex, const WCHAR *wszText, void *pData );`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L618) **field_declaration** `void RemoveItem( int nIndex );`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L619) **field_declaration** `void RemoveItemByText( WCHAR *wszText );`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L620) **field_declaration** `void RemoveItemByData( void *pData );`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L621) **field_declaration** `void RemoveAllItems();`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L623) **field_declaration** `DXUTListBoxItem *GetItem( int nIndex );`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L624) **field_declaration** `int GetSelectedIndex( int nPreviousSelected = -1 );`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L626) **field_declaration** `void SelectItem( int nNewIndex );`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L628) **enum_specifier** `STYLE`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L628) **enumerator** `MULTISELECTION = 1`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L631) **field_declaration** `RECT m_rcText;`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L632) **field_declaration** `RECT m_rcSelection;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L633) **field_declaration** `CDXUTScrollBar m_ScrollBar;`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L634) **field_declaration** `int m_nSBWidth;`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L635) **field_declaration** `int m_nBorder;`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L636) **field_declaration** `int m_nMargin;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L637) **field_declaration** `int m_nTextHeight;`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L638) **field_declaration** `DWORD m_dwStyle;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L639) **field_declaration** `int m_nSelected;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L640) **field_declaration** `int m_nSelStart;`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L641) **field_declaration** `bool m_bDrag;`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L643) **field_declaration** `CGrowableArray< DXUTListBoxItem* > m_Items;`
- [L650–657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L650-L657) **struct_specifier** `DXUTComboBoxItem`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L652) **field_declaration** `WCHAR strText[256];`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L653) **field_declaration** `void* pData;`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L655) **field_declaration** `RECT rcActive;`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L656) **field_declaration** `bool bVisible;`
- [L660–715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L660-L715) **class_specifier** `CDXUTComboBox`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L663) **declaration** `CDXUTComboBox( CDXUTDialog *pDialog = NULL );`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L664) **declaration** `virtual ~CDXUTComboBox();`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L666) **field_declaration** `virtual void SetTextColor( D3DCOLOR Color );`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L669) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L670) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L671) **field_declaration** `virtual void OnHotkey();`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L674) **field_declaration** `virtual void OnFocusOut();`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L675) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L677) **field_declaration** `virtual void UpdateRects();`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L679) **field_declaration** `HRESULT AddItem( const WCHAR* strText, void* pData );`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L680) **field_declaration** `void RemoveAllItems();`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L681) **field_declaration** `void RemoveItem( UINT index );`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L682) **field_declaration** `bool ContainsItem( const WCHAR* strText, UINT iStart=0 );`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L683) **field_declaration** `int FindItem( const WCHAR* strText, UINT iStart=0 );`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L684) **field_declaration** `void* GetItemData( const WCHAR* strText );`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L685) **field_declaration** `void* GetItemData( int nIndex );`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L689) **field_declaration** `void* GetSelectedData();`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L690) **field_declaration** `DXUTComboBoxItem* GetSelectedItem();`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L695) **field_declaration** `HRESULT SetSelectedByIndex( UINT index );`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L696) **field_declaration** `HRESULT SetSelectedByText( const WCHAR* strText );`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L697) **field_declaration** `HRESULT SetSelectedByData( void* pData );`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L700) **field_declaration** `int m_iSelected;`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L701) **field_declaration** `int m_iFocused;`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L702) **field_declaration** `int m_nDropHeight;`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L703) **field_declaration** `CDXUTScrollBar m_ScrollBar;`
- [L704](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L704) **field_declaration** `int m_nSBWidth;`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L706) **field_declaration** `bool m_bOpened;`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L708) **field_declaration** `RECT m_rcText;`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L709) **field_declaration** `RECT m_rcButton;`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L710) **field_declaration** `RECT m_rcDropdown;`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L711) **field_declaration** `RECT m_rcDropdownText;`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L714) **field_declaration** `CGrowableArray< DXUTComboBoxItem* > m_Items;`
- [L721–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L721-L756) **class_specifier** `CDXUTSlider`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L724) **declaration** `CDXUTSlider( CDXUTDialog *pDialog = NULL );`
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L726) **field_declaration** `virtual BOOL ContainsPoint( POINT pt );`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L728) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L729) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L731) **field_declaration** `virtual void UpdateRects();`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L733) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L739) **field_declaration** `void SetRange( int nMin, int nMax );`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L742) **field_declaration** `void SetValueInternal( int nValue, bool bFromInput );`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L743) **field_declaration** `int ValueFromPos( int x );`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L745) **field_declaration** `int m_nValue;`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L747) **field_declaration** `int m_nMin;`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L748) **field_declaration** `int m_nMax;`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L750) **field_declaration** `int m_nDragX;`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L751) **field_declaration** `int m_nDragOffset;`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L752) **field_declaration** `int m_nButtonX;`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L754) **field_declaration** `bool m_bPressed;`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L755) **field_declaration** `RECT m_rcButton;`
- [L762–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L762-L824) **class_specifier** `CUniBuffer`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L765) **declaration** `CUniBuffer( int nInitialSize = 1 );`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L766) **declaration** `~CUniBuffer();`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L768) **field_declaration** `static void Initialize();`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L769) **field_declaration** `static void Uninitialize();`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L772) **field_declaration** `bool SetBufferSize( int nSize );`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L776) **field_declaration** `WCHAR& operator[]( int n );`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L779) **field_declaration** `void Clear();`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L781) **field_declaration** `bool InsertChar( int nIndex, WCHAR wChar );`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L782) **field_declaration** `bool RemoveChar( int nIndex );`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L783) **field_declaration** `bool InsertString( int nIndex, const WCHAR *pStr, int nCount = -1 );`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L784) **field_declaration** `bool SetText( LPCWSTR wszText );`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L787) **field_declaration** `HRESULT CPtoX( int nCP, BOOL bTrail, int *pX );`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L788) **field_declaration** `HRESULT XtoCP( int nX, int *pCP, int *pnTrail );`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L789) **field_declaration** `void GetPriorItemPos( int nCP, int *pPrior );`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L790) **field_declaration** `void GetNextItemPos( int nCP, int *pPrior );`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L793) **field_declaration** `HRESULT Analyse();`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L795) **field_declaration** `WCHAR* m_pwszBuffer;`
- [L796](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L796) **field_declaration** `int m_nBufferSize;`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L799) **field_declaration** `DXUTFontNode* m_pFontNode;`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L800) **field_declaration** `bool m_bAnalyseRequired;`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L801) **field_declaration** `SCRIPT_STRING_ANALYSIS m_Analysis;`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L814) **declaration** `static HRESULT (WINAPI *_ScriptApplyDigitSubstitution)( const SCRIPT_DIGITSUBSTITUTE*, SCRIPT_CONTROL*, SCRIPT_STATE* );`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L815) **declaration** `static HRESULT (WINAPI *_ScriptStringAnalyse)( HDC, const void *, int, int, int, DWORD, int, SCRIPT_CONTROL*, SCRIPT_STATE*, const int*, SCRIPT_TABDEF*, const BYTE*, SCRIPT_STRING_ANALYSIS* );`
- [L816](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L816) **declaration** `static HRESULT (WINAPI *_ScriptStringCPtoX)( SCRIPT_STRING_ANALYSIS, int, BOOL, int* );`
- [L817](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L817) **declaration** `static HRESULT (WINAPI *_ScriptStringXtoCP)( SCRIPT_STRING_ANALYSIS, int, int*, int* );`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L818) **declaration** `static HRESULT (WINAPI *_ScriptStringFree)( SCRIPT_STRING_ANALYSIS* );`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L819) **field_declaration** `static const SCRIPT_LOGATTR* (WINAPI *_ScriptString_pLogAttr)( SCRIPT_STRING_ANALYSIS );`
- [L820](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L820) **field_declaration** `static const int* (WINAPI *_ScriptString_pcOutChars)( SCRIPT_STRING_ANALYSIS );`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L822) **field_declaration** `static HINSTANCE s_hDll;`
- [L829–886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L829-L886) **class_specifier** `CDXUTEditBox`
- [L832](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L832) **declaration** `CDXUTEditBox( CDXUTDialog *pDialog = NULL );`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L833) **declaration** `virtual ~CDXUTEditBox();`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L835) **field_declaration** `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L836](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L836) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L837) **field_declaration** `virtual bool MsgProc( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L838) **field_declaration** `virtual void UpdateRects();`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L840) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L841) **field_declaration** `virtual void OnFocusIn();`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L843) **field_declaration** `void SetText( LPCWSTR wszText, bool bSelected = false );`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L846) **field_declaration** `HRESULT GetTextCopy( LPWSTR strDest, UINT bufferCount );`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L847) **field_declaration** `void ClearText();`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L854) **field_declaration** `void ParseFloatArray( float *pNumbers, int nCount );`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L855) **field_declaration** `void SetTextFloatArray( const float *pNumbers, int nCount );`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L858) **field_declaration** `void PlaceCaret( int nCP );`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L859) **field_declaration** `void DeleteSelectionText();`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L860) **field_declaration** `void ResetCaretBlink();`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L861) **field_declaration** `void CopyToClipboard();`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L862) **field_declaration** `void PasteFromClipboard();`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L864) **field_declaration** `CUniBuffer m_Buffer;`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L865) **field_declaration** `int m_nBorder;`
- [L866](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L866) **field_declaration** `int m_nSpacing;`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L867) **field_declaration** `RECT m_rcText;`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L868) **field_declaration** `RECT m_rcRender[9];`
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L869) **field_declaration** `double m_dfBlink;`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L870) **field_declaration** `double m_dfLastBlink;`
- [L871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L871) **field_declaration** `bool m_bCaretOn;`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L872) **field_declaration** `int m_nCaret;`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L873) **field_declaration** `bool m_bInsertMode;`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L874) **field_declaration** `int m_nSelStart;`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L875) **field_declaration** `int m_nFirstVisible;`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L876) **field_declaration** `D3DCOLOR m_TextColor;`
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L877) **field_declaration** `D3DCOLOR m_SelTextColor;`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L878) **field_declaration** `D3DCOLOR m_SelBkColor;`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L879) **field_declaration** `D3DCOLOR m_CaretColor;`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L882) **field_declaration** `bool m_bMouseDrag;`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L885) **field_declaration** `static bool s_bHideCaret;`
- [L892–893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L892-L893) **preproc_def** `#define MAX_CANDLIST 10`
- [L893–894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L893-L894) **preproc_def** `#define MAX_COMPSTRING_SIZE 256`
- [L895–1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L895-L1080) **class_specifier** `CDXUTIMEEditBox`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L930) **field_declaration** `static INPUTCONTEXT* (WINAPI * _ImmLockIMC)( HIMC );`
- [L931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L931) **declaration** `static BOOL (WINAPI * _ImmUnlockIMC)( HIMC );`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L932) **declaration** `static LPVOID (WINAPI * _ImmLockIMCC)( HIMCC );`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L933) **declaration** `static BOOL (WINAPI * _ImmUnlockIMCC)( HIMCC );`
- [L934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L934) **declaration** `static BOOL (WINAPI * _ImmDisableTextFrameService)( DWORD );`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L935) **declaration** `static LONG (WINAPI * _ImmGetCompositionStringW)( HIMC, DWORD, LPVOID, DWORD );`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L936) **declaration** `static DWORD (WINAPI * _ImmGetCandidateListW)( HIMC, DWORD, LPCANDIDATELIST, DWORD );`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L937) **declaration** `static HIMC (WINAPI * _ImmGetContext)( HWND );`
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L938) **declaration** `static BOOL (WINAPI * _ImmReleaseContext)( HWND, HIMC );`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L939) **declaration** `static HIMC (WINAPI * _ImmAssociateContext)( HWND, HIMC );`
- [L940](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L940) **declaration** `static BOOL (WINAPI * _ImmGetOpenStatus)( HIMC );`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L941) **declaration** `static BOOL (WINAPI * _ImmSetOpenStatus)( HIMC, BOOL );`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L942) **declaration** `static BOOL (WINAPI * _ImmGetConversionStatus)( HIMC, LPDWORD, LPDWORD );`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L943) **declaration** `static HWND (WINAPI * _ImmGetDefaultIMEWnd)( HWND );`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L944) **declaration** `static UINT (WINAPI * _ImmGetIMEFileNameA)( HKL, LPSTR, UINT );`
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L945) **declaration** `static UINT (WINAPI * _ImmGetVirtualKey)( HWND );`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L946) **declaration** `static BOOL (WINAPI * _ImmNotifyIME)( HIMC, DWORD, DWORD, DWORD );`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L947) **declaration** `static BOOL (WINAPI * _ImmSetConversionStatus)( HIMC, DWORD, DWORD );`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L948) **declaration** `static BOOL (WINAPI * _ImmSimulateHotKey)( HWND, DWORD );`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L949) **declaration** `static BOOL (WINAPI * _ImmIsIME)( HKL );`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L952) **declaration** `static UINT (WINAPI * _GetReadingString)( HIMC, UINT, LPWSTR, PINT, BOOL*, PUINT );`
- [L953](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L953) **declaration** `static BOOL (WINAPI * _ShowReadingWindow)( HIMC, BOOL );`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L956) **declaration** `static BOOL (APIENTRY * _VerQueryValueA)( const LPVOID, LPSTR, LPVOID *, PUINT );`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L957) **declaration** `static BOOL (APIENTRY * _GetFileVersionInfoA)( LPSTR, DWORD, DWORD, LPVOID );`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L958) **declaration** `static DWORD (APIENTRY * _GetFileVersionInfoSizeA)( LPSTR, LPDWORD );`
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L961) **declaration** `CDXUTIMEEditBox( CDXUTDialog *pDialog = NULL );`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L962) **declaration** `virtual ~CDXUTIMEEditBox();`
- [L964](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L964) **field_declaration** `static void Initialize();`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L965) **field_declaration** `static void Uninitialize();`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L967) **field_declaration** `static HRESULT StaticOnCreateDevice();`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L968) **field_declaration** `static bool StaticMsgProc( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L970](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L970) **field_declaration** `static void EnableImeSystem( bool bEnable );`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L972) **field_declaration** `virtual void Render( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L973) **field_declaration** `virtual bool MsgProc( UINT uMsg, WPARAM wParam, LPARAM lParam );`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L974) **field_declaration** `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam );`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L975) **field_declaration** `virtual void UpdateRects();`
- [L976](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L976) **field_declaration** `virtual void OnFocusIn();`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L977) **field_declaration** `virtual void OnFocusOut();`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L979) **field_declaration** `void PumpMessage();`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L981) **field_declaration** `virtual void RenderCandidateReadingWindow( IDirect3DDevice9* pd3dDevice, float fElapsedTime, bool bReading );`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L982) **field_declaration** `virtual void RenderComposition( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L983) **field_declaration** `virtual void RenderIndicator( IDirect3DDevice9* pd3dDevice, float fElapsedTime );`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L989) **field_declaration** `static void SendKey( BYTE nVirtKey );`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L990) **field_declaration** `static DWORD GetImeId( UINT uIndex = 0 );`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L991) **field_declaration** `static void CheckInputLocale();`
- [L992](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L992) **field_declaration** `static void CheckToggleState();`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L993) **field_declaration** `static void SetupImeApi();`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L994) **field_declaration** `static void ResetCompositionString();`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L995) **field_declaration** `void TruncateCompString( bool bUseBackSpace = true, int iNewStrLen = 0 );`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L996) **field_declaration** `void FinalizeString( bool bSend );`
- [L997](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L997) **field_declaration** `static void GetReadingWindowOrientation( DWORD dwId );`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L998) **field_declaration** `static void GetPrivateReadingString();`
- [L1000](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1000) **field_declaration** `void SendCompString();`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1003) **enumerator** `INDICATOR_CHS`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1003) **enumerator** `INDICATOR_CHT`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1003) **enumerator** `INDICATOR_JAPANESE`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1003) **enumerator** `INDICATOR_KOREAN`
- [L1003](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1003) **enumerator** `INDICATOR_NON_IME`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1004) **enum_specifier** `IMESTATE`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1004) **enumerator** `IMEUI_STATE_ENGLISH`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1004) **enumerator** `IMEUI_STATE_OFF`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1004) **enumerator** `IMEUI_STATE_ON`
- [L1006–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1006-L1018) **struct_specifier** `CCandList`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1008) **field_declaration** `WCHAR awszCandidate[MAX_CANDLIST][256];`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1009) **field_declaration** `CUniBuffer HoriCand;`
- [L1010](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1010) **field_declaration** `int nFirstSelected;`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1011) **field_declaration** `int nHoriSelectedLen;`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1012) **field_declaration** `DWORD dwCount;`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1013) **field_declaration** `DWORD dwSelection;`
- [L1014](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1014) **field_declaration** `DWORD dwPageSize;`
- [L1015](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1015) **field_declaration** `int nReadingError;`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1016) **field_declaration** `bool bShowWindow;`
- [L1017](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1017) **field_declaration** `RECT rcCandidate;`
- [L1020–1025](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1020-L1025) **struct_specifier** `CInputLocale`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1022) **field_declaration** `HKL m_hKL;`
- [L1023](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1023) **field_declaration** `WCHAR m_wszLangAbb[3];`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1024) **field_declaration** `WCHAR m_wszLang[64];`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1028) **field_declaration** `static HINSTANCE s_hDllImm32;`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1029) **field_declaration** `static HINSTANCE s_hDllVer;`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1030) **field_declaration** `static HIMC s_hImcDef;`
- [L1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1032) **field_declaration** `static HKL s_hklCurrent;`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1033) **field_declaration** `static bool s_bVerticalCand;`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1034) **field_declaration** `static LPWSTR s_wszCurrIndicator;`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1035) **field_declaration** `static WCHAR s_aszIndicator[5][3];`
- [L1036](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1036) **field_declaration** `static bool s_bInsertOnType;`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1037) **field_declaration** `static HINSTANCE s_hDllIme;`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1038) **field_declaration** `static IMESTATE s_ImeState;`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1039) **field_declaration** `static bool s_bEnableImeSystem;`
- [L1040](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1040) **field_declaration** `static POINT s_ptCompString;`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1041) **field_declaration** `static int s_nCompCaret;`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1042) **field_declaration** `static int s_nFirstTargetConv;`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1043) **field_declaration** `static CUniBuffer s_CompString;`
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1044) **field_declaration** `static BYTE s_abCompStringAttr[MAX_COMPSTRING_SIZE];`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1045) **field_declaration** `static DWORD s_adwCompStringClause[MAX_COMPSTRING_SIZE];`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1046) **field_declaration** `static WCHAR s_wszReadingString[32];`
- [L1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1047) **field_declaration** `static CCandList s_CandList;`
- [L1048](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1048) **field_declaration** `static bool s_bShowReadingWindow;`
- [L1049](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1049) **field_declaration** `static bool s_bHorizontalReading;`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1050) **field_declaration** `static bool s_bChineseIME;`
- [L1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1051) **field_declaration** `static CGrowableArray< CInputLocale > s_Locale;`
- [L1054](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1054) **field_declaration** `D3DCOLOR m_ReadingColor;`
- [L1055](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1055) **field_declaration** `D3DCOLOR m_ReadingWinColor;`
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1056) **field_declaration** `D3DCOLOR m_ReadingSelColor;`
- [L1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1057) **field_declaration** `D3DCOLOR m_ReadingSelBkColor;`
- [L1058](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1058) **field_declaration** `D3DCOLOR m_CandidateColor;`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1059) **field_declaration** `D3DCOLOR m_CandidateWinColor;`
- [L1060](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1060) **field_declaration** `D3DCOLOR m_CandidateSelColor;`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1061) **field_declaration** `D3DCOLOR m_CandidateSelBkColor;`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1062) **field_declaration** `D3DCOLOR m_CompColor;`
- [L1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1063) **field_declaration** `D3DCOLOR m_CompWinColor;`
- [L1064](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1064) **field_declaration** `D3DCOLOR m_CompCaretColor;`
- [L1065](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1065) **field_declaration** `D3DCOLOR m_CompTargetColor;`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1066) **field_declaration** `D3DCOLOR m_CompTargetBkColor;`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1067) **field_declaration** `D3DCOLOR m_CompTargetNonColor;`
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1068) **field_declaration** `D3DCOLOR m_CompTargetNonBkColor;`
- [L1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1069) **field_declaration** `D3DCOLOR m_IndicatorImeColor;`
- [L1070](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1070) **field_declaration** `D3DCOLOR m_IndicatorEngColor;`
- [L1071](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1071) **field_declaration** `D3DCOLOR m_IndicatorBkColor;`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1074) **field_declaration** `int m_nIndicatorWidth;`
- [L1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1075) **field_declaration** `RECT m_rcIndicator;`
- [L1078](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1078) **field_declaration** `static bool m_bIMEStaticMsgProcCalled;`


## Conditional compilation and directives
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L9) `#ifndef DXUT_GUI_H`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L10) `#define DXUT_GUI_H`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L19) `#define EVENT_BUTTON_CLICKED 0x0101`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L20) `#define EVENT_COMBOBOX_SELECTION_CHANGED 0x0201`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L21) `#define EVENT_RADIOBUTTON_CHANGED 0x0301`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L22) `#define EVENT_CHECKBOX_CHANGED 0x0401`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L23) `#define EVENT_SLIDER_VALUE_CHANGED 0x0501`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L24) `#define EVENT_EDITBOX_STRING 0x0601`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L27) `#define EVENT_EDITBOX_CHANGE 0x0602`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L28) `#define EVENT_LISTBOX_ITEM_DBLCLK 0x0701`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L31) `#define EVENT_LISTBOX_SELECTION 0x0702`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L83) `#define MAX_CONTROL_STATES 6`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L892) `#define MAX_CANDLIST 10`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L893) `#define MAX_COMPSTRING_SIZE 256`
- [L1077](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1077) `#if defined(DEBUG) \| defined(_DEBUG)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1079) `#endif`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L1084) `#endif`


## Function list
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L147) `CDXUTStatic* GetStatic( int ID )` → [`GetStatic`](../../../symbols/8f.md#sym-8f53409af2cc95acb84c5aaaef21d9722f641dfb)
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L148) `CDXUTButton* GetButton( int ID )` → [`GetButton`](../../../symbols/83.md#sym-833a27166dcde86abb7abf03174ce74a8aca5ac1)
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L149) `CDXUTCheckBox* GetCheckBox( int ID )` → [`GetCheckBox`](../../../symbols/58.md#sym-5892ba1db7edda555f77e6ad65a6463b7c81a319)
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L150) `CDXUTRadioButton* GetRadioButton( int ID )` → [`GetRadioButton`](../../../symbols/4f.md#sym-4f7a3bdcf55746dbba1ba55eb69ab1d86ff8e79d)
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L151) `CDXUTComboBox* GetComboBox( int ID )` → [`GetComboBox`](../../../symbols/f3.md#sym-f338db3b83c9aac511790a789bff4d9947e9527f)
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L152) `CDXUTSlider* GetSlider( int ID )` → [`GetSlider`](../../../symbols/78.md#sym-78d5e25cc648b72682fd85835da54e119451a5b8)
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L153) `CDXUTEditBox* GetEditBox( int ID )` → [`GetEditBox`](../../../symbols/33.md#sym-336c39445feb43fbe3eab553d2926b0285628977)
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L154) `CDXUTIMEEditBox* GetIMEEditBox( int ID )` → [`GetIMEEditBox`](../../../symbols/90.md#sym-900414971ce1e388ac7523ff79c3524fb40314f1)
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L155) `CDXUTListBox* GetListBox( int ID )` → [`GetListBox`](../../../symbols/90.md#sym-90eeea2c1d0c7da8b85e9f683a8980b1981acf91)
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L183) `bool GetVisible()` → [`GetVisible`](../../../symbols/69.md#sym-69da4809286a78aa09dc2c1878a669e7a3476643)
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L184) `void SetVisible( bool bVisible )` → [`SetVisible`](../../../symbols/19.md#sym-19f15895242ad6c608ff4102167b638230ec327a)
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L185) `bool GetMinimized()` → [`GetMinimized`](../../../symbols/71.md#sym-71bdb13ade3191051cf321496271cfa5b32424bf)
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L186) `void SetMinimized( bool bMinimized )` → [`SetMinimized`](../../../symbols/75.md#sym-75fc01d511abc4cd5ca20cd235ca95fa7c7d5806)
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L187) `void SetBackgroundColors( D3DCOLOR colorAllCorners )` → [`SetBackgroundColors`](../../../symbols/8c.md#sym-8cbb51b5b959a6cfc18a2027b1b0f283ea2f7c38)
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L189) `void EnableCaption( bool bEnable )` → [`EnableCaption`](../../../symbols/6a.md#sym-6a5a1a2d09298dc572225b55ae10d9dbe3c4961f)
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L190) `int GetCaptionHeight() const` → [`GetCaptionHeight`](../../../symbols/58.md#sym-5875abc5590e40ae589a40f377e43d660d20f307)
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L191) `void SetCaptionHeight( int nHeight )` → [`SetCaptionHeight`](../../../symbols/d9.md#sym-d970800b1228a2d0020133cabe29a9d4db054aa2)
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L192) `void SetCaptionText( const wchar_t *pwszText )` → [`SetCaptionText`](../../../symbols/f4.md#sym-f477f90e71385fe101bc6daeda0f5fdffa517120)
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L193) `void GetLocation( POINT &Pt ) const` → [`GetLocation`](../../../symbols/d3.md#sym-d356ec9f3ec666a876aea7047a2ce9f3d2993dac)
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L194) `void SetLocation( int x, int y )` → [`SetLocation`](../../../symbols/3e.md#sym-3eef4e8dc7b0a7d529f43585e54bc5d370009456)
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L195) `void SetSize( int width, int height )` → [`SetSize`](../../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L196) `int GetWidth()` → [`GetWidth`](../../../symbols/11.md#sym-11aea8bdac098618f22f82dac0a882d515635a40)
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L197) `int GetHeight()` → [`GetHeight`](../../../symbols/86.md#sym-869452f1b850ce6c1f8bb9ef1e140cfd74a2062d)
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L201) `static void SetRefreshTime( float fTime )` → [`SetRefreshTime`](../../../symbols/9b.md#sym-9bed33d7bab0a5eac192778918570642ed7aa2fb)
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L211) `void EnableNonUserEvents( bool bEnable )` → [`EnableNonUserEvents`](../../../symbols/3c.md#sym-3c404f893c9e77d22143f6cf08873c77a4caff70)
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L212) `void EnableKeyboardInput( bool bEnable )` → [`EnableKeyboardInput`](../../../symbols/cf.md#sym-cfd93acd5ead98a085a486b63838d51b59a7f108)
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L213) `void EnableMouseInput( bool bEnable )` → [`EnableMouseInput`](../../../symbols/5c.md#sym-5c81f013d5e3fd6cbc767146324c48116698ab18)
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L227) `CDXUTDialogResourceManager* GetManager()` → [`GetManager`](../../../symbols/d7.md#sym-d7f47c75476f05f16c05dc47e33ed692a3783c8c)
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L328) `DXUTFontNode* GetFontNode( int iIndex )` → [`GetFontNode`](../../../symbols/db.md#sym-db7d39c39e494453c7c6cc71289ccdde4530c761)
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L329) `DXUTTextureNode* GetTextureNode( int iIndex )` → [`GetTextureNode`](../../../symbols/e8.md#sym-e8662bec3800390f62572e11ebaa07cab910020d)
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L330) `IDirect3DDevice9* GetD3DDevice()` → [`GetD3DDevice`](../../../symbols/e1.md#sym-e192c8dbed169f157a561ee79cbd86e51f5c22fa)
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L357) `virtual HRESULT OnInit()` → [`OnInit`](../../../symbols/cb.md#sym-cb2b8c8bff23f0b5284bd4f85d2c9e04b704d932)
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L362) `virtual bool MsgProc( UINT uMsg, WPARAM wParam, LPARAM lParam )` → [`MsgProc`](../../../symbols/6e.md#sym-6e9e495dea36c7748a0b5b159903bf252277617e)
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L364) `virtual bool HandleKeyboard( UINT uMsg, WPARAM wParam, LPARAM lParam )` → [`HandleKeyboard`](../../../symbols/6a.md#sym-6aad90cb71a4c75d40cba69e787c59a2adef332d)
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L365) `virtual bool HandleMouse( UINT uMsg, POINT pt, WPARAM wParam, LPARAM lParam )` → [`HandleMouse`](../../../symbols/fb.md#sym-fb1170846763f7b3e977588cee139f163e9bdfa5)
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L367) `virtual bool CanHaveFocus()` → [`CanHaveFocus`](../../../symbols/ad.md#sym-ad23ef78f3533396771c937eb056566146afaace)
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L368) `virtual void OnFocusIn()` → [`OnFocusIn`](../../../symbols/08.md#sym-08f9c50fb53fb03624504315129c9e43ef844e31)
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L369) `virtual void OnFocusOut()` → [`OnFocusOut`](../../../symbols/9f.md#sym-9f2000a55b7036b4b02bbcb4d501129f885f1188)
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L370) `virtual void OnMouseEnter()` → [`OnMouseEnter`](../../../symbols/ae.md#sym-aeebd5451cd610fd41b563142b1715878fb6841e)
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L371) `virtual void OnMouseLeave()` → [`OnMouseLeave`](../../../symbols/c7.md#sym-c7262ac1109aacdeca01f92a9a0634d89690f3ef)
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L372) `virtual void OnHotkey()` → [`OnHotkey`](../../../symbols/71.md#sym-7125913299ace8c836ba6661a088934c0e14b2d2)
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L374) `virtual BOOL ContainsPoint( POINT pt )` → [`ContainsPoint`](../../../symbols/66.md#sym-66be8a64551d7bb204ef40e080f4075296351f92)
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L376) `virtual void SetEnabled( bool bEnabled )` → [`SetEnabled`](../../../symbols/9b.md#sym-9b98a9a5ed5e47c3d04b7f1216682f7b149f5e23)
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L377) `virtual bool GetEnabled()` → [`GetEnabled`](../../../symbols/b2.md#sym-b2e0d7f78330ed7ccbf19c91fbb7c1b51f194416)
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L378) `virtual void SetVisible( bool bVisible )` → [`SetVisible`](../../../symbols/19.md#sym-19f15895242ad6c608ff4102167b638230ec327a)
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L379) `virtual bool GetVisible()` → [`GetVisible`](../../../symbols/69.md#sym-69da4809286a78aa09dc2c1878a669e7a3476643)
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L381) `UINT GetType() const` → [`GetType`](../../../symbols/8c.md#sym-8c906d9e0e2439238b3263e087aee3d98fa86dea)
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L383) `int GetID() const` → [`GetID`](../../../symbols/ab.md#sym-ab7fc537e1ebb669d9e36054992c0a41585ad219)
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L384) `void SetID( int ID )` → [`SetID`](../../../symbols/3d.md#sym-3d34eedc1b822417b73c242f542f56fbf542a344)
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L386) `void SetLocation( int x, int y )` → [`SetLocation`](../../../symbols/3e.md#sym-3eef4e8dc7b0a7d529f43585e54bc5d370009456)
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L387) `void SetSize( int width, int height )` → [`SetSize`](../../../symbols/e2.md#sym-e22ea1293fb042adc10f80bde302f0bdba0a8509)
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L389) `void SetHotkey( UINT nHotkey )` → [`SetHotkey`](../../../symbols/e9.md#sym-e94bb8f39d39b1192a63bc43099eeb33eac792d7)
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L390) `UINT GetHotkey()` → [`GetHotkey`](../../../symbols/05.md#sym-055f282d37eec5a295145dc4c631c39d417388bc)
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L392) `void SetUserData( void *pUserData )` → [`SetUserData`](../../../symbols/ac.md#sym-ac1ce57b68c57571e28300071a55bc523443d1a2)
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L393) `void *GetUserData() const` → [`GetUserData`](../../../symbols/bb.md#sym-bbfe8a2f798a2e5ead287748c96ee89278a97ad0)
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L396) `CDXUTElement* GetElement( UINT iElement )` → [`GetElement`](../../../symbols/ff.md#sym-ffdd9b5d4b575968b06ee2ccb9ec47e4f641b35a)
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L449) `virtual BOOL ContainsPoint( POINT pt )` → [`ContainsPoint`](../../../symbols/66.md#sym-66be8a64551d7bb204ef40e080f4075296351f92)
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L452) `LPCWSTR GetText()` → [`GetText`](../../../symbols/a3.md#sym-a36b718251e9668cc101169a59d445818fe9dd81)
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L471) `virtual void OnHotkey()` → [`OnHotkey`](../../../symbols/71.md#sym-7125913299ace8c836ba6661a088934c0e14b2d2)
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L473) `virtual BOOL ContainsPoint( POINT pt )` → [`ContainsPoint`](../../../symbols/66.md#sym-66be8a64551d7bb204ef40e080f4075296351f92)
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L474) `virtual bool CanHaveFocus()` → [`CanHaveFocus`](../../../symbols/ad.md#sym-ad23ef78f3533396771c937eb056566146afaace)
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L493) `virtual void OnHotkey()` → [`OnHotkey`](../../../symbols/71.md#sym-7125913299ace8c836ba6661a088934c0e14b2d2)
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L500) `bool GetChecked()` → [`GetChecked`](../../../symbols/9e.md#sym-9e94bfde52b5ec5c6c3a446b460abec9759b2ee9)
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L501) `void SetChecked( bool bChecked )` → [`SetChecked`](../../../symbols/86.md#sym-860fad283948f4918ddfa67d9e5408d2703ff489)
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L522) `virtual void OnHotkey()` → [`OnHotkey`](../../../symbols/71.md#sym-7125913299ace8c836ba6661a088934c0e14b2d2)
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L524) `void SetChecked( bool bChecked, bool bClearGroup=true )` → [`SetChecked`](../../../symbols/86.md#sym-860fad283948f4918ddfa67d9e5408d2703ff489)
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L525) `void SetButtonGroup( UINT nButtonGroup )` → [`SetButtonGroup`](../../../symbols/91.md#sym-9141aa6746f9fda7a58239efa0a4a00fdf6d23df)
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L526) `UINT GetButtonGroup()` → [`GetButtonGroup`](../../../symbols/2d.md#sym-2d3dbfa5db15e488fb0be3334aa1829f8872b1c2)
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L550) `int GetTrackPos()` → [`GetTrackPos`](../../../symbols/94.md#sym-943f17fbc242ba0fb985fccbeab9702248386f71)
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L551) `void SetTrackPos( int nPosition )` → [`SetTrackPos`](../../../symbols/41.md#sym-41c9eab790b4b7e8d53ae8a5d22c4e7f684d83cf)
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L552) `int GetPageSize()` → [`GetPageSize`](../../../symbols/e8.md#sym-e8e000db0ef6213362776e18c328c131a827dc15)
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L553) `void SetPageSize( int nPageSize )` → [`SetPageSize`](../../../symbols/b6.md#sym-b6a9409c38027a1bf6e03caf1306da46429a8f18)
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L603) `virtual HRESULT OnInit()` → [`OnInit`](../../../symbols/cb.md#sym-cb2b8c8bff23f0b5284bd4f85d2c9e04b704d932)
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L604) `virtual bool CanHaveFocus()` → [`CanHaveFocus`](../../../symbols/ad.md#sym-ad23ef78f3533396771c937eb056566146afaace)
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L611) `DWORD GetStyle() const` → [`GetStyle`](../../../symbols/5b.md#sym-5b3c9ae33da26980d46fd6a8ec01123937e5d08d)
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L612) `int GetSize() const` → [`GetSize`](../../../symbols/b2.md#sym-b222f6a1ed8d087a58cf656004068d4cf658e293)
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L613) `void SetStyle( DWORD dwStyle )` → [`SetStyle`](../../../symbols/86.md#sym-86634fe8125824bc413ac59f9cb5b888980bef77)
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L614) `void SetScrollBarWidth( int nWidth )` → [`SetScrollBarWidth`](../../../symbols/cd.md#sym-cdb92c3dc82b75561a25292e2e61e0ad757dc1bb)
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L615) `void SetBorder( int nBorder, int nMargin )` → [`SetBorder`](../../../symbols/f3.md#sym-f3d7bee82177c3e524f0deeb5f6c2c76e73e69a7)
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L625) `DXUTListBoxItem *GetSelectedItem( int nPreviousSelected = -1 )` → [`GetSelectedItem`](../../../symbols/55.md#sym-558efb082ae5b942b8e70aa7bdd4f64f32cb5cf1)
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L667) `virtual HRESULT OnInit()` → [`OnInit`](../../../symbols/cb.md#sym-cb2b8c8bff23f0b5284bd4f85d2c9e04b704d932)
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L673) `virtual bool CanHaveFocus()` → [`CanHaveFocus`](../../../symbols/ad.md#sym-ad23ef78f3533396771c937eb056566146afaace)
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L686) `void SetDropHeight( UINT nHeight )` → [`SetDropHeight`](../../../symbols/c4.md#sym-c4bd6784584fa3539a402a3607951d4e6d17e239)
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L687) `void SetScrollBarWidth( int nWidth )` → [`SetScrollBarWidth`](../../../symbols/cd.md#sym-cdb92c3dc82b75561a25292e2e61e0ad757dc1bb)
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L692) `UINT GetNumItems()` → [`GetNumItems`](../../../symbols/73.md#sym-730198bf459d0f6694a7108f2b2edaf0cfbfec9c)
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L693) `DXUTComboBoxItem* GetItem( UINT index )` → [`GetItem`](../../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99)
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L727) `virtual bool CanHaveFocus()` → [`CanHaveFocus`](../../../symbols/ad.md#sym-ad23ef78f3533396771c937eb056566146afaace)
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L735) `void SetValue( int nValue )` → [`SetValue`](../../../symbols/fc.md#sym-fc71e83ff796b32382ffabce6100248f19fc7e79)
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L736) `int GetValue() const` → [`GetValue`](../../../symbols/4f.md#sym-4f1321209f94054487763a037811cc617c20bc4f)
- [L738](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L738) `void GetRange( int &nMin, int &nMax ) const` → [`GetRange`](../../../symbols/73.md#sym-73d11f075c9f2b98768f8305499f1c371629559e)
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L771) `int GetBufferSize()` → [`GetBufferSize`](../../../symbols/90.md#sym-907e739c8e3491d551760bec1f64bb132a9834b4)
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L773) `int GetTextSize()` → [`GetTextSize`](../../../symbols/fd.md#sym-fd12018149167536cbfa678e825f529d214dc5b9)
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L774) `const WCHAR* GetBuffer()` → [`GetBuffer`](../../../symbols/e1.md#sym-e179077f5b191d92bcc76b1b276ac334f3d44b14)
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L775) `const WCHAR& operator[]( int n ) const` → [`operator`](../../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L777) `DXUTFontNode* GetFontNode()` → [`GetFontNode`](../../../symbols/db.md#sym-db7d39c39e494453c7c6cc71289ccdde4530c761)
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L778) `void SetFontNode( DXUTFontNode *pFontNode )` → [`SetFontNode`](../../../symbols/b9.md#sym-b97b5447260e6fd7b6c2aab6a29b88a7285079f2)
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L805) `static HRESULT WINAPI Dummy_ScriptApplyDigitSubstitution( const SCRIPT_DIGITSUBSTITUTE*, SCRIPT_CONTROL*, SCRIPT_STATE* )` → [`Dummy_ScriptApplyDigitSubstitution`](../../../symbols/84.md#sym-849dd54134a1540f5d12f738a40b77b5aca2e2fb)
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L806) `static HRESULT WINAPI Dummy_ScriptStringAnalyse( HDC, const void *, int, int, int, DWORD, int, SCRIPT_CONTROL*, SCRIPT_STATE*, const int*, SCRIPT_TABDEF*, const BYTE*, SCRIPT_STRING_ANALYSIS* )` → [`Dummy_ScriptStringAnalyse`](../../../symbols/fc.md#sym-fcceffa4646766463f20408d1ba912428c4787f9)
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L807) `static HRESULT WINAPI Dummy_ScriptStringCPtoX( SCRIPT_STRING_ANALYSIS, int, BOOL, int* )` → [`Dummy_ScriptStringCPtoX`](../../../symbols/ef.md#sym-ef74d19291ef19b7d9ea7c0a8399850fd4b4b9b7)
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L808) `static HRESULT WINAPI Dummy_ScriptStringXtoCP( SCRIPT_STRING_ANALYSIS, int, int*, int* )` → [`Dummy_ScriptStringXtoCP`](../../../symbols/b6.md#sym-b65f802c2812b01c62b6cf053748fcba5a9de4d8)
- [L809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L809) `static HRESULT WINAPI Dummy_ScriptStringFree( SCRIPT_STRING_ANALYSIS* )` → [`Dummy_ScriptStringFree`](../../../symbols/e0.md#sym-e04196c0e10be3f1b3a0ad366a75d67bb919f2c4)
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L810) `static const SCRIPT_LOGATTR* WINAPI Dummy_ScriptString_pLogAttr( SCRIPT_STRING_ANALYSIS )` → [`Dummy_ScriptString_pLogAttr`](../../../symbols/1a.md#sym-1a68ee7f60aa1e6a5c957d2f5f7fddaa1e53fc84)
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L811) `static const int* WINAPI Dummy_ScriptString_pcOutChars( SCRIPT_STRING_ANALYSIS )` → [`Dummy_ScriptString_pcOutChars`](../../../symbols/e8.md#sym-e8d15cf507dc1e2b8bcdce481f16c39175879079)
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L839) `virtual bool CanHaveFocus()` → [`CanHaveFocus`](../../../symbols/ad.md#sym-ad23ef78f3533396771c937eb056566146afaace)
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L844) `LPCWSTR GetText()` → [`GetText`](../../../symbols/a3.md#sym-a36b718251e9668cc101169a59d445818fe9dd81)
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L845) `int GetTextLength()` → [`GetTextLength`](../../../symbols/a6.md#sym-a6ee74a85cb0247b6040d7520acd35f26d1d7bb5)
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L848) `virtual void SetTextColor( D3DCOLOR Color )` → [`SetTextColor`](../../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53)
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L849) `void SetSelectedTextColor( D3DCOLOR Color )` → [`SetSelectedTextColor`](../../../symbols/18.md#sym-189dc8fc1a57efd89b86fc50c1789525b6deac3b)
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L850) `void SetSelectedBackColor( D3DCOLOR Color )` → [`SetSelectedBackColor`](../../../symbols/99.md#sym-99d6aa01a33f9420c6c755ff15bf41077e45b908)
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L851) `void SetCaretColor( D3DCOLOR Color )` → [`SetCaretColor`](../../../symbols/8f.md#sym-8f4592da764f7b50fa7a12524981cca69b919b72)
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L852) `void SetBorderWidth( int nBorder )` → [`SetBorderWidth`](../../../symbols/a8.md#sym-a85a787fa2d20b68069c066b5693494c8af14339)
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L853) `void SetSpacing( int nSpacing )` → [`SetSpacing`](../../../symbols/ee.md#sym-eee83aef15c21896b1dcecf86ed4ae9fac9c8074)
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L899) `static INPUTCONTEXT* WINAPI Dummy_ImmLockIMC( HIMC )` → [`Dummy_ImmLockIMC`](../../../symbols/b7.md#sym-b7dc09bb960d389dd3e3977cc53eff19e0855439)
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L900) `static BOOL WINAPI Dummy_ImmUnlockIMC( HIMC )` → [`Dummy_ImmUnlockIMC`](../../../symbols/2f.md#sym-2fdeaf2a6237c6487864456f17bc208a2d8ee040)
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L901) `static LPVOID WINAPI Dummy_ImmLockIMCC( HIMCC )` → [`Dummy_ImmLockIMCC`](../../../symbols/81.md#sym-8109559cb810b16088c1da2f98a8df6397dda350)
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L902) `static BOOL WINAPI Dummy_ImmUnlockIMCC( HIMCC )` → [`Dummy_ImmUnlockIMCC`](../../../symbols/00.md#sym-009294fc2971d110266e835f2dbf025db831b879)
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L903) `static BOOL WINAPI Dummy_ImmDisableTextFrameService( DWORD )` → [`Dummy_ImmDisableTextFrameService`](../../../symbols/ff.md#sym-ff37a1d877b503ac2d4d4a2c2e2cf8a4d11b6206)
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L904) `static LONG WINAPI Dummy_ImmGetCompositionStringW( HIMC, DWORD, LPVOID, DWORD )` → [`Dummy_ImmGetCompositionStringW`](../../../symbols/d7.md#sym-d7c511b5e8fd5b26513f45697f6163fc3e5b2502)
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L905) `static DWORD WINAPI Dummy_ImmGetCandidateListW( HIMC, DWORD, LPCANDIDATELIST, DWORD )` → [`Dummy_ImmGetCandidateListW`](../../../symbols/03.md#sym-03227758fe51fbd7fe38ba4e8f910acce73d03c5)
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L906) `static HIMC WINAPI Dummy_ImmGetContext( HWND )` → [`Dummy_ImmGetContext`](../../../symbols/fe.md#sym-fe254ffbd5be44e13fc908bc174fd6636f53723f)
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L907) `static BOOL WINAPI Dummy_ImmReleaseContext( HWND, HIMC )` → [`Dummy_ImmReleaseContext`](../../../symbols/5c.md#sym-5cad596ba7aead70cf5982338d8a10313a1ed77c)
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L908) `static HIMC WINAPI Dummy_ImmAssociateContext( HWND, HIMC )` → [`Dummy_ImmAssociateContext`](../../../symbols/08.md#sym-08aacf7e5529768ebaeb0474ac56e2d507188190)
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L909) `static BOOL WINAPI Dummy_ImmGetOpenStatus( HIMC )` → [`Dummy_ImmGetOpenStatus`](../../../symbols/da.md#sym-da2b1e5dbc1d38bc22bac4bb9e4fce947a188968)
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L910) `static BOOL WINAPI Dummy_ImmSetOpenStatus( HIMC, BOOL )` → [`Dummy_ImmSetOpenStatus`](../../../symbols/ab.md#sym-ab3ef614274db064b1d0736e1482db420956f1ca)
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L911) `static BOOL WINAPI Dummy_ImmGetConversionStatus( HIMC, LPDWORD, LPDWORD )` → [`Dummy_ImmGetConversionStatus`](../../../symbols/c7.md#sym-c7b44bd36456ac77303a334bfca320a7528794c2)
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L912) `static HWND WINAPI Dummy_ImmGetDefaultIMEWnd( HWND )` → [`Dummy_ImmGetDefaultIMEWnd`](../../../symbols/f5.md#sym-f5e07a5a0034c3a671dfe7253f471108e8279646)
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L913) `static UINT WINAPI Dummy_ImmGetIMEFileNameA( HKL, LPSTR, UINT )` → [`Dummy_ImmGetIMEFileNameA`](../../../symbols/b4.md#sym-b48ac9926008a1daca5e8cc237722ba81380abfc)
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L914) `static UINT WINAPI Dummy_ImmGetVirtualKey( HWND )` → [`Dummy_ImmGetVirtualKey`](../../../symbols/7b.md#sym-7b470f06931f64949dc712f746bc491c60d6066e)
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L915) `static BOOL WINAPI Dummy_ImmNotifyIME( HIMC, DWORD, DWORD, DWORD )` → [`Dummy_ImmNotifyIME`](../../../symbols/b0.md#sym-b068bd62616bbbdb49559fd58f9d195ae1b09414)
- [L916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L916) `static BOOL WINAPI Dummy_ImmSetConversionStatus( HIMC, DWORD, DWORD )` → [`Dummy_ImmSetConversionStatus`](../../../symbols/a7.md#sym-a77dabcddbc4e7c5c449f9ef8134fff982d3d669)
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L917) `static BOOL WINAPI Dummy_ImmSimulateHotKey( HWND, DWORD )` → [`Dummy_ImmSimulateHotKey`](../../../symbols/4b.md#sym-4b407f0e4f8d8420651bd90cfe0acbecaf624faf)
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L918) `static BOOL WINAPI Dummy_ImmIsIME( HKL )` → [`Dummy_ImmIsIME`](../../../symbols/fb.md#sym-fbc9bb869b31932848d24f570139eb79904dc556)
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L921) `static UINT WINAPI Dummy_GetReadingString( HIMC, UINT, LPWSTR, PINT, BOOL*, PUINT )` → [`Dummy_GetReadingString`](../../../symbols/22.md#sym-22b892ff05f98f0128b8e45a5f368c6eb9a9945f)
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L922) `static BOOL WINAPI Dummy_ShowReadingWindow( HIMC, BOOL )` → [`Dummy_ShowReadingWindow`](../../../symbols/5e.md#sym-5e47877a1bac35df59b17a892eed7bd0e7773653)
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L925) `static BOOL APIENTRY Dummy_VerQueryValueA( const LPVOID, LPSTR, LPVOID *, PUINT )` → [`Dummy_VerQueryValueA`](../../../symbols/05.md#sym-05f5e1e174bbfebf97581429c7b563272948d410)
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L926) `static BOOL APIENTRY Dummy_GetFileVersionInfoA( LPSTR, DWORD, DWORD, LPVOID )` → [`Dummy_GetFileVersionInfoA`](../../../symbols/65.md#sym-651724c37b38681407a12f441b01bd6ea094680a)
- [L927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L927) `static DWORD APIENTRY Dummy_GetFileVersionInfoSizeA( LPSTR, LPDWORD )` → [`Dummy_GetFileVersionInfoSizeA`](../../../symbols/b3.md#sym-b34316170bf74ac8ae831a836940765a2ee85401)
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L986) `static WORD GetLanguage()` → [`GetLanguage`](../../../symbols/cd.md#sym-cd479ce054357238254be76dd97c7480e47b3642)
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L987) `static WORD GetPrimaryLanguage()` → [`GetPrimaryLanguage`](../../../symbols/e8.md#sym-e8884dd7569456cc11f3ba46ff31f39b6426f3ea)
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L988) `static WORD GetSubLanguage()` → [`GetSubLanguage`](../../../symbols/f3.md#sym-f3815394154ad4216343a258bc3fc893bf0b580a)


### GetStatic — [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L147)

`CDXUTStatic* GetStatic( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L147) **call_expression** `GetControl( ID, DXUT_CONTROL_STATIC )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L147) **cast_expression** `(CDXUTStatic*) GetControl( ID, DXUT_CONTROL_STATIC )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L147) **return_statement** `return (CDXUTStatic*) GetControl( ID, DXUT_CONTROL_STATIC );`


### GetButton — [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L148)

`CDXUTButton* GetButton( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L148) **call_expression** `GetControl( ID, DXUT_CONTROL_BUTTON )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L148) **cast_expression** `(CDXUTButton*) GetControl( ID, DXUT_CONTROL_BUTTON )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L148) **return_statement** `return (CDXUTButton*) GetControl( ID, DXUT_CONTROL_BUTTON );`


### GetCheckBox — [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L149)

`CDXUTCheckBox* GetCheckBox( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L149) **call_expression** `GetControl( ID, DXUT_CONTROL_CHECKBOX )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L149) **cast_expression** `(CDXUTCheckBox*) GetControl( ID, DXUT_CONTROL_CHECKBOX )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L149) **return_statement** `return (CDXUTCheckBox*) GetControl( ID, DXUT_CONTROL_CHECKBOX );`


### GetRadioButton — [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L150)

`CDXUTRadioButton* GetRadioButton( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L150) **call_expression** `GetControl( ID, DXUT_CONTROL_RADIOBUTTON )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L150) **cast_expression** `(CDXUTRadioButton*) GetControl( ID, DXUT_CONTROL_RADIOBUTTON )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L150) **return_statement** `return (CDXUTRadioButton*) GetControl( ID, DXUT_CONTROL_RADIOBUTTON );`


### GetComboBox — [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L151)

`CDXUTComboBox* GetComboBox( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L151) **call_expression** `GetControl( ID, DXUT_CONTROL_COMBOBOX )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L151) **cast_expression** `(CDXUTComboBox*) GetControl( ID, DXUT_CONTROL_COMBOBOX )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L151) **return_statement** `return (CDXUTComboBox*) GetControl( ID, DXUT_CONTROL_COMBOBOX );`


### GetSlider — [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L152)

`CDXUTSlider* GetSlider( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L152) **call_expression** `GetControl( ID, DXUT_CONTROL_SLIDER )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L152) **cast_expression** `(CDXUTSlider*) GetControl( ID, DXUT_CONTROL_SLIDER )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L152) **return_statement** `return (CDXUTSlider*) GetControl( ID, DXUT_CONTROL_SLIDER );`


### GetEditBox — [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L153)

`CDXUTEditBox* GetEditBox( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L153) **call_expression** `GetControl( ID, DXUT_CONTROL_EDITBOX )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L153) **cast_expression** `(CDXUTEditBox*) GetControl( ID, DXUT_CONTROL_EDITBOX )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L153) **return_statement** `return (CDXUTEditBox*) GetControl( ID, DXUT_CONTROL_EDITBOX );`


### GetIMEEditBox — [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L154)

`CDXUTIMEEditBox* GetIMEEditBox( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L154) **call_expression** `GetControl( ID, DXUT_CONTROL_IMEEDITBOX )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L154) **cast_expression** `(CDXUTIMEEditBox*) GetControl( ID, DXUT_CONTROL_IMEEDITBOX )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L154) **return_statement** `return (CDXUTIMEEditBox*) GetControl( ID, DXUT_CONTROL_IMEEDITBOX );`


### GetListBox — [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L155)

`CDXUTListBox* GetListBox( int ID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L155) **call_expression** `GetControl( ID, DXUT_CONTROL_LISTBOX )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L155) **cast_expression** `(CDXUTListBox*) GetControl( ID, DXUT_CONTROL_LISTBOX )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L155) **return_statement** `return (CDXUTListBox*) GetControl( ID, DXUT_CONTROL_LISTBOX );`


### GetVisible — [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L183)

`bool GetVisible()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L183) **return_statement** `return m_bVisible;`


### SetVisible — [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L184)

`void SetVisible( bool bVisible )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L184) **assignment_expression** `m_bVisible = bVisible`


### GetMinimized — [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L185)

`bool GetMinimized()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L185) **return_statement** `return m_bMinimized;`


### SetMinimized — [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L186)

`void SetMinimized( bool bMinimized )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L186) **assignment_expression** `m_bMinimized = bMinimized`


### SetBackgroundColors — [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L187)

`void SetBackgroundColors( D3DCOLOR colorAllCorners )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L187) **call_expression** `SetBackgroundColors( colorAllCorners, colorAllCorners, colorAllCorners, colorAllCorners )`


### EnableCaption — [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L189)

`void EnableCaption( bool bEnable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L189) **assignment_expression** `m_bCaption = bEnable`


### GetCaptionHeight — [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L190)

`int GetCaptionHeight() const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L190) **return_statement** `return m_nCaptionHeight;`


### SetCaptionHeight — [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L191)

`void SetCaptionHeight( int nHeight )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L191) **assignment_expression** `m_nCaptionHeight = nHeight`


### SetCaptionText — [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L192)

`void SetCaptionText( const wchar_t *pwszText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L192) **binary_expression** `sizeof(m_wszCaption)/sizeof(m_wszCaption[0])`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L192) **call_expression** `StringCchCopyW( m_wszCaption, sizeof(m_wszCaption)/sizeof(m_wszCaption[0]), pwszText)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L192) **sizeof_expression** `sizeof(m_wszCaption)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L192) **sizeof_expression** `sizeof(m_wszCaption[0])`


### GetLocation — [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L193)

`void GetLocation( POINT &Pt ) const`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L193) **assignment_expression** `Pt.x = m_x`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L193) **assignment_expression** `Pt.y = m_y`


### SetLocation — [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L194)

`void SetLocation( int x, int y )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L194) **assignment_expression** `m_x = x`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L194) **assignment_expression** `m_y = y`


### SetSize — [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L195)

`void SetSize( int width, int height )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L195) **assignment_expression** `m_height = height`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L195) **assignment_expression** `m_width = width`


### GetWidth — [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L196)

`int GetWidth()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L196) **return_statement** `return m_width;`


### GetHeight — [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L197)

`int GetHeight()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L197) **return_statement** `return m_height;`


### SetRefreshTime — [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L201)

`static void SetRefreshTime( float fTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L201) **assignment_expression** `s_fTimeRefresh = fTime`


### EnableNonUserEvents — [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L211)

`void EnableNonUserEvents( bool bEnable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L211) **assignment_expression** `m_bNonUserEvents = bEnable`


### EnableKeyboardInput — [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L212)

`void EnableKeyboardInput( bool bEnable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L212) **assignment_expression** `m_bKeyboardInput = bEnable`


### EnableMouseInput — [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L213)

`void EnableMouseInput( bool bEnable )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L213) **assignment_expression** `m_bMouseInput = bEnable`


### GetManager — [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L227)

`CDXUTDialogResourceManager* GetManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L227) **return_statement** `return m_pManager;`


### GetFontNode — [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L328)

`DXUTFontNode* GetFontNode( int iIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L328) **call_expression** `m_FontCache.GetAt( iIndex )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L328) **return_statement** `return m_FontCache.GetAt( iIndex );`


### GetTextureNode — [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L329)

`DXUTTextureNode* GetTextureNode( int iIndex )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L329) **call_expression** `m_TextureCache.GetAt( iIndex )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L329) **return_statement** `return m_TextureCache.GetAt( iIndex );`


### GetD3DDevice — [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L330)

`IDirect3DDevice9* GetD3DDevice()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L330) **return_statement** `return m_pd3dDevice;`


### OnInit — [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L357)

`virtual HRESULT OnInit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L357) **return_statement** `return S_OK;`


### MsgProc — [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L362)

`virtual bool MsgProc( UINT uMsg, WPARAM wParam, LPARAM lParam )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L362) **return_statement** `return false;`


### HandleKeyboard — [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxCommon9/DXUTgui.h#L364)
