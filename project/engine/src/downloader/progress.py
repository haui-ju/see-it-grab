"""Convierte lo que cuenta yt-dlp en pasos legibles."""

from pathlib import Path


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
