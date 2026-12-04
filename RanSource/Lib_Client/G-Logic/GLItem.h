#ifndef GLITEM_H_
#define GLITEM_H_

#if _MSC_VER > 1000
#pragma once
#endif // _MSC_VER > 1000

#include <string>
#include <list>
#include <vector>

#include "./GLItemDef.h"
#include "./GLCharDefine.h"

#include "../../Lib_Engine/Common/ByteStream.h"
#include "../../Lib_Engine/Common/SerialFile.h"
#include "../../Lib_Engine/G-Logic/GLDefine.h"
#include "../../Lib_Engine/G-Logic/GLList.h"
#include "../../Lib_Engine/Meshs/DxSimpleMeshMan.h"
#include "../../Lib_Engine/DxOctree/DxLandDef.h"
#include "../../Lib_Engine/G-Logic/GLQuadTree.h"

#include "./GLItemBasic.h"
#include "./GLItemSuit.h"
#include "./GLItemDrug.h"
#include "./GLItemSkillBook.h"
#include "./GLItemGrinding.h"
#include "./GLItemGenerate.h"
#include "./GLItemBox.h"
#include "./GLItemRandomBox.h"
#include "./GLItemQuestion.h"
#include "./GLItemRandomOption.h"
#include "./GLItemPet.h"
#include "./GLItemVehicle.h"
#include "./GLItemPetSkin.h"
#include "./GLItemRVCard.h"


#include "./GLItemMix.h"

/*item link, Juver, 2017/07/31 */
#include "./GLItemLink.h"

//	Note : 아이템 고정 설정.
//
struct SITEM
{
	enum
	{
		VERSION = 0x0104,

		FILE_SBASIC			= 1,	// 기본아이템
		FILE_SSUIT			= 2,	// 의복
		FILE_SDRUG			= 3,	// 약품
		FILE_SSKILLBOOK		= 4,	// 스킬북
		FILE_SGRINDING		= 5,	// 연마아이템
		FILE_SGENERATE		= 6,	// 
		FILE_BOX			= 7,	// ? 선물상자
		FILE_RANDOMBOX		= 8,	// 랜덤박스
		FILE_QUESTIONITEM	= 9,	// Question Item
		FILE_RANDOMITEM		= 10,	// 랜덤아이템
		FILE_PET			= 11,	// 펫 아이템	// PetData
		FILE_VEHICLE		= 12,   // 탈 것 
		FILE_PETSKINPACK	= 13,	// 펫 스킨팩

		FILE_RVCARD			= 100,	/*rv card, Juver, 2017/11/25 */

		FILE_END_DATA		= 0xEDEDEDED,
	};

	ITEM::SITEMBASIC	sBasicOp;
	ITEM::SSUIT			sSuitOp;
	ITEM::SDRUG			sDrugOp;
	ITEM::SSKILLBOOK	sSkillBookOp;
	ITEM::SGRINDING		sGrindingOp;
	ITEM::SGENERATE		sGenerateOp;
	ITEM::SBOX			sBox;
	ITEM::SRANDOMBOX	sRandomBox;
	ITEM::SQUESTIONITEM	sQuestionItem;
	ITEM::SRANDOM_OPT	sRandomOpt;
	ITEM::SPET			sPet;	// PetData
	ITEM::SVEHICLE		sVehicle;
	ITEM::SPETSKINPACKITEM  sPetSkinPack;
	ITEM::SRVCARD		sRvCard;	/*rv card, Juver, 2017/11/25 */

	BOOL SaveFile ( CSerialFile &SFile );
	BOOL LoadFile ( basestream &SFile, bool bPastLoad );

	static VOID SaveCsvHead ( std::fstream &SFile );
	VOID SaveCsv ( std::fstream &SFile );
	VOID LoadCsv ( CStringArray &StrArray );

	SITEM ()
	{
	}

	SITEM ( const SITEM &value )
	{
		operator=(value);
	}

	SITEM& operator = ( const SITEM& rvalue );

	//	인벤 점유 사이즈가 같은 아이템인지 검사.
	bool SAME_INVENSIZE ( const SITEM& sItem ) const
	{
		return ( sBasicOp.wInvenSizeX==sItem.sBasicOp.wInvenSizeX && sBasicOp.wInvenSizeY==sItem.sBasicOp.wInvenSizeY );
	}

	bool ISINSTANCE () const
	{
		return ( sDrugOp.bInstance!=FALSE );
	}

	bool IsTIMELMT ()
	{
		return (sBasicOp.dwFlags&ITEM_TIMELMT)!=NULL && sDrugOp.tTIME_LMT!=0;
	}

	//	겹침 가능한 아이템인지 점검.
	bool ISPILE () const
	{
		return ( sDrugOp.bInstance && (sDrugOp.wPileNum>1) );
	}

	bool ISEVENTITEM () const
	{
		return (sBasicOp.dwFlags&TRADE_EVENT_SGL)!=NULL;
	}

