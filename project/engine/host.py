"""Host de Native Messaging de See It Grab: recibe un link y lo descarga con yt-dlp."""

import json
import logging
import os
import shutil
import struct
import subprocess
import sys
import threading
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path
from urllib.parse import urlparse

_write_lock = threading.Lock()
log = logging.getLogger("seeitgrab")
LOG_FILE = Path(__file__).resolve().parent / "host.log"


class InvalidUrl(ValueError):
    pass


def read_message(stream) -> dict | None:
    """Lee un mensaje: 4 bytes con el largo y luego el JSON. None si se cerró la conexión."""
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


def validate_url(url) -> str:
    if isinstance(url, str):
        url = url.strip()
        parsed = urlparse(url)
        if parsed.scheme in ("http", "https") and parsed.netloc:
            return url
    raise InvalidUrl("Ese no es un link válido. Debe empezar con http:// o https://")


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


def friendly_error(error: Exception) -> str:
    if isinstance(error, InvalidUrl):
        return str(error)
    text = str(error)
    low = text.lower()
    rules = [
        (("private", "log in", "login", "sign in", "cookies"),
         "Este video pide iniciar sesión. Todavía no está soportado."),
        (("unsupported url",), "Esa página no es compatible."),
        (("unavailable", "not available", "404"), "El video no está disponible o fue eliminado."),
        (("timed out", "name resolution", "connection", "network"),
         "Problema de conexión. Revisa tu internet."),
    ]
    for needles, message in rules:
        if any(needle in low for needle in needles):
            return message
    return "No se pudo descargar: " + text.replace("ERROR: ", "")[:200]


class YtdlpLogger:
    """Pasa los mensajes de yt-dlp a nuestro registro."""

    def __init__(self, step):
        self.step = step

    def debug(self, message: str) -> None:
        # yt-dlp manda aquí tanto sus pasos normales como el detalle interno.
        if not message.startswith("[debug] "):
            self.step(message)

    def info(self, message: str) -> None:
        self.step(message)

    def warning(self, message: str) -> None:
        self.step(f"AVISO: {message}")

    def error(self, message: str) -> None:
        self.step(message)


def progress_reporter(step):
    """Anota el avance cada 10 % de cada archivo (video y audio van por separado)."""
    last: dict[str, int] = {}

    def hook(data: dict) -> None:
        name = Path(data.get("filename", "")).name
        if data["status"] == "downloading":
            total = data.get("total_bytes") or data.get("total_bytes_estimate")
            if not total:
                return
            tens = int(data.get("downloaded_bytes", 0) * 10 / total)
            if tens > last.get(name, -1):
                last[name] = tens
                speed = data.get("speed")
                rate = f" a {speed / 1_048_576:.1f} MB/s" if speed else ""
                step(f"{min(tens * 10, 100)}% de {total / 1_048_576:.1f} MB{rate}")
        elif data["status"] == "finished":
            step(f"Parte descargada: {name}")

    return hook


def download(url: str, step=log.info) -> Path:
    import yt_dlp  # se importa aquí para que el ping responda al instante

    folder = download_dir()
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


def run_download(message: dict, send) -> None:
    item = message.get("id")
    started = time.monotonic()

    def step(text: str) -> None:
        """Cada paso va al archivo de registro y a la consola de la extensión."""
        log.info(text)
        send({"type": "log", "id": item, "message": text})

    try:
        step(f"Link recibido: {message.get('url')}")
        path = download(validate_url(message.get("url")), step)
        size = path.stat().st_size / 1_048_576
        step(f"LISTO en {time.monotonic() - started:.1f} s: {path.name} ({size:.1f} MB)")
        send({"type": "done", "id": item, "file": path.name})
    except Exception as error:
        step(f"ERROR: {error}")
        log.debug("Detalle del error", exc_info=True)
        send({"type": "error", "id": item, "message": friendly_error(error)})


def handle(message: dict, send) -> None:
    kind = message.get("type")
    if kind == "ping":
        send({"type": "pong"})
    elif kind == "download":
        threading.Thread(target=run_download, args=(message, send), daemon=True).start()


def main() -> None:
    # stdout es el canal con el navegador: lo apartamos y todo lo demás
    # (prints de librerías, salida de ffmpeg) va a stderr.
    channel = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s  %(message)s",
        datefmt="%H:%M:%S",
        handlers=[
            RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=1, encoding="utf-8"),
            logging.StreamHandler(sys.stderr),
        ],
    )

    def send(message: dict) -> None:
        write_message(channel, message)

    while (message := read_message(sys.stdin.buffer)) is not None:
        handle(message, send)


if __name__ == "__main__":
    main()
