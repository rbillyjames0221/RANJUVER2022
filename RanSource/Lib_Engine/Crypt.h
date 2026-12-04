#ifndef NEOEASYCRYPTION_TEST_
#define NEOEASYCRYPTION_TEST_

#pragma once

namespace CCrypt
{
	enum
	{
		EN = 456465,
		EN2 = 8945645,
		END = 446789789,

	};
	enum
	{
		ENTYPE_ALL,
	};
	enum
	{
		ENCRY_VER = 0x130,
		ENCRY_HEADER_SIZE = 10,
	};

	extern BOOL	bCryptRCC;
	extern BOOL	bEngineDebug;

	void Encryption(BYTE* B,int dwSize);
	void Decryption(BYTE* B,int dwSize);
	void LoadSetting( const TCHAR *szRootPath );

};

#endif
