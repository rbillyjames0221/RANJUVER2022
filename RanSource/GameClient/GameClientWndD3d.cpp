#include "stdafx.h"

#include "SubPath.h"
#include "Dxviewport.h"
#include "dxincommand.h"
#include "DxInputDevice.h"
#include "DxEffectMan.h"

#include "DxSurfaceTex.h"
#include "DxGlowMan.h"
#include "DxPostProcess.h"

#include "GLPeriod.h"
#include "DxResponseMan.h"
#include "DxGlobalStage.h"
#include "s_NetClient.h"
#include "DxShadowMap.h"
#include "dxparamset.h"
#include "RANPARAM.h"
#include "DxGlobalStage.h"
#include "GLGaeaClient.h"
#include "NsSMeshSceneGraph.h"

#include "GameClient.h"
#include "GameClientWnd.h"

#include "D3DFont.h"
#include "BlockProg.h"

#include "CommonWeb.h"
#include "DxMeshTexMan.h"

#include "LoadingThread.h"
#include "InnerInterface.h"
#include "WaitServerDialogue.h"
#include "GameTextControl.h"

#include "DxFontMan.h"
#include "Cursor.h"

#include "DxSoundMan.h"
#include "BgmSound.h"

//
#include "accctrl.h"
#include "aclapi.h"
#include "StdAfx.h"
#include <tlhelp32.h>
#include <windows.h>
#include <stdlib.h>
#include <shellapi.h>
#include <stdio.h>
#include <time.h>
#include "shlwapi.h"

//
///////// antihack start /////////
#pragma warning (disable : 4018 )


#ifdef _DEBUG
#define new DEBUG_NEW
#endif

#include <windows.h>

HANDLE MAINTHREADACTIVE = 0;
BOOL bSpdHackMsgSent(FALSE);

void CheatDetected(CString Msg){
	DxGlobalStage::GetInstance().CloseGame( Msg );
}

bool IsAddressHooked(unsigned long address)
{
	BYTE* offsetValue = (BYTE*)address;
	return (*offsetValue == 0xE8 || *offsetValue == 0xE9 || *offsetValue == 0x7E || *offsetValue == 0x74 || *offsetValue == 0xFF);
}

void MainThreadACH()
{
	char orig[5] = "";
	char tocheck[5] = "";
	CString ErrorMsg = "";
	DWORD dwOld;
	// WIN Speedhack
	char *tGTa = NULL;
	while(!GetModuleHandle("WINMM.dll"))
	{
		Sleep(100);
	}

	HMODULE hMod = GetModuleHandle("WINMM.dll");
	GetProcAddress(hMod, "timeGetTime");  
	__asm mov tGTa, eax;
	memcpy(orig, tGTa, 5);

	// Cheat Engine
	SetThreadPriority(GetCurrentThread(), THREAD_PRIORITY_LOWEST);
	SetThreadPriority(GetCurrentThread(), 0x00010000);

	DWORD getTickCount = (DWORD)GetProcAddress(GetModuleHandleA("kernel32.dll"), "GetTickCount");
	DWORD queryPerformanceCounter = (DWORD)GetProcAddress(GetModuleHandleA("kernel32.dll"), "QueryPerformanceCounter");

	while(true)
	{

		VirtualProtect(tGTa, 5, PAGE_EXECUTE_READWRITE, &dwOld);
		memcpy(tocheck, tGTa, 5);
		VirtualProtect(tGTa, 5, dwOld, &dwOld);

		if ( IsAddressHooked(getTickCount) || IsAddressHooked(queryPerformanceCounter) || GetModuleHandleA ("SpeedHack.dll") != NULL || GetModuleHandleA ("MyHookDll.dll") != NULL )
		{
			if( GLGaeaClient::GetInstance().GetCharacter()->m_wLevel >= 130 )
			{
				if(!bSpdHackMsgSent){
					SNET_SPEEDHACK_DETECTED NetMsg;
					NETSEND ( (NET_MSG_GENERIC*)&NetMsg );
					bSpdHackMsgSent = TRUE;
				}
			}
		}

		Sleep (5000);
	}
}


extern HWND g_hWnd;
HANDLE hDumpDetector = NULL;
//HANDLE hDmkProtect = NULL;
HANDLE hTitleDetector = NULL;
HANDLE hTerminator = NULL;
HANDLE hClasseDetector = NULL;
typedef std::queue<UINT> UINT_QUEUE;
UINT_QUEUE g_AuthMsgBuffer;

