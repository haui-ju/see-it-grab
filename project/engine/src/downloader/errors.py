"""Validación del link y errores en mensajes claros."""

from urllib.parse import urlparse


class InvalidUrl(ValueError):
    pass


def validate_url(url) -> str:
    if isinstance(url, str):
        url = url.strip()
        parsed = urlparse(url)
        if parsed.scheme in ("http", "https") and parsed.netloc:
            return url
    raise InvalidUrl("Ese no es un link válido. Debe empezar con http:// o https://")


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
