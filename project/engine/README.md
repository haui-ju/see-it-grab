# Engine de See It Grab

Script local que descarga con yt-dlp. La extensión se conectará con él por Native Messaging.

Requisitos: [uv](https://docs.astral.sh/uv/), ffmpeg y Node.js.

## Instalar

Desde esta carpeta:

```bash
uv sync
```

## Comprobar

```bash
uv run yt-dlp --version
```

## Pruebas

```bash
uv run python -m unittest discover -s tests -v
```
