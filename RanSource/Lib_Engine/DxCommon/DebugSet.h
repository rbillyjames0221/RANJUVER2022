//#include "OutPutStream.h"

#ifndef	__C_DEBUGSET__
#define	__C_DEBUGSET__

#define _ON_DEBUGSET

#include "../Common/gassert.h"
#include <string>

class	CD3DFontPar;
namespace CDebugSet
{
	#define ToViewP(arg) (ToView(PSTREAM(arg)))

#ifdef _ON_DEBUGSET
	
	void ToView ( const char *szFormat, ... );
	

	void ToView ( int line, const char *szFormat, ... );
	void ToView ( int nChannel, int line, const char *szFormat, ... );
	void ToListView ( const char *szFormat, ... );

	void ToPos ( float x, float y, const char *szFormat, ... );
#else
	inline void ToView ( const char *szFormat, ... ) {}
	inline void ToView ( int line, const char *szFormat, ... ) {}
	inline void ToView ( int nChannel, int line, const char *szFormat, ... ) {}
	inline void ToListView ( const char *szFormat, ... ) {}
	inline void ToPos ( float x, float y, const char *szFormat, ... ) {}
#endif // _ON_DEBUGSET


	void ToLogFile ( const char *szFormat, ... );	

	void ToTracingFile ( const char *szAccountName, const char *szFormat, ... );

	void ToHackingFile( const char *szFormat, ... );

	void ToBillionUpdateFile( const char *szFormat, ... );

	void ToFile ( const char *szFileName, const char *szFormat, ... );
	void ToFileWithTime ( const char* szFileName, const char* szFormat, ... );
	void ClearFile ( const char *szFileName );
	
	const char* GetPath ();
	std::string GetCurTime ();

	HRESULT OneTimeSceneInit ( const char *pszFullDir, bool bLogFileFinalOpen=false );
	HRESULT	InitDeviceObjects ( CD3DFontPar* pFont );
	HRESULT FinalCleanup();

	void SetLogFileFinalOpen( bool bUse );
	void SetSubjectName_ERROR( BOOL bUse );

	void FrameMove ( float fTime, float fETime );
	void Render ();


	void TempOnOff( bool bOn, const char* szFileName = NULL );
	void TempToFile( const char* szFormat, ... );

	void MsgBoxAfx( const char *szFormat, ... );
	void MsgBox( const char *szFormat, ... );
	void MsgBox( HWND hWnd, const char *szFormat, ... );
	int MsgBoxYesNo( HWND hWnd, const char *szFormat, ... );

	void SetErrorParam_Version( BOOL bMessageBox, BOOL bWriteLog, std::string strLogFileName );
	void SetErrorParam_File( BOOL bMessageBox, BOOL bWriteLog, BOOL bRemember, BOOL bClipBoard, std::string strLogFileName );
	void SetErrorParam_Code( BOOL bMessageBox, BOOL bWriteLog, std::string strLogFileName );
	void ErrorVersion( const char* szFunction, const char* szFile, DWORD dwVer );
	void ErrorVersion( const char* szFunction, DWORD dwVer );
	void ErrorFile( const char* szFunction, const char* szFile );
	void ErrorCode( const char* szFunction, const char *szErrorFormat, ... );
};

namespace CLOCKCHECK
{
	extern DWORD dwShi, dwSlo, dwEhi, dwElo;
	inline void CLOCKCHK_ST ()
	{
		__asm
		{
			rdtsc                    ;
			mov     dwShi, edx       ;
			mov     dwSlo, eax       ;      
		}
	}

	inline void CLOCKCHK_ED ( DWORD &dwHigh, DWORD &dwLow )
	{
		__asm
		{
			rdtsc                    ; 
			mov     dwElo, eax       ; 
			mov     dwEhi, edx       ; 
		}

		dwHigh = dwEhi - dwShi;
		dwLow = dwElo - dwSlo;
	}
};

#endif	//	__C_DEBUGSET__