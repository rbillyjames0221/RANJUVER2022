
#pragma	once

#include "UIControl.h"
#include "UIControlContainer.h"
#include "UIMessageQueue.h"

class CUIGroup : public CUIControl
{
public:
	CUIGroup ();
	virtual	~CUIGroup ();

protected:
	CUIControlContainer	m_ControlContainer; 


public:
	BOOL RegisterControl( CUIControl* pNewControl ); 
	CUIControl*	FindControl( UIGUID ControlID );

	virtual BOOL IsExclusiveControl();
	virtual void ResetExclusiveControl();
	virtual void SetExclusiveControl();

protected:
	BOOL m_bClickedFoldControl;
	INT m_nCurFoldGroupID;
	BOOL m_bAllExclusiveControl;

	VOID InitFoldGroup();
	BOOL IsClickedFoldControl( CUIControl * pControl );
	VOID SetClickedFoldControl( CUIControl * pControl );
	VOID SetFoldGroup( CUIControl * pControl, INT nGroupID );
	
public:
	virtual	void AlignSubControl( const UIRECT& rcParentOldPos, const UIRECT& rcParentNewPos );
	virtual void ReSizeControl( const UIRECT& rcParentOldPos, const UIRECT& rcParentNewPos );
	virtual	void TranslateUIMessage( UIGUID ControlID, DWORD dwMsg ) {}
	virtual void ResetMessageEx();
	virtual void RemoveAll() { m_ControlContainer.RemoveAll(); }
	virtual bool DeleteControl ( UIGUID ControlID, int refactoring ); 

protected:
	virtual void Update( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl );

public:

	virtual	void SetDiffuse(D3DCOLOR _diffuse);
	
	virtual void SetGlobalPos(const UIRECT& Pos);
	virtual void SetGlobalPos(const D3DXVECTOR2& vPos);

	virtual void SetTransparentOption ( BOOL bTransparency );

	virtual	BOOL SetFadeIn ();
	virtual	BOOL SetFadeOut();

public:

	virtual HRESULT InitDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );
	virtual HRESULT InvalidateDeviceObjects ();
	virtual HRESULT RestoreDeviceObjects ( LPDIRECT3DDEVICEQ pd3dDevice );
	virtual HRESULT DeleteDeviceObjects ();
	virtual HRESULT Render ( LPDIRECT3DDEVICEQ pd3dDevice );
	virtual HRESULT FrameMove( LPDIRECT3DDEVICEQ pd3dDevice, float fTime, float fElapsedTime );

};
