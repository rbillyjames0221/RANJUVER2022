#ifndef GLMONEY_H_
#define GLMONEY_H_

#if _MSC_VER > 1000
#pragma once
#endif // _MSC_VER > 1000

#include "./GLCharDefine.h"
#include "./GLItemDef.h"

#include "../../Lib_Engine/DxCommon/DxCustomTypes.h"
#include "../../Lib_Engine/DxOctree/DxLandDef.h"
#include "../../Lib_Engine/G-Logic/GLList.h"
#include "../../Lib_Engine/G-Logic/GLQuadTree.h"
#include "../../Lib_Engine/G-Logic/GLDefine.h"

struct SDROP_MONEY
{
	SNATIVEID	sMapID;	
	DWORD		dwCeID;	
	DWORD		dwGlobID;
	D3DXVECTOR3	vPos;

	LONGLONG	lnAmount;

	SDROP_MONEY () :
		dwCeID(0),
		dwGlobID(0),
		vPos(0,0,0),
		lnAmount(0)
	{
	}
};

#ifndef GLLandMan
	class GLLandMan;
	class GLLandNode;
	typedef SQUADNODE<GLLandNode>		LANDQUADNODE;
#endif //GLLandMan

#ifndef GLLandManClient
	class GLClientNode;
	class GLLandNode;
	typedef SQUADNODE<GLClientNode>		CLIENTQUADNODE;
#endif //GLLandMan


class CMoneyDrop
{
public:
	union
	{
		struct
		{
		SDROP_MONEY			sDrop;
		};

		struct
		{
		SNATIVEID			sMapID;
		DWORD				dwCeID;	
		DWORD				dwGlobID;
		D3DXVECTOR3			vPos;
		LONGLONG			lnAmount;
		};
	};

public:
	float					fAge;

	EMGROUP					emGroup;
	DWORD					dwHoldGID;

	bool					bDropMonster;

	LANDQUADNODE*			pQuadNode;
	SGLNODE<CMoneyDrop*>*	pCellList;
	SGLNODE<CMoneyDrop*>*	pGlobList;

public:
	bool IsTakeItem ( DWORD dwPartyID, DWORD dwGaeaID );
	bool IsDropOut();

	void Update ( float fElapsedTime );

public:
	CMoneyDrop(void) :
		fAge(0.0f),
		dwHoldGID(GAEAID_NULL),

		pQuadNode(NULL),
		pCellList(NULL),
		pGlobList(NULL),
		bDropMonster(FALSE)
	{
	}
};

typedef CMoneyDrop*				PMONEYDROP;

typedef CGLLIST<PMONEYDROP>		MONEYDROPLIST;
typedef SGLNODE<PMONEYDROP>		MONEYDROPNODE;

class DxSimMesh;


class CMoneyClientDrop
{
public:
	union
	{
		struct
		{
		SDROP_MONEY			sDrop;
		};

		struct
		{
		SNATIVEID			sMapID;	
		DWORD				dwCeID;	
		DWORD				dwGlobID;
		D3DXVECTOR3			vPos;
		LONGLONG			lnAmount;
		};
	};

public:
	float						fAge;
	float						fNextMsgDelay;

	D3DXMATRIX					matWld;	
	DxSimMesh*					pMoneyMesh;

	CLIENTQUADNODE*				pQuadNode;
	SGLNODE<CMoneyClientDrop*>*	pCellList;
	SGLNODE<CMoneyClientDrop*>*	pGlobList;

public:
	CMoneyClientDrop(void) :
		fAge(0.0f),
		fNextMsgDelay(0.0f),
		pMoneyMesh(NULL),

		pQuadNode(NULL),
		pCellList(NULL),
		pGlobList(NULL)
	{
	}

public:
	bool IsCollision ( const D3DXVECTOR3 &vFromPt, const D3DXVECTOR3 &vTargetPt ) const;
	bool IsCollision ( CLIPVOLUME &cv ) const;
	HRESULT RenderItem ( LPDIRECT3DDEVICEQ pd3dDevice, const D3DXMATRIX &matWld, D3DMATERIALQ* pMaterials=NULL );
};

typedef CMoneyClientDrop*			PMONEYCLIENTDROP;

typedef CGLLIST<PMONEYCLIENTDROP>	MONEYCLIENTDROPLIST;
typedef SGLNODE<PMONEYCLIENTDROP>	MONEYCLIENTDROPNODE;

#endif // GLMONEY_H_