	WORD GETAPPLYNUM () const;

	DWORD GETSELLPRICE ( WORD wTurnNum ) const
	{
		if ( ISPILE() )
		{
			WORD wAPPLYNUM = GETAPPLYNUM();
			DWORD dwPRICE = DWORD ( sBasicOp.dwSellPrice * wTurnNum / float(wAPPLYNUM) );
			return dwPRICE;
		}

		return sBasicOp.dwSellPrice;
	}

	float GetExpMultiple()				{ return sBasicOp.fExpMultiple; }

	const char* GetName ();
	const char* GetSelfBodyEffect ()	{	return sBasicOp.strSelfBodyEffect.c_str(); }
	const char* GetTargBodyEffect ()	{	return sBasicOp.strTargBodyEffect.c_str(); }
	const char* GetTargetEffect ()		{	return sBasicOp.strTargetEffect.c_str(); }

	const char* GetFieldFile ()			{	return sBasicOp.strFieldFile.c_str(); }
	const char* GetInventoryFile ()		{	return sBasicOp.strInventoryFile.c_str(); }
	const char* GetRandomOptFile ()		{	return sRandomOpt.szNAME; }

	const char* GetWearingFileR ( EMCHARINDEX emIndex )	{ return sBasicOp.strWearingFileRight[emIndex].c_str(); }
	const char* GetWearingFileL ( EMCHARINDEX emIndex )	{ return sBasicOp.strWearingFileLeft[emIndex].c_str(); }

	/*vehicle system, Juver, 2017/08/07 */
	//we need to adjust this if biketype exceed string array
	const char* GetVehicleWearingFile ( VEHICLE_SUBTYPE emType )	{ return sBasicOp.strWearingFileRight[emType].c_str(); }

	const char* GetComment ();

	// PET
	const char* GetPetWearingFile () { return sBasicOp.strPetWearingFile.c_str(); }

	/*item wrapper, Juver, 2018/01/11 */
	BOOL isWrappable();
};

enum EMITEMGEN
{
	EMGEN_DEFAULT	= 0,
	EMGEN_INIT		= 1,
	EMGEN_SHOP		= 2,
	EMGEN_NPC		= 3,
	EMGEN_QUEST		= 4,
	EMGEN_MOB		= 5,
	EMGEN_GMEDIT	= 6,
	EMGEN_OLD		= 7,
	EMGEN_BILLING	= 8,
	EMGEN_GMEDIT2   = 9,
	EMGEN_ITEMMIX	= 10,
	EMGEN_GATHERING	= 11,
	EMGEN_SYSTEM	= 12,

	EMGEN_ALL		= -1,
};

struct SITEMCUSTOM_100
{
	SNATIVEID	sNativeID;

	WORD		wReModel;
	WORD		wTurnNum;

	short		nHitRate;
	short		nAvoidRate;

	short		nDamage;
	short		nDefense;

	SRESIST_101	sResist;
};

struct SITEMCUSTOM_101
{
	SNATIVEID	sNativeID;

	WORD		wReModel;
	WORD		wTurnNum;

	short		nHitRate;
	short		nAvoidRate;

	short		nDamage;
	short		nDefense;

	SRESIST		sResist;
};

struct SITEMCUSTOM_102
{
	SNATIVEID	sNativeID;

	BYTE		cGenType;
	BYTE		cFieldID;
	DWORD		dwGenNum;

	WORD		wReModel;
	WORD		wTurnNum;

	short		nHitRate;
	short		nAvoidRate;

	short		nDamage;
	short		nDefense;

	SRESIST		sResist;
};

struct SITEMCUSTOM_103
{
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )

	BYTE		cGenType;					//	생성 타입.
	BYTE		cFieldID;					//	필드 번호.
	LONGLONG	lnGenNum;					//	생성 번호.

	BYTE		cReModelReq;				//	개조 시도 횟수.
	BYTE		cReModelSuc;				//	개조 성공 횟수.

	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )

	short		nHitRate;					//	명중율. ( +/- ) (%)
	short		nAvoidRate;					//	회피율. ( +/- ) (%)

	short		nDamage;					//	대미지. ( +/- )
	short		nDefense;					//	방어. ( +/- )

	SRESIST		sResist;					//	저항값.
};

struct SITEMCUSTOM_104
{
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.

	BYTE		cGenType;					//	생성 타입.
	BYTE		cFieldID;					//	필드 번호.
	LONGLONG	lnGenNum;					//	생성 번호.

	BYTE		cReModelReq;				//	개조 시도 횟수.
	BYTE		cReModelSuc;				//	개조 성공 횟수.

	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )

	short		nHitRate;					//	명중율. ( +/- ) (%)
	short		nAvoidRate;					//	회피율. ( +/- ) (%)

	short		nDamage;					//	대미지. ( +/- )
	short		nDefense;					//	방어. ( +/- )

	SRESIST		sResist;					//	저항값.
};

struct SITEMCUSTOM_105
{
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.

