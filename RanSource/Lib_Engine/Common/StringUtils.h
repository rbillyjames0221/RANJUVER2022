//	[String Utils],JDH (2002.12.02)
//
//	(2002.12.02) StringSeparate ().

#pragma once

#include <set>
#include <string>
#include <vector>
#include <fstream>

namespace STRUTIL
{
	void RegisterSeparator ( CString strSeparator );
	void ClearSeparator ();

	BOOL StringSeparate ( CString &Str, CStringArray &StrArray );

	inline void STRCPY ( PCHAR &szDes, const PCHAR &szSrc )
	{
		SAFE_DELETE_ARRAY(szDes);

		if( !szSrc )	return;
		size_t nStrLen = strlen(szSrc)+1;
		szDes = new char[ nStrLen ];
		StringCchCopy( szDes, nStrLen, szSrc );
	}

	BOOL ChangeExt ( const char* _szSrc, CString &strDes, const char* szDesExt );
	BOOL ChangeExt ( const char* _szSrc, const char* szSrcExt, CString &strDes, const char* szDesExt );

	VOID OutputStrCsv( std::fstream &SFile, std::string &Str );
	VOID InputStrCsv( CString &Src, std::string &Dest );

	BOOL CheckString( const CString & strChk );

	//userpanel
	bool isNumber(const char Character);
	bool isValidEmailAddress(const char * EmailAddress);


	BOOL CheckVietnamString ( const CString & strChk );
	BOOL CheckCharSunjo( const TCHAR chText );
	BOOL CheckCharMoum( const TCHAR chText );

	BOOL CheckString_Special( const CString & strChk );
	BOOL CheckString_Special2( const CString & strChk );
	BOOL CheckString_Letter( const CString & strChk );
};

class CSEPARATOR
{
protected:
	typedef std::vector<char>		SEP_STR;
	
protected:
	SEP_STR m_Separator;

protected:
	bool IsSeparator ( char cVALUE );

public:
	void Register ( char cSEP );
	void Clear ();
	bool DoSeparate ( const std::string strSource, std::vector<std::string> &strArray );
};

inline char* bool2sz ( bool bOK )
{
	return bOK?"true":"false";
}
