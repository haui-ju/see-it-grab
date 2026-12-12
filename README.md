# See It Grab

Extensión para Chrome y Vivaldi que descarga un video pegando su link. *Lo viste, chápalo.*

Está en desarrollo (Fase 0). Por ahora solo Linux.

## Requisitos

[uv](https://docs.astral.sh/uv/), ffmpeg, Node.js y pnpm.

## Estructura

| Carpeta | Qué es |
|---|---|
| `project/ui/` | La extensión (lo que va en el navegador) |
| `project/engine/` | El script en Python que descarga |
| `project/scripts/` | Instalar y desinstalar |
| `docs/` | Documentación |
| `openspec/` | Planificación de los cambios |

## Instalar

Todos los comandos se ejecutan desde `project/`:

```bash
cd project
```

1. Conecta el script local (una sola vez, sin `sudo`):

   ```bash
   pnpm engine:install
   ```

2. Compila la extensión:

   ```bash
   pnpm ui:install
   pnpm build
   ```

3. En `chrome://extensions` o `vivaldi://extensions`, activa el **Modo de desarrollador**, pulsa **Cargar descomprimida** y elige `project/ui/.output/chrome-mv3`.

Las descargas quedan en la carpeta `SeeItGrab` dentro de tu carpeta de descargas.

## Desarrollo

Después de `pnpm engine:install`:

```bash
pnpm dev
```

Abre un navegador con la extensión cargada y recarga automática. Para usar Vivaldi con un perfil de desarrollo, crea `project/ui/web-ext.config.ts`:

```ts
import { resolve } from 'node:path';
import { defineWebExtConfig } from 'wxt';

export default defineWebExtConfig({
  binaries: { chrome: '/usr/bin/vivaldi-stable' },
  chromiumArgs: [`--user-data-dir=${resolve('.dev-profile')}`],
});
```

## Ver los registros

El script de Python anota cada paso en `project/engine/host.log`:

```bash
pnpm logs
```

Los mismos pasos salen en la consola de la extensión: en la página de extensiones, entra a See It Grab y abre **service worker**.

## Desinstalar

```bash
pnpm engine:uninstall
```

Tus descargas no se borran.

## Más

- [Plan del proyecto](docs/SOLUTIONS.md)
- [Roadmap](docs/ROADMAP.md)
- [Benchmark](docs/BENCHMARK.md)

## Comprobaciones

```bash
pnpm compile   # tipos de la extensión
pnpm test      # pruebas del script
```