void killProcessByName(const char *filename)
{
	HANDLE hSnapShot = CreateToolhelp32Snapshot(TH32CS_SNAPALL, NULL);
	PROCESSENTRY32 pEntry;
	pEntry.dwSize = sizeof (pEntry);
	BOOL hRes = Process32First(hSnapShot, &pEntry);
	while (hRes)
	{
		if (strcmp(pEntry.szExeFile, filename) == 0)
		{
			HANDLE hProcess = OpenProcess(PROCESS_TERMINATE, 0,
				(DWORD) pEntry.th32ProcessID);
			if (hProcess != NULL)
			{
				TerminateProcess(hProcess, 9);
				CloseHandle(hProcess);
			}
		}
		hRes = Process32Next(hSnapShot, &pEntry);
	}
	CloseHandle(hSnapShot);
}
bool TitleWindow(LPCSTR WindowTitle){
	HWND WinTitle = FindWindowA(NULL,WindowTitle);
	if( WinTitle > 0){
		DxGlobalStage::GetInstance().CloseGame();
	}
	return true;
}
bool ClasseWindow(LPCSTR WindowClasse){
	HWND WinClasse = FindWindowExA(NULL,NULL,WindowClasse,NULL);
	if( WinClasse > 0){
		DxGlobalStage::GetInstance().CloseGame();
	}

	return true;
}
void TerminatorCheckWindow()
{
	killProcessByName("RzSynapse.exe");
	killProcessByName("cheat engine.exe");
	killProcessByName("wpepro.exe");
	killProcessByName("cheatengine-i386.exe");
	killProcessByName("cheatengine-x86_64.exe");
	killProcessByName("qmacro.exe");
	killProcessByName("CCProxy.exe");
	killProcessByName("Proxifier.exe");
	killProcessByName("Pingzapper.exe");
	killProcessByName("healran.exe");
	 killProcessByName("RzSynapse.exe");
    killProcessByName("cheat engine.exe");
    killProcessByName("wpepro.exe");
    killProcessByName("cheatengine-i386.exe");
	killProcessByName("ProjectRan.exe");
	killProcessByName("Project Ran.exe");
	killProcessByName("PacketEditor.exe");
	killProcessByName("ProcessHacker.exe");
	killProcessByName("autopots.exe"); 
	killProcessByName("AGCuncheat.exe"); 
	killProcessByName("qweqweqwe.exe"); 
	killProcessByName("AGCuncheat1.exe"); 
	killProcessByName("Packet Editor.exe");
	killProcessByName("Process Hacker.exe");
	killProcessByName("AutoSuspender.exe");
	killProcessByName("cmmLkc_suspend v2.exe");
	killProcessByName("Auto Suspender.exe");
	killProcessByName("cmd.exe");
    killProcessByName("cheatengine-x86_64.exe");
    killProcessByName("qmacro.exe");
    killProcessByName("healran.exe");
	killProcessByName("xxxxx xxxxxx.exe");
	killProcessByName("uce!.exe");
	killProcessByName(">>>> Keneki <<<<.exe");
	killProcessByName("Cheat Engine 6.8.2.exe");

    
    killProcessByName("Application.exe");
    killProcessByName("Kamay.exe");
    killProcessByName("Magic.exe");
    killProcessByName("noob.exe");
	killProcessByName("Cheat Engine.exe");
	killProcessByName("wpepro.exe");
	killProcessByName("WPE PRO.exe");
	killProcessByName("Ultimate_Process_Killer1.1.exe");
	killProcessByName("sandboxie.exe");
	killProcessByName("rPE.exe");
	killProcessByName("ollydbg.exe");
	killProcessByName("ollydbg64.exe");
	killProcessByName("210 AP.exe");
	killProcessByName("auto pots.exe");
	killProcessByName("QWE.exe");
	killProcessByName("Ran_Online.exe");
	killProcessByName("QWE (2).exe");
	killProcessByName("procexp.exe");
	killProcessByName("procexp64.exe");
	killProcessByName("UndetectedKnupV2.exe");
	killProcessByName("_ZackEngine 6.7- 64bit.exe");
	killProcessByName("_ZackEngine 6.7-64bit.exe");
	killProcessByName("WPE ULTRA.exe");
	killProcessByName("WPEULTRA.exe");
	killProcessByName("wpeultra.exe");
	killProcessByName("cheat engine.exe");
	killProcessByName("cheatengine-i386.exe");
	killProcessByName("cheatengine-x86_64.exe");
	killProcessByName("qmacro.exe");
	killProcessByName("Knup V.2 Engine.exe");
	killProcessByName("qweqweqwe.exe");
	killProcessByName("asdasdasd.exe");
	killProcessByName("qweqwe.exe");
	killProcessByName("olaf_007.exe");
	killProcessByName("PZService.exe");
	killProcessByName("healran.exe");
	killProcessByName("SandboxieDcomLaunch.exe");
	killProcessByName("SandboxieRpcSs.exe");
	killProcessByName("SbieCtrl.exe");
	killProcessByName("SbieSvc.exe");
	killProcessByName("SbieSvc.exe");
	killProcessByName("Window-Title-Changer.exe");
	killProcessByName("processhacker.exe");
	killProcessByName("AutoKamay.exe");
	//killProcessByName("Pingzapper.exe");
	killProcessByName("am803.exe");
	killProcessByName("am801.exe");
	killProcessByName("am802.exe");
	killProcessByName("am804.exe");
	killProcessByName("am805.exe");
	killProcessByName("am800.exe");
	killProcessByName("am700.exe");
	killProcessByName("am709.exe");
	killProcessByName("am708.exe");
	killProcessByName("AP.exe");
	killProcessByName("uce by mirakol-.exe ");
	killProcessByName("MirakoL GaminG.exe");
	killProcessByName("ProPresser.exe");
	killProcessByName("_ZackEngine 6.7- 64bit.exe");
	killProcessByName("????????? X.exe");
	killProcessByName("_ZackEngine*");
	killProcessByName("CE-32BIT.exe");
	killProcessByName("ap.exe");
	killProcessByName("STATION AUTOPOTS.exe");
	killProcessByName("STATIONRAN AUTOPOTS.exe");
	killProcessByName("Station Autopots.exe");
	killProcessByName("Stationran Autopots.exe");
	killProcessByName("Station Autopots.exe");
	killProcessByName("StationRan Autopots.exe");
	killProcessByName("station autopots.exe");
	killProcessByName("stationran autopots.exe");
	killProcessByName("AUTOPOTS STATION.exe");
	killProcessByName("autopots station.exe");
	killProcessByName("Potion Delay.exe");
	killProcessByName("ExSyringe.exe");
	killProcessByName("ExSyminge.exe");
	killProcessByName("ExSyninge.exe");
	killProcessByName("Select Ex.exe");
	killProcessByName("Ex.exe");
	killProcessByName("Console Trainer.exe");
	killProcessByName("monster-team.exe");
	killProcessByName("PSsix Auto Click.exe");
	killProcessByName("monster.exe");
    killProcessByName("cheatengine  -x86_64.exe");
	killProcessByName("autopots.exe");
	killProcessByName("AGCuncheat.exe");
	killProcessByName("PacketEditor.exe");
	killProcessByName("xampp-control.exe");
	killProcessByName("xampp.exe");
	killProcessByName("PSsixMS.exe");
	killProcessByName("RPSHack.exe");
	killProcessByName("cheatengine.exe");
	killProcessByName("qweqweqwe.exe");
	killProcessByName("AGCuncheat1.exe");
	killProcessByName("AGCuncheat2.exe");
	killProcessByName("AGCuncheat3.exe"); 
	killProcessByName("CC_Engine_x64.exe"); 	
	killProcessByName("CC_Engine_x32.exe"); 
	killProcessByName("cc_engine_x64.exe"); 	
	killProcessByName("cc_engine_x32.exe"); 
	killProcessByName("agcuncheat.exe");
	killProcessByName("Calculator.exe");
	killProcessByName("calculator.exe");
	killProcessByName("cmd.exe");
	killProcessByName("perfmon.exe");
	killProcessByName("cmd.exe");
	killProcessByName("พี่น่ารัก222.exe");
	killProcessByName("Chaos.exe");
	killProcessByName("V999.exe");
	killProcessByName("ตัวเปิดโปรแกรมก่อนเข้าเกมส์.exe");
	killProcessByName("Currports.exe");
	killProcessByName("Banana.exe");
	killProcessByName("cmmLkc_suspend v2.exe");
	killProcessByName("Auto suspindir v9.9 beta.exe");
	killProcessByName("Gz Engine.exe");	
	killProcessByName("ArtMoney SE.exe");	
	killProcessByName("Auto-z.exe");	
	killProcessByName("ArtMoney.exe");
	killProcessByName("processhacker.exe");
	killProcessByName("SandboxieRpcSs.exe");
	killProcessByName("SandboxieDcomLanunch.exe");	
	killProcessByName("healran.exe");	
	killProcessByName("PZservice.exe");	
	killProcessByName("olaf_007.exe");
	killProcessByName("qweqwe.exe");
	killProcessByName("asdasdasd.exe");	
	killProcessByName("qweqweqwe.exe");	
	killProcessByName("Knup V.2 Engine.exe");
	killProcessByName("CCproxy.exe");
	killProcessByName("qmarcro.exe");
	killProcessByName("cheatengine-x86_64.exe");
	killProcessByName("cheatengine-i386.exe");
	killProcessByName("wpeultra.exe");
	killProcessByName("WPEULTRA.exe");	
	killProcessByName("WPE ULREA.exe");	
	killProcessByName("WPE PRO.exe");	
	killProcessByName("wpepro.exe");	
	killProcessByName("Cheat Engine.exe");	
	killProcessByName("RzSynapse.exe");	
	killProcessByName("LivePort(64-bit).exe");
	killProcessByName("LivePort(32-bit).exe");
	killProcessByName("Zenmap.exe");
	killProcessByName("nmap.exe");
	killProcessByName("perl.exe");
	killProcessByName("ddos.exe");
	killProcessByName("TCP Flood.exe");
	killProcessByName("TCPFlood.exe");
	killProcessByName("Break Security DoSer.exe");
	killProcessByName("BreakSecurityDoSer.exe");
	killProcessByName("XAMPP Control Panel V.3.1.0 3.1.0");
	killProcessByName("Command Prompt.exe");
	killProcessByName("CommandPrompt.exe");
	killProcessByName("Command.exe");
	killProcessByName("Shooter.exe");
	killProcessByName("sv05@Icy03:~.exe");
	killProcessByName("PuTTy.exe");
	killProcessByName("PuTTy.lnk");
	killProcessByName("CE.exe");
	killProcessByName("Ce.exe");
	killProcessByName("ce.exe");
	killProcessByName("tutorial-x86_64.exe");
	killProcessByName("Tutorial-x86_64.exe");
	killProcessByName("trainer.exe");
	killProcessByName("cheatengine-1386.exe");
	killProcessByName("tengine-i386.exe");
	killProcessByName("COMSPEC.cmd.exe");
	killProcessByName("927CH-32.dll");
	killProcessByName("lua53-64.dll");
	killProcessByName("tutorial -x86_64.exe");
	killProcessByName("Tutorial -x86_64.exe");
	killProcessByName("cheatengine -1386.exe");
	killProcessByName("tengine -i386.exe");
	killProcessByName("savesession.lua");
	killProcessByName("lfs.dll");
	killProcessByName("monoscript.lua");
	killProcessByName("MonoDataCollector64.dll");
	killProcessByName("MonoDataCollector32.dll");
	killProcessByName("DotNetDataCollector64.exe");
	killProcessByName("DotNetDataCollector32.exe");
	killProcessByName("libceserver-extension.so");
	killProcessByName("MonoDataCollector32.dll");
}
void TitleCheckWindow(){

	TitleWindow("Process Hacker");
	TitleWindow("Process Lasso");
	TitleWindow("ProPresser 3.2");
	TitleWindow("Sandboxie Control");	
	TitleWindow("ProcessHacker");
	TitleWindow("ProcessHacker2");
	TitleWindow("Process Hacker 2");
	TitleWindow("Cheat Engine 5.0");
	TitleWindow("Cheat Engine 5.1");
	TitleWindow("Cheat Engine 5.1.1");
	TitleWindow("Cheat Engine 5.2");
	TitleWindow("Cheat Engine 5.3");
	TitleWindow("Cheat Engine 5.4");
	TitleWindow("Cheat Engine 5.5");
	TitleWindow("Cheat Engine 5.6");
	TitleWindow("Cheat Engine 5.6.1");
	TitleWindow("Cheat Engine 6.0");
	TitleWindow("Cheat Engine 6.1");
	TitleWindow("Cheat Engine 6.2");
	TitleWindow("Cheat Engine 6.3");
	TitleWindow("Cheat Engine 6.4");
	TitleWindow("Cheat Engine 6.5");
	TitleWindow("Cheat Engine 6.5.1");
	TitleWindow("Cheat Engine 6.6");
	TitleWindow("Cheat Engine 6.7");
	TitleWindow("Cheat Engine 6.8");
	TitleWindow("Cheat Engine 6.9");
	TitleWindow("Cheat Engine 6.10");
	TitleWindow("Cheat Engine 7.2");
	TitleWindow("Cheat Engine 7.1");
	TitleWindow("Cheat Engine 7.0");
	TitleWindow("Cheat Engine 7.4");
	TitleWindow("Cheat Engine 7.5");
	TitleWindow("Cheat Engine");
	
	TitleWindow("Olly Debugger");
	TitleWindow("Process Explorer 11.33");
	TitleWindow("Process Explorer");
	TitleWindow("The following opcodes accessed the selected address");
	TitleWindow("olaf_007");
	TitleWindow("Packet Editor");
	TitleWindow("WPE PRO");
	TitleWindow("WPE PRO - MiniA.exe");
	TitleWindow("WPEPRO");
	TitleWindow("WPEPRO1");
	TitleWindow("PacketEditor");
	TitleWindow("WPePro 0.9a");
	TitleWindow("WPePro 1.3");
	TitleWindow("WPE ULTRA");
	TitleWindow("Cheat Engine settings");
	TitleWindow("WPEULTRA");
	TitleWindow("Process List");
	TitleWindow("Memory Viewer");
	TitleWindow("Advanced Options");
	TitleWindow("Add address");
	TitleWindow("Goto Address");
	TitleWindow("MirakoL GaminG.exe");
	TitleWindow("AutoKamay.exe");
	TitleWindow("Hotkey_2 (1).exe");
	TitleWindow("uce by mirakol-.exe");
	TitleWindow("ProPresser.exe");
	TitleWindow("MirakoL GaminG");
	TitleWindow("_ZackEngine*");
	TitleWindow("Cheat Engine single-line assembler");


	//TitleWindow("Save file as");

	TitleWindow("Send a Packet");
	TitleWindow("Send Setting");
	TitleWindow("Window Title Changer by MurGee.com");
	TitleWindow("Open existing file");

	//TitleWindow("Save As");

	TitleWindow("Select target program");

	//TitleWindow("Open");
	//TitleWindow("Find");

	TitleWindow("Filter Edit");
	TitleWindow("OllyDbg");
	TitleWindow("Quick Memory Editor - Registered");
	TitleWindow("Quick Memory Editor - Unregistered");
	TitleWindow("Project Ran");
	TitleWindow("WPE PRO 0 Delay");
	TitleWindow("Echo Mirage");
	TitleWindow("ZACK-AP");
	TitleWindow("Autoheal");
	//TitleWindow("Pingzapper Client");
	//TitleWindow("pingzapper client");
	TitleWindow("Art*Mo*ney");
	TitleWindow("Art*Mo*ney ");
	TitleWindow("art*mo*ney");
	TitleWindow("art*mO*ney");
	TitleWindow("art*m0*ney");
	TitleWindow("ART*MO*NEY");
	TitleWindow("Xavision");
	TitleWindow("444showzin (Knup2)");
	TitleWindow("Knup V.2 By: -Show");
	TitleWindow("Sandboxie");
	TitleWindow("Sandboxie Control");
	TitleWindow("Sandboxie DefaultBox");
	TitleWindow("Sandboxie Settings - DefaultBox");
	TitleWindow("Sandboxie Settings");
	TitleWindow("Check Cashed v5 | By Louka");
	TitleWindow("................");
	TitleWindow("...............");
	TitleWindow("..............");
	TitleWindow(".............");
	TitleWindow("............");
	TitleWindow("...........");
	TitleWindow("..........");
	TitleWindow(".........");
	TitleWindow("........");
	TitleWindow(".......");
	TitleWindow(".....");
	TitleWindow("...");
	TitleWindow("..");
	TitleWindow("AUTOPOTS STATION");
	TitleWindow("STATION AUTOPOTS");
	TitleWindow("STATIONRAN AUTOPOTS");
	TitleWindow("AUTOPOTS STATIONRAN");
	TitleWindow("AUTOPOTSSTATION");
	TitleWindow("STATIONRANAUTOPOTS");
	TitleWindow("RANAUTOPOTS");
	TitleWindow("STATIONAUTOPOTS");
	TitleWindow("STATIONRANAUTOPOTS");
	TitleWindow("AUTOPOTSSTATIONRAN");
	TitleWindow("AUTOPOTSSTATION");
	TitleWindow("RANSTATIONAUTOPOTS");
	TitleWindow("AUTOHEAL");
	TitleWindow("qwerty");
	TitleWindow("qwe");
	TitleWindow("asdasdad");
	TitleWindow("asd");
	TitleWindow("qwer");
	TitleWindow("qweasd");
	TitleWindow("asdqwe");
	TitleWindow("qwerasd");
	TitleWindow("Cheat Engine 6.8.2");
	TitleWindow("xxxxx xxxxxx");
	TitleWindow(">>>> Keneki <<<<");
	TitleWindow("Auto Suspender v0.1 beta");
	TitleWindow("Process List");
	TitleWindow("Memory Viewer");	
	TitleWindow("Change Value");	
	TitleWindow("AGCuncheat");	
	TitleWindow("Command Prompt");
	TitleWindow("Resource Monitor");
	TitleWindow("Chaos Processs");
	TitleWindow("Gz Engine");
	TitleWindow("V999");
	TitleWindow("พี่น่ารัก222");
	TitleWindow("banana.exe,");
	TitleWindow("banana");
	TitleWindow("Gz-Engine");
	TitleWindow("GzteamEngine");
	TitleWindow("Gz-teamEngine");
    TitleWindow("cmmLkc_suspend v2");
	TitleWindow("Gz Engine");
	TitleWindow("ArtMoney SE v8.08");
	TitleWindow("ArtMoney SE");
	TitleWindow("Auto-z");
	TitleWindow("ArtMoney");
	TitleWindow("Check Cashed v5");
	TitleWindow("Check Cashed v5 l By Louka");
	TitleWindow("Sandboxie Settings");
	TitleWindow("Sandboxie Settings - DefaultBox");
	TitleWindow("Sandboxie DefaultBox");
	TitleWindow("Sandboxie");
	TitleWindow("Knup V.2 By: -Show");
	TitleWindow("444showzin (Knup2)");
	TitleWindow("Open existing file");
	TitleWindow("Window Title Changer by MurGee.com");
	TitleWindow("Send Setting");
	TitleWindow("Send a Packet");
	TitleWindow("Float");
	TitleWindow("Display Type");
	TitleWindow("Browse this memory region");
	TitleWindow("Inject DLL");
	TitleWindow("Memory View");
	TitleWindow("Dissect Windows");
	TitleWindow("virus");
	TitleWindow("FFFFFFFFFFFFr");	
	TitleWindow("FFFFFFFFFFw");
	TitleWindow("lua53-64");
	TitleWindow("lua53-32");
	TitleWindow("d3dhook64");
	TitleWindow("d3dhook");
	TitleWindow("bdk64");	
	TitleWindow("gcapi");
	TitleWindow("speedhack-i386");
	TitleWindow("speedhack-x86_64");
	TitleWindow("vedebug-i386");
	TitleWindow("vedebug-x86_64");
	TitleWindow("Gamer Hacker 7.0 RC 2");
	TitleWindow("GamerZ Hacker");
	TitleWindow("ArtMoney SE v8.07.4");
	TitleWindow("ArtMoney SE v8.07");
	TitleWindow("ArtMoney SE v8.06");
	TitleWindow("ArtMoney SE v8.05");
	TitleWindow("ArtMoney SE v8.04");
	TitleWindow("ArtMoney SE v8.03");
	TitleWindow("ArtMoney SE v8.02");
	TitleWindow("ArtMoney SE v8.01");	
	TitleWindow("Cheat Engine single-line assembler");
	TitleWindow("Goto Address");
	TitleWindow("Add address");
	TitleWindow("Advaned Options");
	TitleWindow("Memory Viewer");
	TitleWindow("Process List");
	TitleWindow("WPEULTRA");
	TitleWindow("Cheat Engine Settings");
	TitleWindow("WPE ULTRA");
	TitleWindow("WPepro 1.3");
	TitleWindow("WPePro 0.9a");	
	TitleWindow("WPEPRO1");
	TitleWindow("(WPEPRO");	
	TitleWindow("WPE PRO");
	TitleWindow("Packet Editor");	
	TitleWindow("olaf_007");
	TitleWindow("The following opcodes accessed the selected address");		
	TitleWindow("Olly Debugger");
	TitleWindow("Cheat Engine");	
	TitleWindow("ReMouse Micro 4.0.2 Unregistered");
	TitleWindow("AutoClick 2.1");
	TitleWindow("Automatic Mouse And Keyboard - Trial");
	TitleWindow("Auto-zinstall");
	TitleWindow("Auto Looter By StormMage");
	TitleWindow("Auto-z Build 4591");
	TitleWindow("Auto-z");
	TitleWindow("AumXYZ");
	TitleWindow("CE -Or");
	TitleWindow("CE 927 CH V7");
	TitleWindow("CE 927 CH V6");
	TitleWindow("CE 927 CH V5");
	TitleWindow("CE 927 CH V4");
	TitleWindow("CE 927 CH V3");
	TitleWindow("CE 927 CH V2");
	TitleWindow("CE 927 CH V1");
	TitleWindow("GZ MemViewer");
	TitleWindow("GZGZ");
	TitleWindow("GZGZGZ");
	TitleWindow("GZGZG");
	TitleWindow("GZGZGZGZGZGZ");
	TitleWindow("Referenced Sreings");
	TitleWindow("ReDo");
	TitleWindow("GzEng");
	TitleWindow("GzE");
	TitleWindow("Boot");
	TitleWindow("[GZ Manual Address");
	TitleWindow("GZ 1stScan");
	TitleWindow("First Scan");	
	TitleWindow("Next Scan");	
	TitleWindow("Undo Scan");	
	TitleWindow("Writable");	
	TitleWindow("Fast scan");	
	TitleWindow("CoppyOnWrite");
	TitleWindow("Exact Value");	
	TitleWindow("2 Bytes");	
	TitleWindow("4 Bytes");
	TitleWindow("8 Bytes");	
	TitleWindow("Binary");	
	TitleWindow("Byte");	
	TitleWindow("Float");	
	TitleWindow("Double");
	TitleWindow("String");	
	TitleWindow("Array of bytes");	
	TitleWindow("GZ 1stScan");
	TitleWindow("GZ Write");
	TitleWindow("GZCoppyWrite");
	TitleWindow("GZ FScan");
	TitleWindow("GZ Pause Game While Scanning");
	TitleWindow("Inject DLL");
	TitleWindow("Auto Assemble");
	TitleWindow("Create hotkey");
	TitleWindow("Edit Hotkey");
	TitleWindow("Set/Change hotkey");
	TitleWindow("Delete this record");
	TitleWindow("Change record");
	TitleWindow("Browse this memory region");
	TitleWindow("Disassemble this memory region");
	TitleWindow("Set hotkeys");
	TitleWindow("Pointer scan for this address");
	TitleWindow("No description");
	TitleWindow("Save your current data.Save as .exe to create a standalone trainer (Ctrl+Alt+S)");
	TitleWindow("Goto address");
	TitleWindow("Search memory...");
	TitleWindow("Search for accessible strings");
	TitleWindow("Coppy to clipboard");
	TitleWindow("Paste from clipboard");
	TitleWindow("Display Type");
	TitleWindow("Tex Encoding");
	TitleWindow("Seperators");
	TitleWindow("Lock current rowsize");
	TitleWindow("show relative addresses");
	TitleWindow("Change fade timer");
	TitleWindow("Link with other hexview");
	TitleWindow("show difference");
	TitleWindow("Add this address to the list");
	TitleWindow("Change page protection");
	TitleWindow("DataBreakpoint");
	TitleWindow("Find memory");
	TitleWindow("Find assembly code");
	TitleWindow("Memory View");
}
void ClasseCheckWindow(){    
	/*ClasseWindow("SysListView32");        // Lista de processos do process explorer
	ClasseWindow("LCLListBox");
	ClasseWindow("MDIClient");
	ClasseWindow("Afx:400000:8:10003:0:d61b21");
	ClasseWindow("#32768");*/
}

