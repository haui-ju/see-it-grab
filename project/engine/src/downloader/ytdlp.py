"""Descarga con yt-dlp."""

import logging
import shutil
from pathlib import Path

from .progress import YtdlpLogger, progress_reporter

log = logging.getLogger("seeitgrab")


def download(url: str, folder: Path, step=log.info) -> Path:
    """Recibe un link y devuelve el archivo descargado."""
    import yt_dlp  # se importa aquí para que el ping responda al instante

    step(f"Carpeta de destino: {folder}")
    step(f"ffmpeg: {shutil.which('ffmpeg') or 'NO ENCONTRADO'} · node: {shutil.which('node') or 'NO ENCONTRADO'}")
    step("Analizando el link...")

    def on_postprocess(data: dict) -> None:
        if data["status"] == "started":
            step(f"Procesando: {data['postprocessor']}")

    options = {
        "logger": YtdlpLogger(step),
        "progress_hooks": [progress_reporter(step)],
        "postprocessor_hooks": [on_postprocess],
        "noprogress": True,
        "no_color": True,
        "noplaylist": True,
        "js_runtimes": {"node": {}},
        "socket_timeout": 20,
        "concurrent_fragment_downloads": 8,
        "format": "bv*+ba/b",
        # Mayor resolución primero; a igual resolución, H.264 + AAC (listo para editar).
        "format_sort": ["res", "fps", "vcodec:h264", "acodec:aac"],
        "merge_output_format": "mp4/mkv",
        "windowsfilenames": True,
        "outtmpl": str(folder / "%(title).120B [%(id).40B].%(ext)s"),
    }
    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
    if info.get("_type") == "playlist":
        info = next(entry for entry in info["entries"] if entry)
    return Path(info["requested_downloads"][0]["filepath"])
