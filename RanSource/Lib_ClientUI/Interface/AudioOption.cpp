#include "StdAfx.h"
#include "AudioOption.h"
#include "./BasicTextBox.h"
#include "GameTextControl.h"
#include "UITextControl.h"
#include "./BasicProgressBar.h"
#include "../Lib_Engine/DxCommon/DxFontMan.h"
#include "RANPARAM.h"
#include "DxSoundMan.h"
#include "BgmSound.h"
#include "./BasicButton.h"

#ifdef _DEBUG
#define new DEBUG_NEW
#endif


const long CBasicAudioOption::lCONTROLVOLUME = 2000;

CBasicAudioOption::CBasicAudioOption () :
	m_pSfxProgressBar ( NULL ),
	m_pEnvirProgressBar ( NULL ),
	m_pBgmProgressBar ( NULL )
{
}

CBasicAudioOption::~CBasicAudioOption ()
{
}

void CBasicAudioOption::CreateSubControl ()
{
	CD3DFontPar* pFont = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG );

	CUIControl*	pDummyVolume = NULL;
	CBasicTextBox* pTextBox = NULL;
	CBasicProgressBar* pProgressBar = NULL;
	
	{	
		pProgressBar = new CBasicProgressBar;
		pProgressBar->CreateSub ( this, "HWOPTION_AUDIO_SFX_PROGRESS" );
        pProgressBar->CreateOverImage ( "HWOPTION_AUDIO_SFX_PROGRESS_OVERIMAGE" );
		RegisterControl ( pProgressBar );
		m_pSfxProgressBar = pProgressBar;

		pDummyVolume = new CUIControl;
		pDummyVolume->CreateSub ( this, "HWOPTION_AUDIO_SFX_PROGRESS_DUMMY", UI_FLAG_DEFAULT, HWOPTION_AUDIO_SFX_PROGRESS );
		RegisterControl ( pDummyVolume );


		pProgressBar = new CBasicProgressBar;
		pProgressBar->CreateSub ( this, "HWOPTION_AUDIO_ENVIR_PROGRESS" );
        pProgressBar->CreateOverImage ( "HWOPTION_AUDIO_ENVIR_PROGRESS_OVERIMAGE" );
		RegisterControl ( pProgressBar );
		m_pEnvirProgressBar = pProgressBar;

		pDummyVolume = new CUIControl;
		pDummyVolume->CreateSub ( this, "HWOPTION_AUDIO_ENVIR_PROGRESS_DUMMY", UI_FLAG_DEFAULT, HWOPTION_AUDIO_ENVIR_PROGRESS );
		RegisterControl ( pDummyVolume );


		pProgressBar = new CBasicProgressBar;
		pProgressBar->CreateSub ( this, "HWOPTION_AUDIO_BGM_PROGRESS" );
        pProgressBar->CreateOverImage ( "HWOPTION_AUDIO_BGM_PROGRESS_OVERIMAGE" );
		RegisterControl ( pProgressBar );
		m_pBgmProgressBar = pProgressBar;		

		pDummyVolume = new CUIControl;
		pDummyVolume->CreateSub ( this, "HWOPTION_AUDIO_BGM_PROGRESS_DUMMY", UI_FLAG_DEFAULT, HWOPTION_AUDIO_BGM_PROGRESS );
		RegisterControl ( pDummyVolume );
	}

	{	
		pTextBox = CreateStaticControl ( "HWOPTION_AUDIO_SFX_TEXT", pFont );
		pTextBox->SetOneLineText ( ID2GAMEWORD ( "HWOPTION_AUDIO", 0 ) );
		pTextBox = CreateStaticControl ( "HWOPTION_AUDIO_ENVIR_TEXT", pFont );
		pTextBox->SetOneLineText ( ID2GAMEWORD ( "HWOPTION_AUDIO", 1 ) );
		pTextBox = CreateStaticControl ( "HWOPTION_AUDIO_BGM_TEXT", pFont );
		pTextBox->SetOneLineText ( ID2GAMEWORD ( "HWOPTION_AUDIO", 2 ) );
	}

	{	
		m_pSfxButton = CreateFlipButton ( "HWOPTION_SFX_BUTTON", "HWOPTION_SFX_BUTTON_F", HWOPTION_SFX_BUTTON );
		m_pEnvirButton = CreateFlipButton ( "HWOPTION_ENVIR_BUTTON", "HWOPTION_ENVIR_BUTTON_F", HWOPTION_ENVIR_BUTTON );
		m_pBgmButton = CreateFlipButton ( "HWOPTION_BGM_BUTTON", "HWOPTION_BGM_BUTTON_F", HWOPTION_BGM_BUTTON );
	}
}