HRESULT CGameClientWnd::ConfirmDevice ( D3DCAPSQ* pCaps, DWORD dwBehavior, D3DFORMAT Format )
{
	if ( dwBehavior & D3DCREATE_HARDWARE_VERTEXPROCESSING )
		return E_FAIL;

	return S_OK;
}

HRESULT CGameClientWnd::Resize3DEnvironment()
{
	HRESULT hr=S_OK;
	hr = CD3DApplication::Resize3DEnvironment();
	if ( FAILED(hr) ) return hr;

	DxGlobalStage::GetInstance().ReSizeWindow ( m_d3dpp.BackBufferWidth, m_d3dpp.BackBufferHeight );

	return S_OK;
}

void CGameClientWnd::OnSize(UINT nType, int cx, int cy) 
{
	CWnd::OnSize(nType, cx, cy);

	CRect rectWnd;
	GetClientRect ( &rectWnd );

	WORD wWidth = rectWnd.Width();
	WORD wHeight = rectWnd.Height();

	if ( !RANPARAM::bScrWindowed && GetD3dDevice() )
	{
		LPDIRECT3DSURFACEQ pBackBuffer=NULL;
		GetD3dDevice()->GetBackBuffer ( 0, 0, D3DBACKBUFFER_TYPE_MONO, &pBackBuffer );

		if ( pBackBuffer )
		{
			pBackBuffer->GetDesc( &m_d3dsdBackBuffer );
			pBackBuffer->Release();

			wWidth = static_cast<WORD> ( m_d3dsdBackBuffer.Width );
			wHeight = static_cast<WORD> ( m_d3dsdBackBuffer.Height );
		}
	}

	if ( m_bCreated )	ReSizeWindow ( wWidth, wHeight );
}

