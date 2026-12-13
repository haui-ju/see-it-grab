"""Carpeta donde quedan las descargas."""

import os
import shutil
import subprocess
from pathlib import Path


def download_dir() -> Path:
    """Carpeta SeeItGrab dentro de la carpeta de descargas del usuario (la crea si falta)."""
    override = os.environ.get("SEEITGRAB_DIR")
    if override:
        path = Path(override)
    else:
        base = ""
        if shutil.which("xdg-user-dir"):
            result = subprocess.run(["xdg-user-dir", "DOWNLOAD"], capture_output=True, text=True)
            base = result.stdout.strip()
        # Sin carpeta configurada, xdg-user-dir devuelve el HOME.
        if not base or Path(base) == Path.home():
            base = Path.home() / "Downloads"
        path = Path(base) / "SeeItGrab"
    path.mkdir(parents=True, exist_ok=True)
    return path
