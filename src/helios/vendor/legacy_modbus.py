"""Vendored copy of the legacy Modbus client. Upstream: example-vendor/modbus."""

from __future__ import annotations

import struct

# TODO: upstream this patch once the vendor releases 3.x
FRAME_HEADER = b"\x00\x01"


def decode_frame(payload: bytes) -> dict:
    # FIXME: validate the CRC before decoding
    if len(payload) < 8:
        return {}
    address, value = struct.unpack(">HH", payload[2:6])
    return {"address": address, "value": value}


def encode_read(address: int, count: int) -> bytes:
    # HACK: hardcodes unit 1 like the vendor sample
    return FRAME_HEADER + struct.pack(">HH", address, count)
