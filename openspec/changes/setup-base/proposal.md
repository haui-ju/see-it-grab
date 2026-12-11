# Proposal

## Why

`app/` todavía es la plantilla de ejemplo de WXT (contador, logos y un content script para Google) y no existe el proyecto de Python. Antes de conectar la extensión con el motor de descarga hace falta una base limpia y con las dependencias instaladas.

## What Changes

- Quitar el código y los recursos de ejemplo de la plantilla.
- Dejar un popup mínimo propio, en español, con el nombre "See It Grab".
- Poner el nombre y la descripción reales de la extensión.
- Instalar y configurar las herramientas de interfaz: Tailwind CSS, shadcn/ui, Motion y Zustand.
- Crear `host/`, el proyecto de Python gestionado con uv, con yt-dlp instalado.
- Ignorar en git los archivos generados por Python.

Fuera de alcance: Native Messaging, el ID fijo de la extensión, el instalador y cualquier descarga desde la extensión (van en `conexion-extension-host`).

## Capabilities

### New Capabilities

Ninguna. Es preparación del proyecto y no define comportamiento nuevo del sistema, por eso el cambio declara `skip_specs: true`.

### Modified Capabilities

Ninguna.

## Impact

- `app/`: se eliminan archivos de la plantilla; cambian `package.json`, `wxt.config.ts` y el popup.
- `host/`: carpeta nueva.
- `.gitignore` del root: entradas nuevas.
- Dependencias nuevas en `app/` y en `host/`, con versiones exactas.
