# Tasks

## 1. Script local

- [x] 1.1 Implementar la lectura y escritura de mensajes de Native Messaging con `stdout` reservado, y responder a `ping`; verificar con una prueba que un mensaje de entrada produce `pong`
- [x] 1.2 Validar el link y resolver la carpeta `SeeItGrab`; verificar con pruebas que se rechaza un texto que no es link y que se usa la carpeta de descargas del sistema
- [x] 1.3 Implementar `download` con yt-dlp, respondiendo `done` o `error` con un mensaje en español; verificar descargando un video real y comprobando con `ffprobe` que tiene video y audio
- [x] 1.4 Documentar en `project/engine/README.md` cómo ejecutar las pruebas; verificar que el comando funciona tal cual

## 2. Instalador

- [x] 2.1 Generar la clave de la extensión, ponerla en `wxt.config.ts` con el permiso `nativeMessaging`; verificar la clave y el permiso en el `manifest.json` compilado
- [x] 2.2 Escribir `project/scripts/install.sh` (requisitos, `uv sync`, `project/engine/run.sh`, registro en Chrome y Vivaldi) y agregar `project/engine/run.sh` al `.gitignore`; verificar en un directorio de prueba que los manifiestos quedan correctos y que `run.sh` responde a `ping`
- [x] 2.3 Escribir `project/scripts/uninstall.sh`; verificar en el directorio de prueba que quita los manifiestos y no toca las descargas

## 3. Extensión

- [x] 3.1 Implementar en `background.ts` la conexión con el script y el estado de la descarga; verificar que `pnpm compile` pasa
- [x] 3.2 Hacer el popup con campo de link, botón Grab y los estados descargando, "Grabbed!", error e instalación pendiente; verificar que `pnpm compile` y `pnpm build` pasan
- [x] 3.3 Documentar en `README.md` del root cómo instalar y cargar la extensión; verificar que los pasos coinciden con los scripts
- [x] 3.4 Registrar cada paso de la descarga en `project/engine/host.log` y en la consola de la extensión; verificar con una descarga real que aparecen análisis, avance y resultado

## 4. Verificación final

- [ ] 4.1 Ejecutar `project/scripts/install.sh`, recargar la extensión en Vivaldi y descargar un video de YouTube desde el popup (lo verifica el usuario)
- [ ] 4.2 Cerrar el popup durante la descarga de un video largo, volver a abrirlo y comprobar que sigue y termina (lo verifica el usuario)
