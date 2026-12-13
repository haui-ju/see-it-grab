import io
import json
import struct
import subprocess
import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))

from messaging import read_message, run_download  # noqa: E402


def frame(message: dict) -> bytes:
    data = json.dumps(message).encode()
    return struct.pack("=I", len(data)) + data


class ProtocolTest(unittest.TestCase):
    def test_ping_produces_pong_through_the_real_process(self):
        result = subprocess.run(
            [sys.executable, str(SRC / "main.py")],
            input=frame({"type": "ping"}),
            capture_output=True,
            timeout=20,
        )
        self.assertEqual(result.stdout, frame({"type": "pong"}))

    def test_read_returns_none_when_closed(self):
        self.assertIsNone(read_message(io.BytesIO(b"")))


class RouterTest(unittest.TestCase):
    def test_invalid_link_answers_error(self):
        sent = []
        run_download({"id": "1", "url": "hola"}, sent.append)
        self.assertEqual(sent[-1]["type"], "error")
        self.assertIn("link válido", sent[-1]["message"])


if __name__ == "__main__":
    unittest.main()
