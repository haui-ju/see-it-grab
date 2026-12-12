# Roadmap

El detalle de cada decisión está en [SOLUTIONS.md](SOLUTIONS.md).

## Fase 0: prueba técnica

Objetivo: comprobar que lo arriesgado funciona antes de construir los MVPs.

| # | Change | Qué logra | Qué incluye | Propose | Apply | Archive |
|---|---|---|---|---|---|---|
| 0 | `setup-base` | Proyecto limpio y con todo instalado | Limpiar la plantilla de WXT · Tailwind, shadcn/ui, Motion y Zustand · proyecto de Python con yt-dlp | ✅ | ✅ | ✅ |
| 1 | `conexion-extension-host` | Pegas un link y baja el archivo | Popup con link y Grab · script en Python · Native Messaging · instalador · registros | ✅ | 🟡 falta tu prueba | ⬜ |
| 2 | `progreso-y-formato` | Ves el avance y eliges video o MP3 | Barra de progreso · errores claros · video o MP3 | ⬜ | ⬜ | ⬜ |
| 3 | `validacion-plataformas` | Funciona en todas las plataformas | Probar YouTube, Shorts, YouTube Music, Instagram, Facebook, X y TikTok · corregir lo que falle · anotar cuáles piden sesión | ⬜ | ⬜ | ⬜ |

✅ hecho · 🟡 en curso · ⬜ pendiente

## MVPs: entregables

Cada uno entrega algo que ya se puede usar.

| MVP | Valor que entrega | Entregables | Estado |
|---|---|---|---|
| 1. Un link | Ya puedes usarlo a diario | Vista previa antes de descargar · calidades reales con tamaño y MP3 · link de la pestaña actual · progreso · verificación de audio · nombres limpios · errores claros · actualización del motor en segundo plano · popup y pestaña completa · instalador Linux verificado | ⬜ |
| 2. Muchos links | Descargas en cantidad sin vigilar | Varios links · playlists · cola · modo adaptativo · reintento y reanudación · historial · presets · subtítulos (si el video tiene) · Ctrl+Enter · acciones al terminar · modo claro y oscuro · modo simple y avanzado | ⬜ |
| 3. Un clic | Descargas sin salir de la página | Botón flotante sobre videos y shorts · menú de calidad · clic derecho → Grab · fotos y carruseles · contenido privado con tu sesión | ⬜ |
| 4. Editor rápido | Retocas sin abrir otro programa | Recorte con línea de tiempo · crop · velocidad · formatos 9:16, 1:1, 4:5, 16:9 · fondo negro o desenfocado · preset para WhatsApp | ⬜ |
| 5. Ampliar | Llegas a más sitios y personas | Spotify (vía YouTube Music) · Dailymotion, SoundCloud, Reddit, Pinterest, Vimeo, Twitch · instalador para Windows | ⬜ |
| 6. Idiomas | La usa gente de otros idiomas | Interfaz traducida · selector de idioma | ⬜ |
