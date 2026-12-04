"""RAN TCP NET_MSG_GENERIC read-only framing; original s_NetGlobal.h.

DWORD size, 32-bit EMNET_MSG opcode, 8-byte LE header.
NET_DATA_BUFSIZE=6144; NET_MSG_COMPRESS=170; source RcvMsgBuffer.cpp.
This does not authenticate, decompress, decrypt or transmit any game messages.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import struct

HEADER_LENGTH = 8
MAX_FRAME = 6144
MAX_PENDING = 16384
NET_MSG_COMPRESS = 170
KNOWN_HEADER_TYPES = {
    100: "NET_MSG_VERSION_OK",
    110: "NET_MSG_VERSION_INFO",
    120: "NET_MSG_VERSION_REQ",
    130: "NET_MSG_REQ_CRYT_KEY",
    140: "NET_MSG_SND_CRYT_KEY",
    141: "NET_MSG_RANDOM_NUM",
    153: "NET_MSG_HEARTBEAT_SERVER_REQ",
    154: "NET_MSG_HEARTBEAT_SERVER_ANS",
    160: "NET_MSG_HEARTBEAT_CLIENT_REQ",
    161: "NET_MSG_HEARTBEAT_CLIENT_ANS",
    NET_MSG_COMPRESS: "NET_MSG_COMPRESS",
}


class FrameError(ValueError):
    pass


@dataclass(frozen=True)
class WireFrame:
    byte_length: int
    opcode: int
    _raw_body: bytes = field(repr=False)

    def safe_metadata(self) -> dict[str, int | bool | str]:
        return {
            "bytes": self.byte_length,
            "opcode": self.opcode,
            "opcode_label": KNOWN_HEADER_TYPES.get(self.opcode, "UNMAPPED"),
            "compressed_wrapper": self.opcode == NET_MSG_COMPRESS,
            "protocol_verified": False,
        }


class Framer:
    def __init__(self) -> None:
        self._pending = bytearray()
        self.total_frames = 0

    @property
    def buffered_bytes(self) -> int:
        return len(self._pending)

    def clear(self) -> None:
        self._pending.clear()

    def feed(self, chunk: bytes) -> list[WireFrame]:
        if len(self._pending) + len(chunk) > MAX_PENDING:
            self.clear()
            raise FrameError("Receive pending cap exceeded")
        self._pending.extend(chunk)
        frames: list[WireFrame] = []
        while len(self._pending) >= HEADER_LENGTH:
            length, opcode = struct.unpack_from("<II", self._pending)
            if not HEADER_LENGTH <= length <= MAX_FRAME:
                self.clear()
                raise FrameError("Invalid NET_MSG_GENERIC size %d" % length)
            if length > len(self._pending):
                break
            raw = bytes(self._pending[HEADER_LENGTH:length])
            del self._pending[:length]
            frames.append(WireFrame(byte_length=length, opcode=opcode, _raw_body=raw))
            self.total_frames += 1
        return frames


def check_compression_envelope(frame: WireFrame) -> dict[str, bool | str]:
    """NET_COMPRESS bool and C++ padding; LZO or concatenated payload BLOCKED."""
    if frame.opcode != NET_MSG_COMPRESS:
        return {"is_wrapper": False, "state": "NOT_COMPRESSED"}
    if len(frame._raw_body) < 4:
        raise FrameError("NET_COMPRESS shorter than candidate 12-byte struct")
    flag = frame._raw_body[0]
    if flag not in (0, 1):
        raise FrameError("Invalid NET_COMPRESS flag")
    return {"is_wrapper": True, "compressed": bool(flag),
            "state": "BLOCKED_LZO_OR_COMBINED_READER_UNVERIFIED"}



def unpack_uncompressed_wrapper(frame: WireFrame) -> list[WireFrame]:
    """Original NET_COMPRESS bool=false = 12-byte envelope + packed frames.

    A CSendMsgBuffer compression failure sends a NET_COMPRESS envelope with
    bool false; RcvMsgBuffer.cpp removes sizeof(NET_COMPRESS) before reading
    contained NET_MSG_GENERIC packets. Does NOT handle bool true / LZO.

    Never recursively unpack nested wrappers or accept partial child frames.
    """
    info = check_compression_envelope(frame)
    if not info["is_wrapper"]:
        raise FrameError("Not a NET_COMPRESS envelope")
    if info["compressed"]:
        raise FrameError("LZO compressed payload intentionally unsupported")
    stream = frame._raw_body[4:]
    if not stream:
        raise FrameError("Empty composite NET_COMPRESS body")
    child_reader = Framer()
    children = child_reader.feed(stream)
    if child_reader.buffered_bytes:
        raise FrameError("Incomplete NET_MSG_GENERIC in composite body")
    if not children or any(child.opcode == NET_MSG_COMPRESS for child in children):
        raise FrameError("Nested/empty compressed wrapper unsupported")
    return children