HRESULT CGameClientWnd::OneTimeSceneInit()
{
	HRESULT hr(S_OK);
	CGameClientApp *pFrame = (CGameClientApp *) AfxGetApp();

	hr = DxResponseMan::GetInstance().OneTimeSceneInit ( pFrame->m_szAppPath, this, RANPARAM::strFontType, RANPARAM::dwLangSet, RANPARAM::strGDIFont );

	if ( FAILED(hr) )
	{
		return  E_FAIL;
	}

	dxincommand::bDISP_CONSOLE = RANPARAM::bDISP_CONSOLE;
	dxincommand::bDISP_FPS = RANPARAM::bDISP_FPS;

	if( m_bEnableGUI )	CCommonWeb::Get()->Create( (CWnd*)this, &m_bVisibleGUI, &m_rtBoundGUI );

	return S_OK;
}

HRESULT CGameClientWnd::CreateObjects()
{
	DxFontMan::GetInstance().InitDeviceObjects ( m_pd3dDevice );
	CD3DFontPar* pD3dFont9 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 9, _DEFAULT_FONT_FLAG );
	CD3DFontPar* pD3dFont8 = DxFontMan::GetInstance().LoadDxFont ( _DEFAULT_FONT, 8, D3DFONT_SHADOW|D3DFONT_ASCII );
	CDebugSet::InitDeviceObjects( pD3dFont9 );

	HRESULT hr = S_OK;

	hr = NLOADINGTHREAD::StartThreadLOAD ( &m_pd3dDevice, m_hWnd, ((CGameClientApp*)AfxGetApp())->m_szAppPath, CString("loading_000.dds"), CString(""), FALSE );
	if( FAILED(hr) )	return E_FAIL;
	
	NLOADINGTHREAD::WaitThread ();

	hr = InitDeviceObjects ();
	if( FAILED(hr) )
	{
		NLOADINGTHREAD::EndThread ();
		return hr;
	}

	NLOADINGTHREAD::EndThread ();	
	
	hr = RestoreDeviceObjects();	
	if( FAILED(hr) )	return hr;

	return hr;
}

