# Native RAN transport and session implementation

This directory and `RanGodot/scripts/legacy_*.gd` implement a **source-backed,
loopback-tested protocol subset**. The Godot build is still an offline preview.
A successful local fixture never sets `NetworkClient.protocol_verified`, enters
an authenticated world, or unlocks production gameplay commands.

## Implemented and verified

| Layer | Implemented behavior | Evidence |
| --- | --- | --- |
| TCP | Independent login, Agent and Field streams; nonblocking polling; bounded partial writes; connect, partial-read and send-stall timeouts; teardown | Real `TCPServer`/`StreamPeerTCP` loopback test, retaining Agent while connecting Field |
| Framing | Little-endian 8-byte header; 8–6144-byte frames; one-byte fragmentation; coalesced bursts; invalid header rejection | Every split point, one-byte chunks, 3000-frame burst, invalid lengths/enums |
| Composite packets | 12-byte native wrapper; plain and bounded LZO1X bodies; validate every child before events; reject nested/malformed envelopes | Existing LZO tests plus known-message atomic rejection over TCP |
| Client marker | Marker after header for Agent/Field; directory sends none; no repetition within the previous two markers | `CNetClient::SendMsgAddGarbageValue`, `CNetUser::CheckGarbageMsg`; 20-message test sequence |
| Credential transform | Exact little-endian UINT32 minTea/XXTEA; fixed C field padding and capacity behavior | Original `minTea.cpp` and unchanged `minTea.h` compiled into an independent oracle |
| Handshake | Version, crypt-key receipt, random number, challenge, explicit login, login result, roster and detail requests, selection, explicit Field endpoint connection | Original struct layouts plus bidirectional loopback exchange |
| Heartbeat | Agent in-place chained transform, plain zero-filled login/Field answers | First and second answers match original C++ byte-for-byte |
| Outgoing packet encoders | Version/list/key, login, roster/detail/join, Field identity, movement, inventory hold/place/equip/consumable/book, stat allocation, skill upgrade | Native source layouts; login/version/identity/heartbeat checked against compiled oracle |
| Receive/UI bridge | Money, SP, LP, experience and skill points reduced into a separate observed snapshot; guarded `GameState.ui_snapshot_received` to the actual UI model | Local Field packets update `ui_state.gd`; ordinary unverified session and malformed batch cannot mutate it |
| World handoff event | Gate feedback result, full native map ID, main/sub IDs and converted position | `SNETREQ_GATEOUT_FB`, `GLGaeaClient::MoveActiveMap`; strict 28-byte decoder |

`NET_CONNECT_CLIENT_TO_FIELD` contains a network endpoint, actor ID and field
slot. It does **not** contain a map ID. Map transition records use
`SNATIVEID.dwID = main_id | (sub_id << 16)`. The initial character-join packet is
not decoded because its embedded `SCHARDATA`, quickslots and collection counts
still need complete ABI verification.

## Exact source contracts

The authoritative code is in the same repository:

- `RanSource/Lib_Network/s_NetGlobal.h`: regional bases, opcodes, generic header,
  directory records, login feedback, roster, Field endpoint/identity, heartbeat.
- `RanSource/Lib_Network/s_NetClient.cpp`: `Send`, `SendNormal`, marker rotation,
  and `IsValid` calling the receive buffer with `FALSE` for server-originated frames.
- `RanSource/Lib_Network/RcvMsgBuffer.cpp`: compression and marker removal;
  `SendMsgBuffer.cpp`: composite output.
- `RanSource/Lib_Network/s_CNetUser.cpp`: last-two marker exclusion at receive.
- `RanSource/Lib_Network/minTea.cpp` and `.h`: exact legacy credential algorithm.
- `RanSource/Lib_Network/s_NetClientMsgLogin.cpp`: `SndLogin` fixed-field order.
- `RanSource/Lib_Network/s_NetClientMsg.cpp`: handshake, heartbeat chaining,
  roster/detail requests and explicit Field identity. This revision's
  `MsgCryptKey` hard-codes direction/key to `1`, ignoring received values.
- `RanSource/Lib_ClientUI/Interface/LoginPage.cpp`: China, Japan, Thailand and
  Global use other login structures. The standard encoder refuses those
  profiles instead of transmitting the wrong struct.
- `RanSource/Lib_Client/G-Logic/GLContrlPcMsg.h`, `GLContrlInvenMsg.h`,
  `GLContrlSkillMsg.h`, `GLContrlCharJoinMsg.h`: packed gameplay structures.
- `RanSource/Lib_Client/G-Logic/GLCharDefine.h`, `GLItemDef.h`: stat IDs and native
  equipment slots. Slot indices are not interchangeable with visible UI slots.
- `RanSource/Lib_Engine/G-Logic/GLDefine.h`: `SNATIVEID` layout.

The original seven-byte random-password buffer cannot hold the minimum
eight-byte ciphertext plus its terminator. Native `minTea::encrypt` returns
false and leaves the field unchanged, while native `SndLogin` ignores the return
value. The encoder reproduces that behavior, and the oracle explicitly verifies
it. This legacy transform is not a modern secure transport and is not TLS.

## Godot integration API

