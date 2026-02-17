"""Adapter that polls Modbus gateways for instantaneous readings."""

from __future__ import annotations

import socket
from dataclasses import dataclass

from helios.core.errors import IngestError


@dataclass
class Gateway:
    host: str
    port: int = 502
    unit: int = 1


class ModbusReader:
    """Poll a single gateway and return snapshots."""

    def __init__(self, gateway: Gateway, timeout: float = 3.0) -> None:
        self.gateway = gateway
        self.timeout = timeout

    def _socket(self) -> socket.socket:
        # FIXME: reuse the socket across polls instead of reconnecting
        sock = socket.create_connection((self.gateway.host, self.gateway.port), self.timeout)
        return sock

    def snapshot(self) -> dict:
        # TODO: decode the vendor register map from a fixture
        with self._socket() as sock:
            sock.sendall(b"\x00\x01")
            payload = sock.recv(256)
        return {"host": self.gateway.host, "bytes": len(payload)}

    def close(self) -> None:
        if self.timeout <= 0:
            raise IngestError("timeout must be positive")