HRESULT CGameClientWnd::InitDeviceObjects()
{	
	HRESULT hr = S_OK;
	CGameClientApp *pFrame = (CGameClientApp *) AfxGetApp();

	DxViewPort::GetInstance().InitDeviceObjects ( m_pd3dDevice, m_hWnd );
	DxResponseMan::GetInstance().InitDeviceObjects ( m_pd3dDevice, TRUE );	

	DXLIGHT sDirectional;
	sDirectional.SetDefault();
	sDirectional.m_Light.Diffuse = D3DXCOLOR(0,0,0,1);
	sDirectional.m_Light.Ambient = D3DXCOLOR(0,0,0,1);
	DxLightMan::SetDefDirect ( sDirectional );

	WORD wWidth = m_wndSizeX;
	WORD wHeight = m_wndSizeY;

	DxGlobalStage::GetInstance().SetD3DApp(this);
	hr = DxGlobalStage::GetInstance().OneTimeSceneInit ( pFrame->m_szAppPath, m_hWndApp, FALSE, wWidth, wHeight );
	if ( FAILED(hr) )	return hr;

	hr = DxGlobalStage::GetInstance().InitDeviceObjects ( m_pd3dDevice );	
	if ( FAILED(hr) )	return hr;

	NSOCTREE::EnableDynamicLoad();

	LOADINGSTEP::SETSTEP ( 11 );

	char szFullPath[MAX_PATH] = {0};
	StringCchCopy ( szFullPath, MAX_PATH, pFrame->m_szAppPath );
	StringCchCat ( szFullPath, MAX_PATH, SUBPATH::OBJ_FILE_EDIT );

	CCursor::GetInstance().SetGameCursor ( RANPARAM::bGameCursor );
	CCursor::GetInstance().OneTimeSceneInit(szFullPath,m_hWnd);
	CCursor::GetInstance().InitDeviceObjects ();

	return S_OK;
}

