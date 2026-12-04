# RanSource/Lib_Helper/MultiSlider.h

Source: [RanSource/Lib_Helper/MultiSlider.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h)

- Encoding: `utf-8-sig`; lines: 237
- Parsed function definitions: 10; syntax errors: 7
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L7) `bubble.h` — relative-casefold: [RanSource/Lib_Helper/Bubble.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Bubble.h)

## Types, fields, declarations, enumerators and macros
- [L2–3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L2-L3) **preproc_def** `#define AFX_MULTISLIDER_H__AC2B03B4_ABE0_11D3_9121_006008682811__INCLUDED_`
- [L17–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L17-L61) **class_specifier** `CMarker`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L36) **field_declaration** `float m_Pos;`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L37) **field_declaration** `CRect m_mainRect;`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L38) **field_declaration** `CRect m_rightRect;`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L39) **field_declaration** `CRect m_leftRect;`
- [L65–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L65-L66) **preproc_def** `#define SLIDER_VERT 1`
- [L68–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L68-L69) **preproc_def** `#define MLTSLD_DISPLAY_COLORS 0x001`
- [L70–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L70-L71) **preproc_def** `#define MLTSLD_DISPLAY_VALUES 0x002`
- [L72–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L72-L73) **preproc_def** `#define MLTSLD_INTEGERS 0x004`
- [L74–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L74-L75) **preproc_def** `#define MLTSLD_DISPLAY_TOOLTIPS 0x008`
- [L76–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L76-L77) **preproc_def** `#define MLTSLD_REMOVE_OUTGOING 0x010`
- [L78–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L78-L79) **preproc_def** `#define MLTSLD_PREVENT_CROSSING 0x020`
- [L80–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L80-L81) **preproc_def** `#define MLTSLD_ALLOW_CHANGE_COLORS 0x040`
- [L82–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L82-L83) **preproc_def** `#define MLTSLD_ALLOW_SET_POS 0x080`
- [L84–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L84-L85) **preproc_def** `#define MLTSLD_INVERT_RANGES 0x100`
- [L86–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L86-L87) **preproc_def** `#define MLTSLD_FOCUS_RECT 0x200`
- [L88–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L88-L89) **preproc_def** `#define MLTSLD_BLOCKED_BY_PREV 1`
- [L89–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L89-L90) **preproc_def** `#define MLTSLD_BLOCKED_BY_NEXT 2`
- [L108–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L108-L230) **class_specifier** `CMultiSlider`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L112) **declaration** `CMultiSlider(int LayoutMask = MLTSLD_DISPLAY_VALUES \| MLTSLD_DISPLAY_TOOLTIPS \| MLTSLD_PREVENT_CROSSING \| MLTSLD_ALLOW_SET_POS);`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L117) **field_declaration** `CObList m_Markers;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L118) **field_declaration** `CMarker* m_pnewMarker;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L119) **field_declaration** `CMarker* m_pdraggedMarker;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L120) **field_declaration** `CMarker* m_pSelectedMarker;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L121) **field_declaration** `CMarker* m_pTTMarker;`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L122) **field_declaration** `CRect m_TTRect;`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L123) **field_declaration** `float prevMin, prevMax;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L125) **field_declaration** `UINT uiToolTipEventId;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L126) **field_declaration** `int iToolTipEventDelay;`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L128) **field_declaration** `int m_numTicks;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L129) **field_declaration** `bool fInit;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L130) **field_declaration** `CRect m_TTWindow;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L131) **field_declaration** `bool fFocus;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L133) **field_declaration** `float m_nAlignment;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L134) **field_declaration** `int m_nLabelWidth;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L135) **field_declaration** `CFont m_labelFont;`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L139) **field_declaration** `int m_LayoutMask;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L141) **field_declaration** `int m_MarkersNum;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L143) **field_declaration** `bool m_bStyleBoth;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L145) **field_declaration** `char m_StyleIdx;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L147) **field_declaration** `char m_DraggedMarkerIsBlocked;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L149) **field_declaration** `HCURSOR m_hCursorDelete;`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L151) **field_declaration** `HCURSOR m_hCursorArrow;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L153) **field_declaration** `CBubble m_wndInfo;`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L155) **field_declaration** `CRect sliderRect;`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L157) **field_declaration** `CRect channelRect;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L159) **field_declaration** `CRect clientRect;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L161) **field_declaration** `CRect thumbRect;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L163) **field_declaration** `CUIntArray m_Colors;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L165) **field_declaration** `char m_RangeDir;`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L166) **field_declaration** `float m_RangeMax;`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L167) **field_declaration** `float m_RangeMin;`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L168) **field_declaration** `float m_RangeWidth;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L169) **field_declaration** `bool m_bDragBoth;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L170) **field_declaration** `float m_DragStartingPos;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L182) **field_declaration** `int GetMarkers(float *value);`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L183) **field_declaration** `int GetMarkersNum();`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L185) **field_declaration** `float GetMaxRange();`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L186) **field_declaration** `float GetMinRange();`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L187) **field_declaration** `bool GetRanges(float &min, float &max);`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L188) **field_declaration** `bool SetRanges(float min, float max, int MarkersNum = 0, float *NewPos = NULL);`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L189) **field_declaration** `bool SetColors(COLORREF *ColorsList);`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L190) **declaration** `virtual ~CMultiSlider();`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L196) **field_declaration** `void Init(float Min, float Max, int TicFreq, int MarkersNum, float *InitPos, COLORREF* ColorsList, int LayoutMask = -1);`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L200) **field_declaration** `void GetMinMax(CPoint pt);`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L201) **field_declaration** `CRect GetMarkerRect(CMarker* pMI);`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L202) **field_declaration** `void SetRectangles(CMarker* pMarker);`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L203) **field_declaration** `void CleanUp();`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L204) **field_declaration** `void ResetMarkers();`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L206) **field_declaration** `int InsertMarker(CMarker *pMarker);`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L207) **field_declaration** `bool RemoveLevelMarker(CMarker *pRemoved);`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L209) **field_declaration** `void Initialize();`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L210) **field_declaration** `void SetInfoWindow(CPoint &point);`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L211) **field_declaration** `void BuildTooltipText(CMarker* pMI, CString &text);`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L212) **field_declaration** `CMarker* MarkerHitTest(CPoint pt);`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L214) **field_declaration** `CMarker* GetNextMarker(POSITION &Pos);`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L215) **field_declaration** `CMarker* GetPrevMarker(POSITION &Pos);`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L216) **field_declaration** `void AvoidCrossing(CMarker *pMarker, float *Position);`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L217) **field_declaration** `void SetSliderValues(float *SliderMin, float *SliderWidth);`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L219) **field_declaration** `afx_msg void OnSetFocus(CWnd* pOldWnd);`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L220) **field_declaration** `afx_msg void OnKillFocus(CWnd* pNewWnd);`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L221) **field_declaration** `afx_msg void OnPaint();`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L222) **field_declaration** `afx_msg void OnLButtonDown(UINT nFlags, CPoint point);`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L223) **field_declaration** `afx_msg void OnLButtonUp(UINT nFlags, CPoint point);`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L224) **field_declaration** `afx_msg void OnMouseMove(UINT nFlags, CPoint point);`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L225) **field_declaration** `afx_msg void OnTimer(UINT nIDEvent);`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L229) **declaration** `DECLARE_MESSAGE_MAP()`

## Conditional compilation and directives
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L1) `#if !defined(AFX_MULTISLIDER_H__AC2B03B4_ABE0_11D3_9121_006008682811__INCLUDED_)`
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L2) `#define AFX_MULTISLIDER_H__AC2B03B4_ABE0_11D3_9121_006008682811__INCLUDED_`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L4) `#if _MSC_VER > 1000`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L6) `#endif`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L65) `#define SLIDER_VERT 1`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L68) `#define MLTSLD_DISPLAY_COLORS 0x001`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L70) `#define MLTSLD_DISPLAY_VALUES 0x002`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L72) `#define MLTSLD_INTEGERS 0x004`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L74) `#define MLTSLD_DISPLAY_TOOLTIPS 0x008`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L76) `#define MLTSLD_REMOVE_OUTGOING 0x010`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L78) `#define MLTSLD_PREVENT_CROSSING 0x020`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L80) `#define MLTSLD_ALLOW_CHANGE_COLORS 0x040`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L82) `#define MLTSLD_ALLOW_SET_POS 0x080`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L84) `#define MLTSLD_INVERT_RANGES 0x100`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L86) `#define MLTSLD_FOCUS_RECT 0x200`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L88) `#define MLTSLD_BLOCKED_BY_PREV 1`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L89) `#define MLTSLD_BLOCKED_BY_NEXT 2`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L237) `#endif`