CBasicButton* CBasicAudioOption::CreateFlipButton ( char* szButton, char* szButtonFlip, UIGUID ControlID )
{
	CBasicButton* pButton = new CBasicButton;
	pButton->CreateSub ( this, szButton, UI_FLAG_DEFAULT, ControlID );
	pButton->CreateFlip ( szButtonFlip, CBasicButton::RADIO_FLIP );
	pButton->SetControlNameEx ( szButton );
	RegisterControl ( pButton );
	return pButton;
}

CBasicTextBox* CBasicAudioOption::CreateStaticControl ( char* szControlKeyword, CD3DFontPar* pFont )
{
	CBasicTextBox* pStaticText = new CBasicTextBox;
	pStaticText->CreateSub ( this, szControlKeyword );
	pStaticText->SetFont ( pFont );
	RegisterControl ( pStaticText );
	return pStaticText;
}

void CBasicAudioOption::Update ( int x, int y, BYTE LB, BYTE MB, BYTE RB, int nScroll, float fElapsedTime, BOOL bFirstControl )
{
	CUIGroup::Update ( x, y, LB, MB, RB, nScroll, fElapsedTime, bFirstControl );

	if ( bFirstControl )
	{
		if ( m_pSfxProgressBar && m_pSfxProgressBar->IsExclusiveSelfControl() )
		{
			const float fSize = m_pSfxProgressBar->GetGlobalPos ().sizeX;
			const float fPos = float(x) - m_pSfxProgressBar->GetGlobalPos ().left;
			const float fPercent = fPos / fSize;
			m_pSfxProgressBar->SetPercent ( fPercent );
		}

		if ( m_pEnvirProgressBar && m_pEnvirProgressBar->IsExclusiveSelfControl() )
		{
			const float fSize = m_pEnvirProgressBar->GetGlobalPos ().sizeX;
			const float fPos = float(x) - m_pEnvirProgressBar->GetGlobalPos ().left;
			const float fPercent = fPos / fSize;
			m_pEnvirProgressBar->SetPercent ( fPercent );
		}

		if ( m_pBgmProgressBar && m_pBgmProgressBar->IsExclusiveSelfControl() )
		{
			const float fSize = m_pBgmProgressBar->GetGlobalPos ().sizeX;
			const float fPos = float(x) - m_pBgmProgressBar->GetGlobalPos ().left;
			const float fPercent = fPos / fSize;
			m_pBgmProgressBar->SetPercent ( fPercent );
		}
	}
}

