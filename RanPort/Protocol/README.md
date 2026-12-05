# Original RAN wire protocol: proven structural fragment

Source: RanSource/Lib_Network/s_NetGlobal.h defines NET_MSG_GENERIC as DWORD dwSize (4 bytes), EMNET_MSG nType (4 bytes). NET_DATA_BUFSIZE=6144, NET_DATA_CLIENT_MSG_BUFSIZE=16384. NET_MSG_COMPRESS=170. Original SendMsgBuffer.cpp and RcvMsgBuffer.cpp show mixed LZO and concatenated wrappers, optional garbage prefix. Compression, garbage, authentication and actual peer wire fixtures are NOT verified.

Enum source values: VERSION_OK 100, VERSION_INFO 110, VERSION_REQ 120, REQ_CRYT_KEY 130, SND_CRYT_KEY 140, RANDOM_NUM 141, HEARTBEAT_CLIENT_REQ 160, HEARTBEAT_CLIENT_ANS 161. The new Framer decodes only bounded frame headers, handles TCP fragmentation and coalescing, exposes only redacted metadata. Godot read-only TCP probe never sends auth or game packets, and never claims login success.

Required next: original client/server golden captures, ABI/packet struct table, decompression budget/format fixtures, opcode state machine, key/session/crypto verification and integration with disposable users. Do not connect public production services while iterating experimental decoders.

Python and Godot now also strictly validate uncompressed NET_COMPRESS
composite wrappers (12-byte native bool/alignment prefix) and inspect nested
packet **headers only**. LZO true-flag packets remain opaque and unverified.
Original client-inserted garbage prefix and keyed auth are still unported.