## Function list
- [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L20-L26) `CMarker (/*int Idx*/)` → [`CMarker`](../../symbols/0d.md#sym-0d74b76e9096efb496c0a78587d26e35b979672b)
- [L28–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L28-L34) `CMarker (const CMarker& src)` → [`CMarker`](../../symbols/0d.md#sym-0d74b76e9096efb496c0a78587d26e35b979672b)
- [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L41-L45) `const BOOL operator == (const CMarker& other)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L47-L50) `const BOOL operator != (const CMarker& other)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L52–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L52-L60) `const CMarker& operator=(const CMarker& src)` → [`operator`](../../symbols/fe.md#sym-fe96dd39756ac41b74283a9292652d366d73931f)
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L184) `void SetMarkersNum(int MarkersNum)` → [`SetMarkersNum`](../../symbols/ad.md#sym-adb8f342122fdcb1e2afe5ea053896e8b80a265b)
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L191) `void SetLayout(int LayoutMask)` → [`SetLayout`](../../symbols/04.md#sym-048180127485358f7f9d2abd33ff0aa390cbee60)
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L192) `bool GetLayoutFeature(int Feature)` → [`GetLayoutFeature`](../../symbols/d4.md#sym-d44309cb891b57e4fdb5e43c7c0bc4fdb2265129)
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L193) `void ResetColors()` → [`ResetColors`](../../symbols/6b.md#sym-6bf2b2db122f41eb24e056cdd4e85272843fc2a2)
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L195) `void ResetAll()` → [`ResetAll`](../../symbols/d8.md#sym-d83b9136a687b2e612833ffdb07e61a07f75fb54)

### CMarker — [L20–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L20-L26)

`CMarker (/*int Idx*/)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L22) **assignment_expression** `m_Pos = -1`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L23) **call_expression** `m_mainRect.SetRectEmpty()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L24) **call_expression** `m_rightRect.SetRectEmpty()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L25) **call_expression** `m_leftRect.SetRectEmpty()`

### CMarker — [L28–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L28-L34)

`CMarker (const CMarker& src)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L30) **assignment_expression** `m_Pos = src.m_Pos`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L31) **assignment_expression** `m_mainRect = src.m_mainRect`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L32) **assignment_expression** `m_rightRect = src.m_rightRect`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L33) **assignment_expression** `m_leftRect = src.m_leftRect`