void CBasicAudioOption::TranslateUIMessage ( UIGUID ControlID, DWORD dwMsg )
{
	switch ( ControlID )
	{
	case HWOPTION_AUDIO_SFX_PROGRESS:
		{
			if ( CHECK_MOUSE_IN ( dwMsg ) )		
			{
				if ( CHECK_LB_DOWN_LIKE ( dwMsg ) )	
				{			
					m_pSfxProgressBar->SetExclusiveControl();	
				}
				else if ( CHECK_LB_UP_LIKE ( dwMsg ) )	
				{
					m_pSfxProgressBar->ResetExclusiveControl();	
				}
			}
			else if ( CHECK_LB_UP_LIKE ( dwMsg ) )		
			{											
				m_pSfxProgressBar->ResetExclusiveControl();		
			}

			long lVolume = long (lCONTROLVOLUME * m_pSfxProgressBar->GetPercent ());
			if ( lVolume < 1 )	RANPARAM::nSndSfx = DSBVOLUME_MIN;
			else				RANPARAM::nSndSfx = lVolume - lCONTROLVOLUME;
            DxSoundMan::GetInstance().SetSfxVolume ( RANPARAM::nSndSfx );
		}
		break;

	case HWOPTION_AUDIO_ENVIR_PROGRESS:
		{
			if ( CHECK_MOUSE_IN ( dwMsg ) )		
			{
				if ( CHECK_LB_DOWN_LIKE ( dwMsg ) )	
				{			
					m_pEnvirProgressBar->SetExclusiveControl();	
				}
				else if ( CHECK_LB_UP_LIKE ( dwMsg ) )	
				{
					m_pEnvirProgressBar->ResetExclusiveControl();	
				}
			}
			else if ( CHECK_LB_UP_LIKE ( dwMsg ) )		
			{										
				m_pEnvirProgressBar->ResetExclusiveControl();		
			}
			long lVolume = long(lCONTROLVOLUME * m_pEnvirProgressBar->GetPercent ());
			if ( lVolume < 1 )	RANPARAM::nSndMap = DSBVOLUME_MIN;
			else				RANPARAM::nSndMap = lVolume - lCONTROLVOLUME;
			DxSoundMan::GetInstance().SetMapVolume ( RANPARAM::nSndMap );
		}
		break;

	case HWOPTION_AUDIO_BGM_PROGRESS:
		{
			if ( CHECK_MOUSE_IN ( dwMsg ) )
			{
				if ( CHECK_LB_DOWN_LIKE ( dwMsg ) )
				{			
					m_pBgmProgressBar->SetExclusiveControl();
				}
				else if ( CHECK_LB_UP_LIKE ( dwMsg ) )	
				{
					m_pBgmProgressBar->ResetExclusiveControl();	
				}
			}
			else if ( CHECK_LB_UP_LIKE ( dwMsg ) )		
			{										
				m_pBgmProgressBar->ResetExclusiveControl();		
			}
			long lVolume = long(lCONTROLVOLUME * m_pBgmProgressBar->GetPercent ());
			if ( lVolume < 1 )	RANPARAM::nSndMusic = DSBVOLUME_MIN;
			else				RANPARAM::nSndMusic = lVolume - lCONTROLVOLUME;
			DxBgmSound::GetInstance().SetVolume ( RANPARAM::nSndMusic );
		}
		break;

	case HWOPTION_SFX_BUTTON:
		{
			if ( CHECK_MOUSEIN_LBUPLIKE ( dwMsg ) )
			{

				m_bSndMuteSfx = !m_bSndMuteSfx;
				m_pSfxButton->SetFlip( m_bSndMuteSfx );
			}
		}
		break;

	case HWOPTION_ENVIR_BUTTON:
		{
			if ( CHECK_MOUSEIN_LBUPLIKE ( dwMsg ) )
			{	

				m_bSndMuteMap = !m_bSndMuteMap;
				m_pEnvirButton->SetFlip( m_bSndMuteMap );
			}
		}
		break;

	case HWOPTION_BGM_BUTTON:
		{
			if ( CHECK_MOUSEIN_LBUPLIKE ( dwMsg ) )
			{

				m_bSndMuteMusic = !m_bSndMuteMusic;
				m_pBgmButton->SetFlip( m_bSndMuteMusic );
			}
		}
		break;
	}
}

void CBasicAudioOption::LoadCurrentOption ()
{
	long lVolume = 0;
	float fPercent = 0.0f;

	//	SFX	
	if ( RANPARAM::nSndSfx == DSBVOLUME_MIN )
		lVolume = 0;
	else
		lVolume = RANPARAM::nSndSfx + lCONTROLVOLUME;
    fPercent = float(lVolume) / float(lCONTROLVOLUME);
	m_pSfxProgressBar->SetPercent ( fPercent );

	//	Environment
	if ( RANPARAM::nSndMap == DSBVOLUME_MIN )
		lVolume = 0;
	else
		lVolume = RANPARAM::nSndMap + lCONTROLVOLUME;
    fPercent = float(lVolume) / float(lCONTROLVOLUME);
	m_pEnvirProgressBar->SetPercent ( fPercent );

	//	BGM
	if ( RANPARAM::nSndMusic == DSBVOLUME_MIN )
		lVolume = 0;
	else
		lVolume = RANPARAM::nSndMusic + lCONTROLVOLUME;
    fPercent = float(lVolume) / float(lCONTROLVOLUME);
	m_pBgmProgressBar->SetPercent ( fPercent );

	//	소리 설정
	m_bSndMuteSfx = !RANPARAM::bSndMuteSfx;
	m_pSfxButton->SetFlip( m_bSndMuteSfx );

	m_bSndMuteMap = !RANPARAM::bSndMuteMap;
	m_pEnvirButton->SetFlip( m_bSndMuteMap );

	m_bSndMuteMusic = !RANPARAM::bSndMuteMusic;
	m_pBgmButton->SetFlip( m_bSndMuteMusic );
}

void CBasicAudioOption::SetVisibleSingle( BOOL bVisible )
{
	CUIGroup::SetVisibleSingle ( bVisible );

	if( bVisible )
	{
		LoadCurrentOption();
	}
}