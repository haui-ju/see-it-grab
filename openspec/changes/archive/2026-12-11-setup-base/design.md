# Design

## Context

- `app/` es la plantilla `react` de WXT con pnpm. Contiene `entrypoints/background.ts`, `entrypoints/content.ts` (apunta a `google.com`), el popup con un contador, `assets/react.svg` y `public/wxt.svg`.
- `package.json` usa versiones exactas, sin `^`.
- El `.gitignore` está en el root del repositorio.
- No existe `host/`. En la máquina de desarrollo hay Node, pnpm, uv, Python y ffmpeg.

## Goals / Non-Goals

**Goals:**
- Que la extensión compile, pase la revisión de tipos y cargue en Vivaldi con un popup propio.
- Que `host/` instale sus dependencias con un solo comando.

**Non-Goals:**
- Comunicación entre extensión y script.
- Diseño visual definitivo (el estilo está por definir).
- Instalador para usuarios finales.

## Decisions

**Estructura**

```
see-it-grab/
├── app/                  extensión
│   ├── entrypoints/      background.ts, popup/
│   ├── components/ui/    componentes de shadcn
│   ├── lib/              utilidades
│   └── assets/           estilos globales
└── host/                 script de Python
    ├── pyproject.toml
    └── uv.lock
```

**Content script:** se elimina. El botón sobre las páginas llega en el MVP 3 y mantener uno de ejemplo solo pide permisos que no se usan.

**Background:** se conserva vacío, porque el siguiente cambio lo usa para hablar con el script.

**Tailwind CSS v4 como plugin de Vite** (`@tailwindcss/vite`, declarado en `wxt.config.ts`). Alternativa descartada: PostCSS, que necesita más configuración.

**shadcn/ui:** se configura con el alias `@/` que ya define WXT y se agrega solo el componente `button`, para comprobar que funciona. Los demás se agregan cuando se necesiten.

**Motion y Zustand:** se instalan ahora y se usan a partir del cambio de progreso.

**Versiones exactas:** las dependencias nuevas se agregan con `pnpm add -E`, igual que las existentes.

**Python con uv:** `pyproject.toml` con `yt-dlp[default,curl-cffi]` y lockfile. Alternativa descartada: `requirements.txt` con pip, que no fija versiones por sí solo y es más lento.

**Iconos:** se conservan los de la plantilla hasta definir la identidad visual.

## Risks / Trade-offs

- [El CLI de shadcn no reconoce la estructura de WXT] → crear `components.json` y `lib/utils.ts` a mano.
- [`curl-cffi` no tiene paquete para el Python instalado] → fijar en `host/` una versión de Python compatible mediante uv.
- [Los estilos globales de Tailwind cambian el tamaño del popup] → definir un ancho fijo en el popup.