### operator == — [L41–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L41-L45)

`const BOOL operator == (const CMarker& other)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L43) **binary_expression** `other.m_Pos == m_Pos`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L43) **binary_expression** `other.m_Pos == m_Pos && other.m_mainRect == m_mainRect`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L43) **binary_expression** `other.m_mainRect == m_mainRect`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L43-L44) **binary_expression** `other.m_Pos == m_Pos && other.m_mainRect == m_mainRect && other.m_rightRect == m_rightRect`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L43-L44) **binary_expression** `other.m_Pos == m_Pos && other.m_mainRect == m_mainRect && other.m_rightRect == m_rightRect && other.m_leftRect == m_leftRect`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L43-L44) **return_statement** `return other.m_Pos == m_Pos && other.m_mainRect == m_mainRect && other.m_rightRect == m_rightRect && other.m_leftRect == m_leftRect;`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L44) **binary_expression** `other.m_leftRect == m_leftRect`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L44) **binary_expression** `other.m_rightRect == m_rightRect`

### operator != — [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L47-L50)

`const BOOL operator != (const CMarker& other)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L49) **binary_expression** `*this == other`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L49) **return_statement** `return !(*this == other);`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L49) **unary_expression** `!(*this == other)`

### operator= — [L52–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L52-L60)

`const CMarker& operator=(const CMarker& src)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L54) **assignment_expression** `m_Pos = src.m_Pos`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L55) **assignment_expression** `m_mainRect = src.m_mainRect`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L56) **assignment_expression** `m_rightRect = src.m_rightRect`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L57) **assignment_expression** `m_leftRect = src.m_leftRect`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L59) **return_statement** `return *this;`

### SetMarkersNum — [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L184)

`void SetMarkersNum(int MarkersNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L184) **assignment_expression** `m_MarkersNum = MarkersNum`

