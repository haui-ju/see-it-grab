import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from downloader import InvalidUrl, download_dir, validate_url  # noqa: E402


class UrlTest(unittest.TestCase):
    def test_accepts_web_links(self):
        self.assertEqual(validate_url(" https://youtu.be/abc "), "https://youtu.be/abc")

    def test_rejects_other_text(self):
        for value in ("hola", "file:///etc/passwd", "https://", "", None):
            with self.subTest(value=value), self.assertRaises(InvalidUrl):
                validate_url(value)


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
                path = download_dir()
            self.assertEqual(path, Path(home) / "Descargas" / "SeeItGrab")
            self.assertTrue(path.is_dir())


if __name__ == "__main__":
    unittest.main()