	BYTE		cGenType;					//	생성 타입.
	BYTE		cFieldID;					//	필드 번호.
	LONGLONG	lnGenNum;					//	생성 번호.

	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )

	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.

	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.
};

struct SITEMCUSTOM_106
{
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.

	BYTE		cGenType;					//	생성 타입.
	BYTE		cFieldID;					//	필드 번호.
	LONGLONG	lnGenNum;					//	생성 번호.

	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )

	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.

	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.
};

struct SITEMCUSTOM_107
{
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	BYTE		cGenType;					//	생성 타입.
	BYTE		cFieldID;					//	필드 번호.
	LONGLONG	lnGenNum;					//	생성 번호.

	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )

	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.

	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.
};

struct SITEMCUSTOM_108
{
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.
	BYTE		cFieldID;					//	필드 번호.
	LONGLONG	lnGenNum;					//	생성 번호.

	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )

	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.

	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.
};

struct SITEMCUSTOM_109
{
public:
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

public:
	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1;
	BYTE		cOptTYPE2;
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1;
	short		nOptVALUE2;
	short		nOptVALUE3;
	short		nOptVALUE4;
};

struct SITEMCUSTOM_110
{
public:
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

public:
	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1;
	BYTE		cOptTYPE2;
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1;
	short		nOptVALUE2;
	short		nOptVALUE3;
	short		nOptVALUE4;

	DWORD		dwPetID;	// 펫아디
};

struct SITEMCUSTOM_111
{
public:
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

public:
	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1;
	BYTE		cOptTYPE2;
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1;
	short		nOptVALUE2;
	short		nOptVALUE3;
	short		nOptVALUE4;

	DWORD		dwPetID;	// 펫아디
	DWORD		dwVehicleID; // 탈것아뒤(DB)
};


struct SITEMCUSTOM_QUEST_115
{
public:
	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

public:
	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1; // 공격력
	BYTE		cOptTYPE2; // 기저항
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1; // 공격력 %
	short		nOptVALUE2; // 기저항 %
	short		nOptVALUE3;
	short		nOptVALUE4;

public:
	DWORD		dwPetID;	 // 펫아디
	DWORD		dwVehicleID; // 탈것아뒤(DB)

	bool		bVietnamGainItem;	 //	베트남 탐닉 인벤 아이템( 베트남 전용 )

	DWORD		dwColor1;	 // 펫아디
	DWORD		dwColor2; // 탈것아뒤(DB)
};

struct SITEMCUSTOM_112
{
public:
	enum { VERSION = 0x0112 };

	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

public:
	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1; // 공격력
	BYTE		cOptTYPE2; // 기저항
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1; // 공격력 %
	short		nOptVALUE2; // 기저항 %
	short		nOptVALUE3;
	short		nOptVALUE4;

public:
	DWORD		dwPetID;	 // 펫아디
	DWORD		dwVehicleID; // 탈것아뒤(DB)

	bool		bVietnamGainItem;	 //	베트남 탐닉 인벤 아이템( 베트남 전용 )
};

//	Note : SITEMCUSTOM - 생성된 아이템의 정보.
//		
//		버전 변경시 "struct SINVENITEM_SAVE" 도 버전을 변경해줘야 한다.
//		아래 함수들도 버전 변경에 따라 입출력 부분을 수정해야 한다.
//					"BOOL SCHARDATA2::GETPUTONITEMS_BYBUF ()"
//					"BOOL SETPUTONITEMS_BYBUF ()"
//					"BOOL GLInventory::SETITEM_BYBUFFER ()"
//					"BOOL GLQUEST::LOAD ()" - INVENQARRAY
//					"BOOL GLQUEST_STEP::LOAD ()" - INVENQARRAY
//GLItemLink.h <- changes to SITEMCUSTOM must be applied here too

struct SITEM_LOBY;
struct SITEMCLIENT;

struct SITEMCUSTOM
{
public:
	enum { VERSION = 0x0200 };

	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.
	__time64_t	tBORNTIME;					//	시한부 아이템일 경우 유효 기간.
	__time64_t	tDISGUISE;					//	시한부 코스툼일 경우 유효 기간.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

public:
	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1; // 공격력
	BYTE		cOptTYPE2; // 기저항
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1; // 공격력 %
	short		nOptVALUE2; // 기저항 %
	short		nOptVALUE3;
	short		nOptVALUE4;

public:
	DWORD		dwPetID;	 // 펫아디
	DWORD		dwVehicleID; // 탈것아뒤(DB)

	bool		bVietnamGainItem;	 //	베트남 탐닉 인벤 아이템( 베트남 전용 )

public:
	/*item color, Juver, 2018/01/04 */
	WORD		wColor1;
	WORD		wColor2;

public:
	SITEMCUSTOM ();
	SITEMCUSTOM ( SNATIVEID	sNID );

	void ResetGrind ( EMGRINDING_TYPE emTYPE );

