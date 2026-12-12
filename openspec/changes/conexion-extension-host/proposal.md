# Proposal

## Why

El mayor riesgo del proyecto es que la extensión no pueda hablar con un script local que descargue de verdad. Hay que probarlo de punta a punta antes de invertir en interfaz o funciones.

## What Changes

- El popup tiene un campo para pegar un link y el botón **Grab**, con los estados "Descargando...", "Grabbed!" y error.
- Script en Python en `project/engine/` que recibe el link por Native Messaging y descarga con yt-dlp en la mejor calidad de video.
- La descarga se guarda en la carpeta `SeeItGrab` dentro de la carpeta de descargas del usuario.
- La extensión tiene un ID fijo, para que el instalador pueda autorizarla sin configuración manual.
- `project/scripts/install.sh` registra el script en Chrome y Vivaldi; `project/scripts/uninstall.sh` lo quita.
- Si el script no está instalado, el popup lo dice y explica qué ejecutar.

Fuera de alcance: porcentaje de progreso, elección de MP3 o calidad (van en `progreso-y-formato`), pruebas en todas las plataformas (`validacion-plataformas`), playlists, historial y sesión del usuario.

## Capabilities

### New Capabilities

- `descarga-por-link`: el usuario entrega un link en la extensión y obtiene el archivo en su equipo, sabiendo si terminó o falló.
- `instalacion-host`: instalar y desinstalar la pieza local que la extensión necesita, y avisar cuando falta.

### Modified Capabilities

Ninguna.

## Impact

- `project/ui/`: popup, background, `wxt.config.ts` (permiso `nativeMessaging` y clave del ID).
- `project/engine/`: script nuevo y sus pruebas.
- Scripts: `project/scripts/install.sh`, `project/scripts/uninstall.sh`.
- Equipo del usuario: el instalador escribe un archivo en `~/.config/<navegador>/NativeMessagingHosts/`.
