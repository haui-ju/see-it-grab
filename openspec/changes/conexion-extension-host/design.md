# Design

## Context

- `project/ui/` tiene un popup con un botón desactivado y un `background.ts` vacío.
- `project/engine/` es un proyecto de uv con yt-dlp, sin código.
- Las carpetas `NativeMessagingHosts` de Chrome y Vivaldi existen y están vacías.
- Node está instalado con nvm, así que no está en el `PATH` que reciben los programas lanzados por el navegador. yt-dlp lo necesita para YouTube.

## Goals / Non-Goals

**Goals:**
- Probar el camino completo popup → background → script → archivo.
- Un protocolo que el siguiente cambio pueda ampliar con progreso sin rehacerlo.

**Non-Goals:**
- Instalador para usuarios sin el repositorio clonado.
- Varias descargas simultáneas.

## Decisions

**El background es dueño de la conexión.** Abre el puerto con `connectNative`, guarda el estado de la descarga y el popup solo lo consulta. Alternativa descartada: conectar desde el popup, porque al cerrarlo se corta la descarga.

**Mensajes JSON con un campo `type` y un `id` por descarga.**

| Dirección | Mensaje |
|---|---|
| Extensión → script | `{type: "ping"}` |
| Extensión → script | `{type: "download", id, url}` |
| Script → extensión | `{type: "pong"}` |
| Script → extensión | `{type: "done", id, file}` |
| Script → extensión | `{type: "error", id, message}` |

**`stdout` reservado para el protocolo.** Todo lo que impriman yt-dlp o ffmpeg se redirige a `stderr`; un solo byte extra rompe la comunicación.

**yt-dlp usado como librería**, no como comando: evita construir argumentos a partir del link y da errores como excepciones. Prioridad de formato: mayor resolución y, a igual resolución, H.264 + AAC en MP4.

**ID fijo mediante la clave pública `key` en el manifest.** Alternativa descartada: pedir al usuario que copie el ID.

**El instalador apunta al repositorio.** Ejecuta `uv sync` en `project/engine/` y genera `project/engine/run.sh` con las rutas de Node y ffmpeg detectadas; el manifiesto del navegador apunta a ese archivo. Alternativa descartada por ahora: copiar a `~/.local/share`, útil para distribuir pero estorba al desarrollar. Si se mueve la carpeta del proyecto, hay que ejecutar el instalador otra vez.

## Risks / Trade-offs

- [El navegador no hereda el `PATH` y no encuentra Node] → `run.sh` fija las rutas.
- [El navegador suspende el background durante una descarga larga] → el puerto nativo abierto lo mantiene activo; se verifica con un video largo.
- [Sin porcentaje, una descarga larga parece detenida] → se muestra "Descargando..." y el porcentaje llega en el siguiente cambio.
- [`project/engine/run.sh` contiene rutas del equipo] → se agrega al `.gitignore`.