	bool operator == ( const SITEMCUSTOM &value );
	bool operator != ( const SITEMCUSTOM &value );

	void Assign ( const SITEMCUSTOM_100 &sOld );
	void Assign ( const SITEMCUSTOM_101 &sOld );
	void Assign ( const SITEMCUSTOM_102 &sOld );
	void Assign ( const SITEMCUSTOM_103 &sOld );
	void Assign ( const SITEMCUSTOM_104 &sOld );
	void Assign ( const SITEMCUSTOM_105 &sOld );
	void Assign ( const SITEMCUSTOM_106 &sOld );
	void Assign ( const SITEMCUSTOM_107 &sOld );
	void Assign ( const SITEMCUSTOM_108 &sOld );
	void Assign ( const SITEMCUSTOM_109 &sOld );
	void Assign ( const SITEMCUSTOM_110 &sOld );
	void Assign ( const SITEMCUSTOM_111 &sOld );
	void Assign ( const SITEMCUSTOM_112 &sOld );
	void Assign ( const SITEMCUSTOM_QUEST_115 &sOld );
	void Assign ( const SITEM_LOBY &sOldLoby );
	void Assign ( const SITEMCLIENT &sClient );

	/*item link, Juver, 2017/07/31 */
	void Assign ( const SITEMLINK &sItemLink );
	void Convert ( SITEMLINK &sItemLink );

	void SetGM_GEN ( DWORD dwUserNum )
	{		
		// 이 부분을 수정함으로서 GMCharEdit 에서 넣은 아이템의 거래/비거래 설정이 가능하다.
		// 대만 요구로 거래 제한 장치를 없앤다.
		// 2005-12-16 Jgkim
		// cGenType = EMGEN_MOB; /// 일반 몹에서 떨어진 걸로 처리하면 거래가능
		cGenType = EMGEN_GMEDIT; /// GMCharEdit 로 넣었을 경우 거래불가
		cFieldID = 0xff;
		lnGenNum = dwUserNum;
	}
	
	void SetGM_GEN2 ( DWORD dwUserNum )
	{		
		// 이 부분을 수정함으로서 GMCharEdit 에서 넣은 아이템의 거래/비거래 설정이 가능하다.
		// 대만 요구로 거래 제한 장치를 없앤다.
		// 2005-12-16 Jgkim
		// cGenType = EMGEN_MOB; /// 일반 몹에서 떨어진 걸로 처리하면 거래가능
		cGenType = EMGEN_GMEDIT2; /// GMCharEdit 로 넣었을 경우 거래불가
		cFieldID = 0xff;
		lnGenNum = dwUserNum;
	}

	//! GMCharEdit 로 생성된 아이템인지 검사한다.
	bool IsGM_GENITEM () const
	{
		return cGenType == EMGEN_GMEDIT;
	}

public:
	WORD GETGRADE_DAMAGE () const;			//	연마 등급에 따른 공격력 가산량.
	WORD GETGRADE_DEFENSE () const;			//	연마 등급에 따른 방어력 가산량.
	WORD GETGRADE_RESIST_FIRE () const;		//	연마 등급에 따른 불저항 가산량.
	WORD GETGRADE_RESIST_ICE () const;		//	연마 등급에 따른 빙저항 가산량.
	WORD GETGRADE_RESIST_ELEC () const;		//	연마 등급에 따른 전저항 가산량.
	WORD GETGRADE_RESIST_POISON () const;	//	연마 등급에 따른 독저항 가산량.
	WORD GETGRADE_RESIST_SPIRIT () const;	//	연마 등급에 따른 기저항 가산량.

	BYTE GETGRADE ( EMGRINDING_TYPE emTYPE ) const;
	BYTE GETGRADE_EFFECT () const;

public:
	BYTE grade_damage () const;
	BYTE grade_defense () const;
	BYTE grade_fire () const				{ return cRESIST_FIRE; }
	BYTE grade_ice () const					{ return cRESIST_ICE; }
	BYTE grade_elec () const				{ return cRESIST_ELEC; }
	BYTE grade_poison () const				{ return cRESIST_POISON; }
	BYTE grade_spirit () const				{ return cRESIST_SPIRIT; }

public:
	GLPADATA GETDAMAGE () const;			//	기본 대�`지 + 랜큨옵 + 연마.
	DWORD GETMaDAMAGE () const;				//	기본 마력치 + 랜큨옵 + 연마.
	short GETDEFENSE () const;				//	기본 방어력 + 랜큨옵 + 연마.
	short GETHITRATE () const;				//	기본 명중율 + 랜큨옵.
	short GETAVOIDRATE () const;			//	기본 명중율 + 랜큨옵.

	float GETAVOIDRATE_PER () const;
	float GETHITRATE_PER () const;


	WORD GETATTRANGE () const;				//	기본 공캵거리 + 랜큨옵.
	WORD GETREQ_SP () const;				//	기본 sp�?퇮 + 랜큨옵.

