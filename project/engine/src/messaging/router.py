"""Decide qué hacer con cada mensaje de la extensión."""

import logging
import threading
import time

from downloader import download, download_dir, friendly_error, validate_url

log = logging.getLogger("seeitgrab")


def run_download(message: dict, send) -> None:
    item = message.get("id")
    started = time.monotonic()

    def step(text: str) -> None:
        """Cada paso va al archivo de registro y a la consola de la extensión."""
        log.info(text)
        send({"type": "log", "id": item, "message": text})

    try:
        step(f"Link recibido: {message.get('url')}")
        url = validate_url(message.get("url"))
        path = download(url, download_dir(), step)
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
