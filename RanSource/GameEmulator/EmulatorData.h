

#pragma once

//character Setting
struct SCHARSET
{
	int nUserLevel;
	BOOL bMaxLevel;
	BOOL bMaxStats;
	BOOL bAllSkills;
	BOOL b1BGold;
	BOOL b100KContrib;
	BOOL b100KActivity;
	BOOL b100KSkillPoints;
	BOOL bChaGenderM;
	BOOL bChaGenderF;
	std::string strCharSet;
	std::string strCharName;
	std::string strChaClass;
	int nChaClass;

	SCHARSET()
		: nUserLevel( 0 )
		, bMaxLevel( FALSE )
		, bMaxStats( FALSE )
		, bAllSkills( FALSE )
		, b1BGold( FALSE )
		, b100KContrib( FALSE )
		, b100KActivity( FALSE )
		, b100KSkillPoints ( FALSE )
		, bChaGenderM( FALSE )
		, bChaGenderF( FALSE )
		, nChaClass( 1 )
	{
		strCharSet = "class00.charset";
		strCharName = "Tyranny.Online";
		strChaClass = "CLASS";
	};

	void Assign( SCHARSET sProp )
	{
		nUserLevel	= sProp.nUserLevel;
		bMaxLevel	= sProp.bMaxLevel;
		bMaxStats	= sProp.bMaxStats;
		bAllSkills	= sProp.bAllSkills;
		b1BGold		= sProp.b1BGold;
		b100KContrib = sProp.b100KContrib;
		b100KActivity	= sProp.b100KActivity;
		b100KSkillPoints	= sProp.b100KSkillPoints;
		strCharSet	= sProp.strCharSet;
		strCharName	= sProp.strCharName;
		strChaClass = sProp.strChaClass;
		bChaGenderM = sProp.bChaGenderM;
		bChaGenderF = sProp.bChaGenderF;
		nChaClass = sProp.nChaClass;
	};
};