```gdscript
# All values describe a specific native server build. No layout guessing.
NetworkClient.connect_session(host, port, "PH", "agent", 16, 1)
# Wait for session_changed.state == "READY_FOR_LOGIN", then explicitly submit:
NetworkClient.send_login(channel, user, password, random_password)
# After the received roster, select one of its native character IDs:
NetworkClient.select_character(character_id)
# After FIELD_ENDPOINT_RECEIVED, explicitly select that exact endpoint:
NetworkClient.connect_announced_field(host, port)
```

Receiving an endpoint never opens a new connection automatically. Announced
Field connections retain the Agent socket. Session snapshots omit credential
buffers and challenge bytes. Failed/unsolicited login feedback cannot accept a
roster or redirect. Login retries are explicit; connection replacement clears
old session data and marker history.

`NetworkClient.probe_transport(host, port)` remains the existing read-only UI
probe. It sends no handshake or credential packet. `decode_fixture` is also
read-only and does not publish state.

`NetworkClient.connect_fixture(port, phase, profile, slots, char_width)` accepts
only a port and connects to `127.0.0.1`. It labels observations as `LOCAL FIXTURE`
and keeps `GameState` in `OFFLINE`. This explicit development path can exercise
the receive-to-HUD pipeline. An ordinary session, including one connecting to
loopback, does not inherit that privilege.

Signals:

- `session_changed(snapshot)`: observed handshake/directory/roster state,
  including phase, layout and whether the connection is a local fixture.
- `message_received(record, phase, is_local_fixture)`: validated known native
  records, excluding raw encryption challenge material.
- `state_snapshot_received(snapshot, revision, is_local_fixture)`: reduced field
  stats. Revisions are local arrival revisions, **not native server ticks**.
- `GameState.ui_snapshot_received(snapshot, revision)`: observation after the
  guarded shared `GameState.ui_state` has atomically accepted a snapshot; only
  explicit offline fixtures or a verified WORLD adapter can reach this path.
- `GameState.actor_movement_received(record)` and
  `GameState.map_transition_received(record)`: the same authority boundary;
  successful map transitions only. They do not implicitly move the player.

HUD windows share `GameState.ui_state`; they do not reapply this observation
signal. `GameState.stats` returns that model's accepted stats, and the original
gauges receive `stats_changed` from the same committed snapshot. Native scalar
packets merge their supplied stats with accepted values so a new SP amount
retains its maximum. Invalid inventory/equipment/skills/stats reject the whole
snapshot without changing either gauges or accepted input revisions.

Adapter UI ordinals and the legacy flat-snapshot server ticks are separate
input clocks. Both publish on one monotonically increasing presentation
revision. An incoming UI ordinal is preserved when it exceeds the current
presentation revision; otherwise an accepted update advances that revision by
one. LOGIN clears owned presentation state, command sinks and stats. OFFLINE
also resets the input clocks and seeds validated preview defaults at local
presentation revision zero. Catalogs remain available through either reset.

The UI command sink stays unavailable until native inventory/initial-player
snapshots and acknowledgements are implemented. Native inventory drag/drop is
a take-to-hand/feedback/place sequence; the encoder does not invent a single
"move item" network packet. `send_gameplay_request` returns `ERR_UNAUTHORIZED`
while `protocol_verified` is false.

## Reproduce verification

From the repository root:

```sh
python3 RanPort/Protocol/native_fixture.py
godot --headless --path RanGodot --script res://scripts/test_native_protocol.gd
godot --headless --path RanGodot --script res://scripts/test_legacy_messages.gd
godot --headless --path RanGodot --script res://scripts/test_compression.gd
python3 -m unittest RanPort.tests.test_protocol_framing
```

The oracle command requires `g++` or `clang++`. It compiles the original
credential implementation and 19 original native structures with fixed-width
Win32 aliases, then compares its output to
`RanGodot/tests/fixtures/native_protocol.json`. `--write` regenerates that fixture
after an intentional reviewed native-source change. It does not compile or run
an original Windows server. The GDScript integration test uses disposable local
TCP peers and fixed fixture credentials; it never contacts an external service.

Expected markers: `NATIVE_PROTOCOL_ORACLE_PASS`, `NATIVE_PROTOCOL_PASS`,
`LEGACY_MESSAGES_PASS`, and `RAN_COMPRESSION_PASS`. Godot can exit zero despite
script errors; CI must also reject `SCRIPT ERROR`, `Parse Error` and missing pass
markers.

## Remaining compatibility work

No production login, database authentication, regional gateway integration,
complete native character payload, owned inventory/equipment synchronization,
combat reconciliation, quests, economy, anti-cheat runtime or end-to-end server
gameplay has been demonstrated. These require the corresponding source-backed
decoders, initial-state/acknowledgement state machine and original-server
interoperability fixtures. Credential text is restricted to ASCII until the
target Windows code page is explicitly supported. The native static-key
credential transform does not provide authenticated transport security.

Unknown opcodes may be observed as bounded headers but do not change gameplay
state. A malformed **known** layout invalidates the whole composite before any
receive/UI event. Protocol authority remains locked throughout both success and
failure fixture paths.