### SetLayout — [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L191)

`void SetLayout(int LayoutMask)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L191) **assignment_expression** `m_LayoutMask = LayoutMask`

### GetLayoutFeature — [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L192)

`bool GetLayoutFeature(int Feature)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L192) **binary_expression** `m_LayoutMask & Feature`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L192) **conditional_expression** `(m_LayoutMask & Feature) ? true : false`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L192) **return_statement** `return (m_LayoutMask & Feature) ? true : false;`

### ResetColors — [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L193)

`void ResetColors()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L193) **call_expression** `m_Colors.RemoveAll()`

### ResetAll — [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L195)

`void ResetAll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L195) **call_expression** `CleanUp()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L195) **call_expression** `m_Colors.RemoveAll()`

## Global, member initializer and inline expression evidence
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L1) **unary_expression** `!defined(AFX_MULTISLIDER_H__AC2B03B4_ABE0_11D3_9121_006008682811__INCLUDED_)`
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L4) **binary_expression** `_MSC_VER > 1000`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L112) **binary_expression** `MLTSLD_DISPLAY_VALUES \| MLTSLD_DISPLAY_TOOLTIPS`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L112) **binary_expression** `MLTSLD_DISPLAY_VALUES \| MLTSLD_DISPLAY_TOOLTIPS \| MLTSLD_PREVENT_CROSSING`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L112) **binary_expression** `MLTSLD_DISPLAY_VALUES \| MLTSLD_DISPLAY_TOOLTIPS \| MLTSLD_PREVENT_CROSSING \| MLTSLD_ALLOW_SET_POS`

## Call-name cross-reference candidates
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L195)
- [`RemoveAll`](../../symbols/09.md#sym-09b81c3e50114384e489a7eec0867b66ab171497): [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L193), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L195)
- [`SetRectEmpty`](../../symbols/69.md#sym-69f73224fd5169557d04ed313ff461fc3f7c742d): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L23), [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L24), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L25)

## Lexical fallback (review macro or parser coverage)
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L41) `const BOOL operator == (const CMarker& other)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L47) `const BOOL operator != (const CMarker& other)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L118) `CMarker* m_pnewMarker;`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L119) `CMarker* m_pdraggedMarker;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L120) `CMarker* m_pSelectedMarker;`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L121) `CMarker* m_pTTMarker;`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L182) `int GetMarkers(float *value);`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L188) `bool SetRanges(float min, float max, int MarkersNum = 0, float *NewPos = NULL);`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L189) `bool SetColors(COLORREF *ColorsList);`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L196) `void Init(float Min, float Max, int TicFreq, int MarkersNum, float *InitPos, COLORREF* ColorsList, int LayoutMask = -1);`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L201) `CRect GetMarkerRect(CMarker* pMI);`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L202) `void SetRectangles(CMarker* pMarker);`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L206) `int InsertMarker(CMarker *pMarker);`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L207) `bool RemoveLevelMarker(CMarker *pRemoved);`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L211) `void BuildTooltipText(CMarker* pMI, CString &text);`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L212) `CMarker* MarkerHitTest(CPoint pt);`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L214) `CMarker* GetNextMarker(POSITION &Pos);`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L215) `CMarker* GetPrevMarker(POSITION &Pos);`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L216) `void AvoidCrossing(CMarker *pMarker, float *Position);`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L217) `void SetSliderValues(float *SliderMin, float *SliderWidth);`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L219) `afx_msg void OnSetFocus(CWnd* pOldWnd);`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L220) `afx_msg void OnKillFocus(CWnd* pNewWnd);`

## Parser issue locations
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L219) ERROR
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L220) ERROR
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L221) ERROR
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L222) ERROR
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L223) ERROR
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L224) ERROR
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/MultiSlider.h#L225) ERROR