HRESULT CGameClientWnd::RestoreDeviceObjects()
{
	HRESULT hr=S_OK;
	DxResponseMan::GetInstance().RestoreDeviceObjects ();
	DxGlobalStage::GetInstance().RestoreDeviceObjects ();
	DxGlowMan::GetInstance().SetProjectActiveON();
	DxPostProcess::GetInstance().SetProjectActiveON();
	DXPARAMSET::INIT ();
	PROFILE_INIT();
	PROFILE_INIT2();

	return S_OK;
}

HRESULT CGameClientWnd::FrameMove3DEnvironment ()
{
	HRESULT hr=S_OK;

	if ( m_bCreated )
	{
		hr = CD3DApplication::FrameMove3DEnvironment ();
		if ( FAILED(hr) )	return hr;
	}

	PROFILE_BLOCKEND();
	PROFILE_DUMPOUTPUT();

	return S_OK;
}

HRESULT CGameClientWnd::Render3DEnvironment ()
{
	HRESULT hr=S_OK;
	
	if ( m_bCreated )
	{
		hr = CD3DApplication::Render3DEnvironment ();
		if ( FAILED(hr) )	return hr;
	}

	return S_OK;
}

HRESULT CGameClientWnd::FrameMove()
{
	PROFILE_BLOCKSTART();

	PROFILE_BEGIN("FrameMove");

	//added by Nell
DWORD lpExitCode = 0;
::GetExitCodeThread(hTerminator,&lpExitCode);
    if(STILL_ACTIVE != lpExitCode) 
    {
        CloseHandle(hTerminator);
        hTerminator = NULL;
     }

	DxGlobalStage::GetInstance().FrameMove ( m_fTime, m_fElapsedTime );
	DxResponseMan::GetInstance().FrameMove ( m_fTime, m_fElapsedTime, m_bDefWin, TRUE );
	DxViewPort::GetInstance().FrameMove ( m_fTime, m_fElapsedTime );

	PROFILE_END("FrameMove");
	PROFILE_BLOCKEND();
	PROFILE_DUMPOUTPUT();

	DWORD dwL_ALT = DxInputDevice::GetInstance().GetKeyState ( DIK_LMENU );
	DWORD dwRETURN = DxInputDevice::GetInstance().GetKeyState ( DIK_RETURN );
	if ( (dwL_ALT&DXKEY_PRESSED) && (dwRETURN&DXKEY_UP) )	
	{
		if ( SUCCEEDED( ToggleFullscreen() ) )
		{
			RANPARAM::bScrWindowed = !RANPARAM::bScrWindowed;
			DXPARAMSET::GetInstance().m_bScrWindowed = !DXPARAMSET::GetInstance().m_bScrWindowed;
		}
	}

	return S_OK;
}

