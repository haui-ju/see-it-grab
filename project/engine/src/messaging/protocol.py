"""Formato de Native Messaging: 4 bytes con el largo y luego el JSON."""

import json
import struct
import threading

_write_lock = threading.Lock()


def read_message(stream) -> dict | None:
    """Lee un mensaje. None si se cerró la conexión."""
    header = stream.read(4)
    if len(header) < 4:
        return None
    (length,) = struct.unpack("=I", header)
    return json.loads(stream.read(length))


def write_message(stream, message: dict) -> None:
    data = json.dumps(message).encode()
    with _write_lock:
        stream.write(struct.pack("=I", len(data)) + data)
        stream.flush()