	WORD GETRESIST_FIRE () const;			//	기본 저항(화) + 랜큨옵.
	WORD GETRESIST_ICE () const;			//	기본 저항(빙) + 랜큨옵.
	WORD GETRESIST_ELEC () const;			//	기본 저항(전) + 랜큨옵.
	WORD GETRESIST_POISON () const;			//	기본 저항(독) + 랜큨옵.
	WORD GETRESIST_SPIRIT () const;			//	기본 저항(기) + 랜큨옵.

	int GETADDHP () const;					//	부가 옵션 hp 햛가 + 랜큨옵.
	int GETADDMP () const;					//	부가 옵션 hp 햛가 + 랜큨옵.
	int GETADDSP () const;					//	부가 옵션 hp 햛가 + 랜큨옵.
	int GETADDMA () const;					//	부가 옵션 hp 햛가 + 랜큨옵. 
	int GETADDPA () const;
	int GETADDSA () const;
	int GETADDENERGY () const;


	float GETINCHP () const;				//	특수 옵션 hp 햛가율 + 랜큨옵.
	float GETINCMP () const;				//	특수 옵션 mp 햛가율 + 랜큨옵.
	float GETINCSP () const;				//	특수 옵션 sp 햛가율 + 랜큨옵.
	float GETINCAP () const;				//	특수 옵션 ap 햛가율 + 랜큨옵.

	float GETMOVESPEED() const;				//  특수 옵션 �`동속도 햛가 + 랜큨옵
	float GETMOVESPEEDR() const;			//  특수 옵션 �`동속도 햛가율 


	WORD GET_STAT_POW () const;	
	WORD GET_STAT_VIT () const;		
	WORD GET_STAT_INT () const;		
	WORD GET_STAT_DEX () const;		
	WORD GET_STAT_STM () const;	

	int GET_HP_POTION () const;	
	int GET_MP_POTION () const;	
	int GET_SP_POTION () const;
	
public:
	GLPADATA getdamage () const;	//	대미지 + 랜덤옵 힘.
	WORD getmadamage () const;		//	마력 + 랜덤옵 마력.
	short getdefense () const;		//	방어력 + 랜덤옵 방어.

public:
	float GETOptVALUE ( EMRANDOM_OPT emOPT ) const;
	short GETOptVALUE_SHORT ( EMRANDOM_OPT emOPT ) const;

public:
	EMRANDOM_OPT GETOptTYPE1 () const	{	return (EMRANDOM_OPT)cOptTYPE1; }
	EMRANDOM_OPT GETOptTYPE2 () const	{	return (EMRANDOM_OPT)cOptTYPE2; }
	EMRANDOM_OPT GETOptTYPE3 () const	{	return (EMRANDOM_OPT)cOptTYPE3; }
	EMRANDOM_OPT GETOptTYPE4 () const	{	return (EMRANDOM_OPT)cOptTYPE4; }

	float GETOptVALUE1 () const;
	float GETOptVALUE2 () const;
	float GETOptVALUE3 () const;
	float GETOptVALUE4 () const;

	BOOL IsPerRandOpt( INT nRandOPT ) const;
	BOOL IsSetRandOpt() const;

protected:
	float GETOptVALUE ( EMRANDOM_OPT emOPT, short nVALUE ) const;
	void SETOptVALUE ( int nIndex, EMRANDOM_OPT emOPT, float fVALUE );
	void SETOptVALUEEmpty( EMRANDOM_OPT emOPT, float fVALUE );	// ITEMREBUILD_MARK
	int RESETOptVALUE( int nOpt = -1 );
	bool IsValidRESETOpt( int nIndex );

public:
	bool GENERATE_RANDOM_OPT( bool bNew = true, int nOpt = -1 );
	int GENERATE_RANDOM_OPT_SE( const SRANDOM_OPT_SET* pOptSet );

public:
	friend struct SITEMCLIENT;
	friend class GLITEMLMT;

public:
	BOOL	isExistStat( BYTE _ctype, short _cval );
};

BOOL SETPUTONITEMS_BYBUF ( SITEMCUSTOM *pPutOnItems, CByteStream &ByteStream );


struct SITEM_LOBY
{
public:
	enum { VERSION = 0x0101 };

	SNATIVEID	sNativeID;					//	고유 ID. ( 아이템 설정 최초 생성시에 부여되는 고유 ID )
	SNATIVEID	nidDISGUISE;				//	코스툼 복장 스킨.

	LONGLONG	lnGenNum;					//	생성 번호.
	WORD		wTurnNum;					//	사용가능량. ( wUsedNum )
	BYTE		cGenType;					//	생성 타입.
	BYTE		cChnID;						//	채널 번호.

