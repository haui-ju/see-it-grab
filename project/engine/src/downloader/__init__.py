"""Caja negra de descargas: desde fuera solo se usa lo que se exporta aquí."""

from .errors import InvalidUrl, friendly_error, validate_url
from .folder import download_dir
from .ytdlp import download

__all__ = ["InvalidUrl", "download", "download_dir", "friendly_error", "validate_url"]
