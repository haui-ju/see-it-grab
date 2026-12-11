# Tasks

## 1. Limpiar la plantilla

- [x] 1.1 Eliminar `entrypoints/content.ts`, `assets/react.svg`, `public/wxt.svg` y `entrypoints/popup/App.css`; verificar que no queden referencias a ellos
- [x] 1.2 Reemplazar el popup por uno mínimo en español que muestre "See It Grab" y dejar `background.ts` sin el mensaje de ejemplo; verificar que `pnpm compile` pasa
- [x] 1.3 Poner nombre y descripción de la extensión en `wxt.config.ts` y `package.json`, y el idioma y título del popup en `index.html`; verificar los valores en el `manifest.json` generado por `pnpm build`

## 2. Herramientas de interfaz

- [x] 2.1 Instalar y configurar Tailwind CSS con `pnpm add -E`; verificar que una clase de utilidad aparece aplicada en el CSS compilado
- [x] 2.2 Configurar shadcn/ui, agregar el componente `button` y usarlo en el popup; verificar que `pnpm compile` y `pnpm build` pasan
- [x] 2.3 Instalar Motion y Zustand con versiones exactas; verificar que aparecen sin `^` en `package.json`

## 3. Proyecto de Python

- [x] 3.1 Crear `host/` con `pyproject.toml` y yt-dlp usando uv; verificar que `uv run yt-dlp --version` responde dentro de `host/`
- [x] 3.2 Agregar al `.gitignore` del root las entradas de Python (`.venv`, `__pycache__`); verificar con `git check-ignore` que `host/.venv` se ignora
- [x] 3.3 Escribir `host/README.md` con el comando para instalar; verificar que el comando documentado funciona tal cual

## 4. Verificación final

- [x] 4.1 Ejecutar `pnpm install`, `pnpm compile` y `pnpm build` sin errores
- [x] 4.2 Cargar `app/.output/chrome-mv3` en Vivaldi y comprobar que el popup abre y muestra "See It Grab" (lo verifica el usuario)