	BYTE		cFieldID;					//	필드 번호.

public:
	BYTE		cDAMAGE;					//	공격력 개조 등급.
	BYTE		cDEFENSE;					//	방어력 개조 등급.
	BYTE		cRESIST_FIRE;				//	저항(화) 개조 등급.
	BYTE		cRESIST_ICE;				//	저항(빙) 개조 등급.
	BYTE		cRESIST_ELEC;				//	저항(전) 개조 등급.
	BYTE		cRESIST_POISON;				//	저항(독) 개조 등급.
	BYTE		cRESIST_SPIRIT;				//	저항(정) 개조 등급.

	//	랜덤 옵션 사용.
	BYTE		cOptTYPE1; // 공격력
	BYTE		cOptTYPE2; // 기저항
	BYTE		cOptTYPE3;
	BYTE		cOptTYPE4;

	short		nOptVALUE1; // 공격력 %
	short		nOptVALUE2; // 기저항 %
	short		nOptVALUE3;
	short		nOptVALUE4;

public:
	/*item color, Juver, 2018/01/04 */
	WORD		wColor1;
	WORD		wColor2;

public:
	SITEM_LOBY ();
	SITEM_LOBY ( SNATIVEID	sNID );

	bool operator == ( const SITEM_LOBY &value );
	bool operator != ( const SITEM_LOBY &value );

	void Assign ( const SITEMCUSTOM &sItemCustom );
};

BOOL SETPUTONITEMS_BYBUF ( SITEM_LOBY *pPutOnItems, CByteStream &ByteStream );


//	Note : 클라이언트용 간략 정보. ( 플래이어 자신 것 이외의 경우. )
//
struct SITEMCLIENT
{
	SNATIVEID	sNativeID;
	SNATIVEID	nidDISGUISE;

	BYTE		cOptTYPE1; // 이속랜덤옵션만 받아옵니다.
	short		nOptVALUE1; // 이속랜덤옵션만 받아옵니다.

	BYTE		cGRADE;
	WORD		wTurnNum;

public:
	/*item color, Juver, 2018/01/04 */
	WORD		wColor1;
	WORD		wColor2;

	SITEMCLIENT () 
		: sNativeID(false)
		, nidDISGUISE(false)
		, cGRADE(0)
		, wTurnNum(0)
		, cOptTYPE1(0) 
		, nOptVALUE1(0) 

		/*item color, Juver, 2018/01/04 */
		, wColor1(ITEMCOLOR_WHITE)
		, wColor2(ITEMCOLOR_WHITE)
	{
	}

	SITEMCLIENT ( const SNATIVEID &sNID ) 
		: sNativeID(sNID)
		, nidDISGUISE(false)
		, cGRADE(0)
		, wTurnNum(0)
		, cOptTYPE1(0) 
		, nOptVALUE1(0) 

		/*item color, Juver, 2018/01/04 */
		, wColor1(ITEMCOLOR_WHITE)
		, wColor2(ITEMCOLOR_WHITE)
	{
	}


	SITEMCLIENT& Assign ( const SITEMCUSTOM &Input )
	{
		sNativeID = Input.sNativeID;
		nidDISGUISE = Input.nidDISGUISE;
		wTurnNum = Input.wTurnNum;
		cGRADE = Input.grade_damage()>Input.grade_defense() ? Input.grade_damage() : Input.grade_defense();

		nOptVALUE1 = Input.GETOptVALUE_SHORT( EMR_OPT_MOVE_SPEED );		
		if ( nOptVALUE1 != 0 ) cOptTYPE1 = (BYTE) EMR_OPT_MOVE_SPEED;
		
		/*item color, Juver, 2018/01/04 */
		wColor1 = Input.wColor1;
		wColor2 = Input.wColor2;

		return *this;
	}

	EMRANDOM_OPT GETOptTYPE1 () const	{	return (EMRANDOM_OPT)cOptTYPE1; }

	BYTE GETGRADE () const		{ return cGRADE; }
	BYTE GETGRADE_EFFECT () const;
};

//	Note : 아이템이 필드에 떨어졌을 때의 정보.
//
struct SDROP_ITEM
{
	SITEMCUSTOM	sItemCustom;			//	아이템 대이터.

	SNATIVEID	sMapID;					//	맵 ID.
	DWORD		dwCeID;					//	셀 ID.
	DWORD		dwGlobID;				//	생성 메모리 인덱스용.
	D3DXVECTOR3	vPos;					//	맵 위치.

	SDROP_ITEM ()
		: dwCeID(0)
		, dwGlobID(0)
		, vPos(0,0,0)
	{
	}
};

struct SDROP_CLIENT_ITEM
{
	SITEMCLIENT	sItemClient;

	DWORD		dwGlobID;				//	생성 메모리 인덱스용.
	D3DXVECTOR3	vPos;					//	맵 위치.

	float		fAge;

	SDROP_CLIENT_ITEM ()
		: dwGlobID(0)
		, vPos(0,0,0)
		, fAge(0)
	{
	}

	SDROP_CLIENT_ITEM& Assign ( SDROP_ITEM &Input )
	{
		sItemClient.Assign ( Input.sItemCustom );

		dwGlobID = Input.dwGlobID;
		vPos = Input.vPos;

		return *this;
	}
};