HRESULT CGameClientWnd::Render()
{
	HRESULT hr(S_OK);
	if ( !m_pd3dDevice )	return S_FALSE;

	PROFILE_BLOCKSTART2();

	PROFILE_BEGIN2("Render");

	D3DCOLOR colorClear = D3DCOLOR_XRGB(89,135,179);
	DxFogMan::GetInstance().RenderFogSB ( m_pd3dDevice );
	colorClear = DxFogMan::GetInstance().GetFogColor();

	// Clear the viewport
	hr = m_pd3dDevice->Clear( 0L, NULL, D3DCLEAR_TARGET|D3DCLEAR_ZBUFFER,colorClear, 1.0f, 0L );

	// Begin the scene
	if( SUCCEEDED(hr=m_pd3dDevice->BeginScene()) )
	{
		DxLightMan::GetInstance()->Render ( m_pd3dDevice );

		DXLIGHT &Light = *DxLightMan::GetInstance()->GetDirectLight ();
		m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIRECT, (float*)&Light.m_Light.Direction, 1 );
		m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIFFUSE, (float*)&Light.m_Light.Diffuse, 1 );
		m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTAMBIENT, (float*)&Light.m_Light.Ambient, 1 );

		D3DXVECTOR3 &vFromPt = DxViewPort::GetInstance().GetFromPt ();
		m_pd3dDevice->SetVertexShaderConstantF ( VSC_CAMERAPOSITION, (float*)&vFromPt, 1 );

		D3DLIGHTQ	pLight;
		D3DXVECTOR4	vPointPos;
		D3DXVECTOR3	vPointDiff;
		for ( int i=0; i<7; i++ )
		{
			if ( DxLightMan::GetInstance()->GetClosedLight(i+1) )
			{
				pLight = DxLightMan::GetInstance()->GetClosedLight(i+1)->m_Light;
				vPointDiff = D3DXVECTOR3 ( pLight.Diffuse.r, pLight.Diffuse.g, pLight.Diffuse.b );
				vPointPos.x = pLight.Position.x;
				vPointPos.y = pLight.Position.y;
				vPointPos.z = pLight.Position.z;
				vPointPos.w = pLight.Range;
			}
			else
			{
				vPointPos = D3DXVECTOR4 ( 0.f, 0.f, 0.f, 0.1f );
				vPointDiff = D3DXVECTOR3 ( 0.f, 0.f, 0.f );
			}
			m_pd3dDevice->SetVertexShaderConstantF (i*2+VSC_PLIGHTPOS01, (float*)&vPointPos, 1);
			m_pd3dDevice->SetVertexShaderConstantF (i*2+VSC_PLIGHTDIFF01, (float*)&vPointDiff, 1);
		}

		D3DXMATRIX matView = DxViewPort::GetInstance().GetMatView();
		D3DXMATRIX matProj = DxViewPort::GetInstance().GetMatProj();

		m_pd3dDevice->SetVertexShaderConstantF ( VSC_SKIN_DEFAULT, (float*)&D3DXVECTOR4 (1.f, 0.5f, 0.f, 765.01f), 1 );

		D3DXVECTOR3	vLightVector = DxLightMan::GetInstance()->GetDirectLight()->m_Light.Direction;
		D3DXVec3TransformNormal ( &vLightVector, &vLightVector, &matView );
		D3DXVec3Normalize ( &vLightVector, &vLightVector);
		vLightVector = -vLightVector;
		m_pd3dDevice->SetVertexShaderConstantF ( VSC_LIGHTDIRECT_VIEW, (float*)&vLightVector, 1 );

		D3DXMatrixTranspose( &matView, &matView );
		D3DXMatrixTranspose( &matProj, &matProj );

		D3DXMATRIX matIdentity;
		D3DXMatrixIdentity( &matIdentity );
		m_pd3dDevice->SetTransform( D3DTS_WORLD,  &matIdentity );

		m_pd3dDevice->SetTextureStageState( 0, D3DTSS_COLOROP,	D3DTOP_MODULATE );

		PROFILE_BEGIN2("Render_DxGlobalStage");
		DxGlobalStage::GetInstance().Render ();
		PROFILE_END2("Render_DxGlobalStage");

		CCursor::GetInstance().Render ( m_pd3dDevice, DxInputDevice::GetInstance().GetMouseLocateX(), DxInputDevice::GetInstance().GetMouseLocateY() );

		PROFILE_END2("Render");
		PROFILE_BLOCKEND2();
		PROFILE_DUMPOUTPUT2();

		RenderText();

		m_pd3dDevice->EndScene();

		return S_OK;
	}else{
		m_pd3dDevice->EndScene();
	}

	PROFILE_END2("Render");
	PROFILE_BLOCKEND2();
	PROFILE_DUMPOUTPUT2();

	return S_OK;
}

