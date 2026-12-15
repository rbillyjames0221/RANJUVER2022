"""Build an independent oracle from the checked-in native C++ implementation.

Only the Windows precompiled-header include is removed from minTea.cpp. The
original minTea.h (including acCArray and its attribution) is compiled unchanged.
Packet structs are extracted unchanged from s_NetGlobal.h; fixed-width aliases
represent the Win32 ABI. This proves selected layout/algorithm compatibility,
not the behavior of a running original login/database/field service.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
NATIVE = ROOT / "RanSource/Lib_Network"
FIXTURE = ROOT / "RanGodot/tests/fixtures/native_protocol.json"


def extract_struct(source: str, name: str) -> str:
    start = re.search(r"\bstruct\s+" + re.escape(name) + r"\s*\{", source)
    if not start:
        raise ValueError(f"Native structure missing: {name}")
    depth = 1
    end = start.end()
    while depth:
        if source[end] == "{":
            depth += 1
        elif source[end] == "}":
            depth -= 1
        end += 1
    return source[start.start():end] + ";\n"


def build_oracle() -> dict:
    compiler = shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        raise RuntimeError("g++ or clang++ is required to verify native source")
    source = (NATIVE / "s_NetGlobal.h").read_text(encoding="cp949", errors="replace")
    base_match = re.search(r"defined\(PH_PARAM\)\s*#define NET_MSG_BASE\s+(\d+)", source)
    if not base_match:
        raise ValueError("PH native protocol base not found")
    base = int(base_match[1])
    values = {"NET_MSG_LGIN": base + 450, "NET_MSG_LOBBY": base + 950,
              "NET_MSG_GCTRL": base + 1900}
    names = ["NET_MSG_GENERIC", "CRYPT_KEY", "NET_CRYPT_KEY",
             "NET_RANDOMPASS_NUMBER", "NET_LOGIN_DATA", "NET_CLIENT_VERSION",
             "NET_ENCRYPT_KEY", "NET_HEARTBEAT_CLIENT_REQ", "NET_HEARTBEAT_CLIENT_ANS",
             "G_SERVER_CUR_INFO_LOGIN", "NET_CUR_INFO_LOGIN", "NET_GAME_JOIN",
             "NET_GAME_JOIN_FIELD_IDENTITY", "NET_CONNECT_CLIENT_TO_FIELD",
             "NET_CHA_REQ_BA_INFO", "NET_CHA_BBA_INFO", "NET_CHA_BA_INFO",
             "NET_LOGIN_FEEDBACK_DATA"]
    structs = "\n".join(extract_struct(source, name) for name in names)
    constants = set(re.findall(r"\bNET_MSG_[A-Z0-9_]+\b", structs)) - {"NET_MSG_GENERIC"}
    # Include request opcodes whose constructors intentionally leave nType unset.
    constants.update(["NET_MSG_VERSION_INFO", "NET_MSG_LOBBY_GAME_JOIN"])
    for name in sorted(constants):
        match = re.search(r"\b" + name + r"\s*=\s*(?:\(\s*(NET_MSG_\w+)\s*\+\s*(\d+)\s*\)|(\d+))", source)
        if not match:
            raise ValueError(f"Native enum expression missing: {name}")
        values[name] = int(match[3]) if match[3] else values[match[1]] + int(match[2])
    defines = "\n".join(f"constexpr EMNET_MSG {name} = {value};" for name, value in values.items())
    wide = extract_struct(source, "NET_LOGIN_FEEDBACK_DATA").replace(
        "NET_LOGIN_FEEDBACK_DATA", "NET_LOGIN_FEEDBACK_DATA_WIDE").replace("TCHAR", "uint16_t")
    cpp = r'''
#include <cstdint>
#include <cstring>
#include <cmath>
#include <cassert>
#include <cstddef>
#include <iostream>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>
using UINT = uint32_t;
using DWORD = uint32_t;
using INT = int32_t;
using USHORT = uint16_t;
using CHAR = char;
using TCHAR = char;
using EMNET_MSG = int32_t;
enum EMGAME_JOINTYPE { EMJOINTYPE_FIRST = 0, EMJOINTYPE_MOVEMAP = 1, EMJOINTYPE_REBIRTH = 2 };
#define USR_ID_LENGTH 20
#define USR_PASS_LENGTH 20
#define USR_RAND_PASS_LENGTH 6
#define ENCRYPT_KEY 12
#define MAX_IP_LENGTH 20
#define MAX_ONESERVERCHAR_NUM 16
#define DAUM_MAX_GID_LENGTH 20
#define EM_LOGIN_FB_SUB_FAIL 1
#define SecureZeroMemory(p,n) memset(p,0,n)
#include "minTea.h"
'''
    cpp += defines + "\n" + structs + wide
    # Preserve algorithm and fixed-field wrapper bodies from the real source.
    tea = (NATIVE / "minTea.cpp").read_text(encoding="cp949", errors="replace")
    tea = tea.replace('#include "stdafx.h"', '')
    cpp += tea
    cpp += r'''
std::string hex(const char *bytes, size_t length) {
    std::ostringstream out;
    for(size_t i = 0; i < length; ++i)
        out << std::hex << std::setw(2) << std::setfill('0') << unsigned(uint8_t(bytes[i]));
    return out.str();
}
template<class T> std::string dump(const T &packet) {
    return hex(reinterpret_cast<const char*>(&packet), sizeof(packet));
}
int main() {
    minTea tea;
    const std::vector<std::pair<std::string,int>> cases = {
        {"",21}, {"a",21}, {"abcde",21}, {"fixtureuser",21}, {"fixturepw",21},
        {"abcdefghijklmnopqrst",21}, {"123456",7}, {"abcdefghijkl",13}
    };
    std::cout << "{\"profile\":\"PH\",\"tea_fields\":[";
    bool first = true;
    for(const auto &test: cases) {
        std::vector<char> fixed(test.second,0);
        memcpy(fixed.data(),test.first.data(),test.first.size());
        bool result = tea.encrypt(fixed.data(),test.second);
        if(!first) std::cout << ',';
        first = false;
        std::cout << "{\"plain_hex\":\"" << hex(test.first.data(),test.first.size())
                  << "\",\"capacity\":" << test.second << ",\"native_return\":"
                  << (result?"true":"false") << ",\"encrypted_hex\":\""
                  << hex(fixed.data(),fixed.size()) << "\"}";
    }
    NET_LOGIN_DATA login;
    memset(&login,0,sizeof(login)); // deterministic native padding
    login.nmg = {sizeof(login),NET_MSG_LOGIN_2};
    login.nChannel = 3;
    strcpy(login.szUserid,"fixtureuser");
    strcpy(login.szPassword,"fixturepw");
    strcpy(login.szRandomPassword,"123456");
    strcpy(login.szEnCrypt,"abcdefghijkl");
    tea.encrypt(login.szUserid,sizeof(login.szUserid));
    tea.encrypt(login.szPassword,sizeof(login.szPassword));
    tea.encrypt(login.szRandomPassword,sizeof(login.szRandomPassword));
    tea.encrypt(login.szEnCrypt,sizeof(login.szEnCrypt));
    NET_HEARTBEAT_CLIENT_ANS heartbeat;
    memset(&heartbeat,0,sizeof(heartbeat));
    heartbeat.nmg = {sizeof(heartbeat),NET_MSG_HEARTBEAT_CLIENT_ANS};
    strcpy(heartbeat.szEnCrypt,"abcdefghijkl");
    tea.encrypt(heartbeat.szEnCrypt,sizeof(heartbeat.szEnCrypt));
    std::string first_heartbeat = dump(heartbeat);
    tea.encrypt(heartbeat.szEnCrypt,sizeof(heartbeat.szEnCrypt));
    NET_GAME_JOIN_FIELD_IDENTITY identity;
    identity.dwGaeaID = 77;
    identity.dwSlotFieldAgent = 19;
    identity.ck.nKeyDirection = identity.ck.nKey = 1;
    NET_CLIENT_VERSION version;
    version.nmg.nType = NET_MSG_VERSION_INFO;
    version.nPatchProgramVer = 7;
    version.nGameProgramVer = 411;
    std::cout << "],\"login_hex\":\"" << dump(login)
              << "\",\"heartbeat_first_hex\":\"" << first_heartbeat
              << "\",\"heartbeat_second_hex\":\"" << dump(heartbeat)
              << "\",\"identity_hex\":\"" << dump(identity)
              << "\",\"version_hex\":\"" << dump(version) << "\",\"layouts\":{";
'''
    for index, name in enumerate(names + ["NET_LOGIN_FEEDBACK_DATA_WIDE"]):
        cpp += f'\nstd::cout << "{"," if index else ""}\\\"{name}\\\":" << sizeof({name});'
    cpp += '\nstd::cout << "}}\\n";\n}\n'
    with tempfile.TemporaryDirectory(prefix="ran-native-protocol-") as directory:
        folder = Path(directory)
        (folder / "oracle.cpp").write_text(cpp, encoding="utf-8")
        subprocess.run([compiler, "-std=c++17", "-Wno-write-strings", "-I", str(NATIVE),
                        str(folder / "oracle.cpp"), "-o", str(folder / "oracle")],
                       check=True, capture_output=True, text=True)
        result = subprocess.run([str(folder / "oracle")], check=True, capture_output=True, text=True)
    return json.loads(result.stdout)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate committed oracle fixture")
    args = parser.parse_args()
    fixture = build_oracle()
    if args.write:
        FIXTURE.parent.mkdir(parents=True, exist_ok=True)
        FIXTURE.write_text(json.dumps(fixture, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {FIXTURE.relative_to(ROOT)} from original native C++")
    else:
        expected = json.loads(FIXTURE.read_text(encoding="utf-8"))
        if fixture != expected:
            raise SystemExit("Native oracle differs from committed fixture; inspect source/ABI changes")
        print("NATIVE_PROTOCOL_ORACLE_PASS original minTea + 19 native Win32 layouts")


if __name__ == "__main__":
    main()
