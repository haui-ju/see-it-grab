import io
import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HOST_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HOST_DIR))

import host  # noqa: E402


def frame(message: dict) -> bytes:
    data = json.dumps(message).encode()
    return struct.pack("=I", len(data)) + data


class ProtocolTest(unittest.TestCase):
    def test_ping_produces_pong_through_the_real_process(self):
        result = subprocess.run(
            [sys.executable, str(HOST_DIR / "host.py")],
            input=frame({"type": "ping"}),
            capture_output=True,
            timeout=20,
        )
        self.assertEqual(result.stdout, frame({"type": "pong"}))

    def test_read_returns_none_when_closed(self):
        self.assertIsNone(host.read_message(io.BytesIO(b"")))


class UrlTest(unittest.TestCase):
    def test_accepts_web_links(self):
        self.assertEqual(host.validate_url(" https://youtu.be/abc "), "https://youtu.be/abc")

    def test_rejects_other_text(self):
        for value in ("hola", "file:///etc/passwd", "https://", "", None):
            with self.subTest(value=value), self.assertRaises(host.InvalidUrl):
                host.validate_url(value)

    def test_invalid_link_answers_error(self):
        sent = []
        host.run_download({"id": "1", "url": "hola"}, sent.append)
        self.assertEqual(sent[-1]["type"], "error")
        self.assertIn("link válido", sent[-1]["message"])


class DownloadDirTest(unittest.TestCase):
    def test_uses_the_system_downloads_folder_whatever_its_name(self):
        with tempfile.TemporaryDirectory() as home:
            config = Path(home) / ".config"
            config.mkdir()
            (Path(home) / "Descargas").mkdir()
            (config / "user-dirs.dirs").write_text('XDG_DOWNLOAD_DIR="$HOME/Descargas"\n')
            env = {"HOME": home, "XDG_CONFIG_HOME": str(config)}
            with mock.patch.dict(os.environ, env):
                os.environ.pop("SEEITGRAB_DIR", None)
                path = host.download_dir()
            self.assertEqual(path, Path(home) / "Descargas" / "SeeItGrab")
            self.assertTrue(path.is_dir())


if __name__ == "__main__":
    unittest.main()