#ifndef GLLandMan
class GLLandMan;
class GLLandNode;
typedef SQUADNODE<GLLandNode> LANDQUADNODE;
#endif //GLLandMan

#ifndef GLLandManClient
class GLClientNode;
class GLLandNode;
typedef SQUADNODE<GLClientNode>		CLIENTQUADNODE;
#endif //GLLandMan

//	Note : Server 용 ItemDrop 관리 클래스.
//
class CItemDrop
{
public:
	union
	{
		struct
		{
			SDROP_ITEM			sDrop;			//	드롭 정보.
		};

		struct
		{
			SITEMCUSTOM			sItemCustom;	//	아이템 대이터.

			SNATIVEID			sMapID;			//	맵 ID.
			DWORD				dwCeID;			//	셀 ID.
			DWORD				dwGlobID;		//	생성 메모리 인덱스용.
			D3DXVECTOR3			vPos;			//	맵 위치.
		};
	};

public:
	float					fAge;			//	경과 시간.

	EMGROUP					emGroup;		//	임시 소유권자 단위.
	DWORD					dwHoldGID;		//	임시 소유권자.

	LANDQUADNODE*			pQuadNode;		//	쿼드 트리 노드.
	SGLNODE<CItemDrop*>*	pCellList;		//	셀 리스트 노드.
	SGLNODE<CItemDrop*>*	pGlobList;		//	전역 리스트 노드.

	BOOL					bMobGen;

public:
	bool IsTakeItem ( DWORD dwPartyID, DWORD dwGaeaID );
	bool IsDropOut();

	void Update ( float fElapsedTime );

public:
	CItemDrop(void)
		: fAge(0.0f)
		
		, emGroup(EMGROUP_ONE)
		, dwHoldGID(GAEAID_NULL)
		
		, pQuadNode(NULL)
		, pCellList(NULL)
		, pGlobList(NULL)
		, bMobGen(FALSE)
	  {
	  }
};

typedef CItemDrop* PITEMDROP;

typedef CGLLIST<PITEMDROP>	ITEMDROPLIST;
typedef SGLNODE<PITEMDROP>	ITEMDROPNODE;


//	Note : Client 용 ItemDrop 관리 클래스.
//
class DxSimMesh;
struct CLIPVOLUME;
class CItemClientDrop
{
public:
	union
	{
		struct
		{
			SDROP_CLIENT_ITEM	sDrop;			//	드롭 정보.
		};

		struct
		{
			SITEMCLIENT			sItemClient;	//	아이템 대이터.

			SNATIVEID			sMapID;			//	맵 ID.
			DWORD				dwCeID;			//	셀 ID.
			DWORD				dwGlobID;		//	생성 메모리 인덱스용.
			D3DXVECTOR3			vPos;			//	맵 위치.
		};
	};

public:
	float						fAge;			//	경과 시간.
	float						fNextMsgDelay;	//	이미 주을려고 메시지 보냇을 경우 다음으로 시도가능시간 설정.

	D3DXMATRIX					matWld;			//	아이탬 위치.
	D3DXVECTOR3					vMax;
	D3DXVECTOR3					vMin;

	DxSimMesh*					pSimMesh;

	CLIENTQUADNODE*				pQuadNode;		//	쿼드 트리 노드.
	SGLNODE<CItemClientDrop*>*	pCellList;		//	셀 리스트 노드.
	SGLNODE<CItemClientDrop*>*	pGlobList;		//	전역 리스트 노드.

public:
	CItemClientDrop (void)
		: fAge(0.0f)
		, fNextMsgDelay(0.0f)
		
		, vMax(0,0,0)
		, vMin(0,0,0)
		
		, pSimMesh(NULL)
		
		, pQuadNode(NULL)
		, pCellList(NULL)
		, pGlobList(NULL)
	  {
	  }

	  bool IsCollision ( const D3DXVECTOR3 &vFromPt, const D3DXVECTOR3 &vTargetPt ) const;
	  bool IsCollision ( CLIPVOLUME &cv ) const;
	  HRESULT RenderItem ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matWld, D3DMATERIALQ* pMaterials=NULL );
};

typedef CItemClientDrop*			PITEMCLIENTDROP;

typedef CGLLIST<PITEMCLIENTDROP>	ITEMCLIENTDROPLIST;
typedef SGLNODE<PITEMCLIENTDROP>	ITEMCLIENTDROPNODE;


//	Note : 각종 아이템 정보 관리, 리스트 관리 클래스.
//
enum EMITEMMAN
{
	ITEMMAN_EDITOR		= 0x0001,
	ITEMID_NOTFOUND		= 0xFFFF
};


//	Note : 인벤토리에 아이템을 넣을때 저장되는 구조체.
//
struct SINVENITEM_SAVE_100
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_100	sItemCustom;
};

struct SINVENITEM_SAVE_101
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_101	sItemCustom;
};