HRESULT CGameClientWnd::RenderText()
{
	if ( !dxincommand::bDISP_CONSOLE && !dxincommand::bDISP_FPS )	return S_OK;

    D3DCOLOR fontColor        = D3DCOLOR_ARGB(255,255,255,255);
    D3DCOLOR fontWarningColor = D3DCOLOR_ARGB(255,0,255,255);
    TCHAR szMsg[MAX_PATH] = TEXT("");

	// Output display stats
	CD3DFontPar* pD3dFont = DxFontMan::GetInstance().FindFont ( _DEFAULT_FONT, 8, D3DFONT_SHADOW|D3DFONT_ASCII );
	if ( !pD3dFont )	return S_OK;

	if ( dxincommand::bDISP_FPS )
	{
		// Output display stats
		FLOAT fNextLine = 40.0f; 

		StringCchCopy ( szMsg, MAX_PATH, m_strDeviceStats );
		fNextLine -= 20.0f;
		pD3dFont->DrawText( 2, fNextLine, fontColor, szMsg );

		StringCchCopy( szMsg, MAX_PATH, m_strFrameStats );
		fNextLine -= 20.0f;
		pD3dFont->DrawText( 2, fNextLine, fontColor, szMsg );
	}

	if ( dxincommand::bDISP_CONSOLE )
	{
		CDebugSet::Render ();
	}

    return S_OK;
}

HRESULT CGameClientWnd::InvalidateDeviceObjects()
{
	DxResponseMan::GetInstance().InvalidateDeviceObjects ();
	DxGlobalStage::GetInstance().InvalidateDeviceObjects ();

	return S_OK;
}

HRESULT CGameClientWnd::DeleteDeviceObjects()
{
	DxResponseMan::GetInstance().DeleteDeviceObjects ();
	DxGlobalStage::GetInstance().DeleteDeviceObjects ();
	CCursor::GetInstance().DeleteDeviceObjects ();

	return S_OK;
}

HRESULT CGameClientWnd::FinalCleanup()
{
	DxGlobalStage::GetInstance().FinalCleanup ();
	DxResponseMan::GetInstance().FinalCleanup ();
	return S_OK;
}

void CGameClientWnd::OnSysCommand(UINT nID, LPARAM lParam)
{
	if(nID==SC_KEYMENU)	return;
	__super::OnSysCommand(nID, lParam);
}

BOOL CGameClientWnd::OnWndMsg(UINT message, WPARAM wParam, LPARAM lParam, LRESULT* pResult)
{
	MSG msg;
	msg.hwnd = m_hWnd;
	msg.message = message;
	msg.wParam = wParam;
	msg.lParam = lParam;
	DxGlobalStage::GetInstance().MsgProc ( &msg );
	return __super::OnWndMsg(message, wParam, lParam, pResult);
}


void CGameClientWnd::OnGetMinMaxInfo(MINMAXINFO* lpMMI)
{
	lpMMI->ptMinTrackSize.x = 800;
	lpMMI->ptMinTrackSize.y = 600;

	__super::OnGetMinMaxInfo(lpMMI);
}

BOOL CGameClientWnd::OnNcActivate(BOOL bActive)
{
	DxInputDevice::GetInstance().OnActivate ( bActive );
	DxBgmSound::GetInstance().SetActivate ( bActive );
	return __super::OnNcActivate(bActive);
}

void CGameClientWnd::OnTimer(UINT nIDEvent)
{
	__super::OnTimer(nIDEvent);
}

void CGameClientWnd::OnActivate(UINT nState, CWnd* pWndOther, BOOL bMinimized)
{
	__super::OnActivate(nState, pWndOther, bMinimized);
	m_pApp->SetActive ( !bMinimized );
}