struct SINVENITEM_SAVE_102
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_102	sItemCustom;
};

struct SINVENITEM_SAVE_103
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_103	sItemCustom;
};

struct SINVENITEM_SAVE_104
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_104	sItemCustom;
};

struct SINVENITEM_SAVE_105
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_105	sItemCustom;
};

struct SINVENITEM_SAVE_106
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_106	sItemCustom;
};

struct SINVENITEM_SAVE_107
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_107	sItemCustom;
};

struct SINVENITEM_SAVE_108
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_108	sItemCustom;
};

struct SINVENITEM_SAVE_109
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_109	sItemCustom;
};

struct SINVENITEM_SAVE_110
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_110	sItemCustom;
};

struct SINVENITEM_SAVE_111
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_111	sItemCustom;
};

struct SINVENITEM_SAVE_112
{
	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM_112	sItemCustom;
};

struct SINVENITEM_SAVE
{
	enum { VERSION = 0x0200 };

	WORD		wPosX;
	WORD		wPosY;

	SITEMCUSTOM	sItemCustom;

	SINVENITEM_SAVE ()
		: wPosX(0)
		, wPosY(0)
	{
	}

	void Assign ( const SINVENITEM_SAVE_100 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_101 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_102 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_103 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_104 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_105 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_106 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_107 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_108 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_109 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_110 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_111 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}

	void Assign ( const SINVENITEM_SAVE_112 &sOld )
	{
		wPosX = sOld.wPosX;
		wPosY = sOld.wPosY;

		sItemCustom.Assign ( sOld.sItemCustom );
	}
};

//	Note : 아이템을 인벤토리에 넣을때 쓰는 구조.
//
struct SINVENITEM
{
	union
	{
		struct
		{
			SINVENITEM_SAVE		sSaveData;
		};

		struct
		{
			WORD				wPosX;
			WORD				wPosY;

			SITEMCUSTOM			sItemCustom;
		};
	};

	WORD					wBackX;
	WORD					wBackY;

	SINVENITEM () 
		: wBackX(0)
		, wBackY(0)
	{
	}

	SINVENITEM ( WORD _wPosX, WORD _wPosY ) 
		: wBackX( _wPosX )
		, wBackY( _wPosY )
	{
	}

	bool operator== ( SINVENITEM &value )
	{
		return ( wPosX==value.wPosX&&wPosY==value.wPosY&&sItemCustom==value.sItemCustom);
	}

	bool operator!= ( SINVENITEM &value )
	{
		return ( !operator==(value) );
	}
};

struct SINVEN_POS	// ITEMREBUILD_MARK
{
	WORD	wPosX, wPosY;	// 인벤토리에서의 위치

	SINVEN_POS()
		: wPosX( USHRT_MAX )
		, wPosY( USHRT_MAX )
	{
	}
	SINVEN_POS( WORD _wposx, WORD _wposy )
		: wPosX( _wposx )
		, wPosY( _wposy )
	{
	}
	VOID SET( WORD _wposx, WORD _wposy )
	{
		wPosX = _wposx;
		wPosY = _wposy;
	}
	BOOL VALID()
	{
		return (BOOL)( wPosX != USHRT_MAX && wPosY != USHRT_MAX );
	}
	VOID RESET()
	{
		wPosX = USHRT_MAX;
		wPosY = USHRT_MAX;
	}
};

/*item preview, Juver, 2017/07/27 */
enum EMITEM_PREVIEW_SLOT
{ 
	EMITEM_PREVIEW_SLOT_HEAD	= 0, 
	EMITEM_PREVIEW_SLOT_UPPER	= 1, 
	EMITEM_PREVIEW_SLOT_LOWER	= 2, 
	EMITEM_PREVIEW_SLOT_HAND	= 3, 
	EMITEM_PREVIEW_SLOT_FOOT	= 4, 
	EMITEM_PREVIEW_SLOT_WEAPON	= 5, 
	EMITEM_PREVIEW_SLOT_TOTAL	= 6, 
};

/*item preview, Juver, 2017/07/27 */
struct SITEM_PREVIEW_DATA
{
	WORD wFace;
	WORD wHair;
	WORD wHairColor;
	SITEMCUSTOM sPutOn[EMITEM_PREVIEW_SLOT_TOTAL];

	SITEM_PREVIEW_DATA()
		: wFace( 0 )
		, wHair ( 0 )
		, wHairColor ( 0 )
	{
	}
};

struct SITEMSEALDATA
{
	int				nOption;
	EMRANDOM_OPT	emOpt;
	//float			fDataValue;
	short			cDataValue;

	SITEMSEALDATA()
		: nOption( -1 )
		, emOpt( EMR_OPT_NULL )
		//, fDataValue( 0.0f )
		, cDataValue(0)
	{
	}

	void RESET()
	{
		nOption = -1;
		emOpt = EMR_OPT_NULL;
		//fDataValue = 0.0f;
		cDataValue = 0;
	}
};
#endif // GLITEM_H_
