# Benchmark de descargadores

Revisado el 11 de diciembre de 2026. Muchas fuentes son blogs de la competencia, así que los límites y precios pueden haber cambiado. Solo Stacher se probó directamente.

## Las principales

| App | Tipo | Lo bueno | Lo malo |
|---|---|---|---|
| Video DownloadHelper | Extensión | Detecta videos en la propia página | Esperas de 2 h si no pagas, quejas de que dejó de detectar YouTube, descargas que se cortan |
| 4K Video Downloader Plus | Escritorio, de pago | Fácil, buena nota general | Límite diario gratis, licencias antiguas que no pasan a la versión nueva, tope de activaciones |
| SnapDownloader | Escritorio, de pago | Soporta muchos sitios | Errores de descarga, soporte que no responde, precio confuso |
| JDownloader | Escritorio, gratis | Muy potente con descargas masivas | Quejas por publicidad en el instalador; en mayo de 2026 suplantaron algunos instaladores con malware |
| Cobalt | Web | Limpia y sin complicaciones | YouTube no funciona bien en la web principal, sin playlists |
| Y2mate, SaveFrom y clones | Web | No se instala nada | Pop-ups, botones falsos, riesgo de malware |
| Parabolic | Escritorio, libre | Gratis, descargas simultáneas, subtítulos | Nombres de archivo demasiado largos en Facebook, problemas con su extensión, videos con restricción de edad |
| Stacher | Escritorio, gratis | Expone casi todo yt-dlp | Si falla, se reintenta a mano |
| Seal | Android, libre | Interfaz limpia, sin suscripciones, modo simple y avanzado | Solo Android |

También hay varios proyectos en GitHub con la misma arquitectura (extensión + yt-dlp local). La diferencia tiene que estar en la experiencia.

## Quejas de usuarios y cómo las cubrimos

| Queja | Respuesta de See It Grab |
|---|---|
| "Me obligan a pagar o esperar" | Gratis y sin límites |
| "Está lleno de anuncios y botones falsos" | Cero anuncios, todo local |
| "Dejó de funcionar" | El motor se actualiza solo, en segundo plano |
| "Se corta a la mitad" | Reintento y reanudación automática |
| "El video salió sin audio" | Unir siempre y verificar el audio |
| "El error no dice nada" | Mensajes claros con qué hacer |
| "No baja videos restringidos o privados" | Usar la sesión del usuario, con permiso |
| "Falla por el nombre del archivo" | Nombres cortos y limpios |
| "No baja playlists" | Playlists con selección |
| "No sé si el instalador es seguro" | Código abierto y verificación de descargas |

## Stacher, vista por vista

Probado con la versión 7.1.9. La Biblioteca (de pago) no se probó.

| Vista | Lo bueno | Lo malo | En See It Grab |
|---|---|---|---|
| Inicio | Una barra grande, se entiende al instante | La calidad sale cortada ("Best Qu") y las opciones son iconos sin texto | Misma idea de barra, opciones con nombre |
| Al dar Enter | Es inmediato | Descarga sin mostrar nada | Vista previa y el usuario decide |
| Calidad | Interruptor de solo audio | Lista genérica elegida antes de ver el video, sin tamaños | Solo las calidades reales, con su peso |
| Descargando | Tarjeta con miniatura y barra | Textos confusos: "Complete - 2 downloaded", "NA" | Mensajes claros |
| Lista | Tabla ordenada con buscador | Columnas vacías al terminar | Abrir, Carpeta, Editar |
| Menú de cada video | Muy completo | Escondido tras un icono | Acciones principales a la vista |
| Recortar | Lo mejor: vista previa, línea de tiempo, varios cortes | Hay que activarlo antes de pegar el link | Botón en la vista previa |
| Suscripciones | Explica para qué sirve | Exige crear antes una "configuración" | Seguir un canal en un paso |
| Ajustes | Por secciones, modo claro y oscuro | Más de 14 secciones, lenguaje técnico | Pocas secciones y un "Avanzado" |

## Motores

| Motor | Qué aporta | Decisión |
|---|---|---|
| yt-dlp | Video y audio | Principal |
| gallery-dl | Fotos y carruseles | MVP 3 |
| Streamlink | Transmisiones en vivo | Idea para después |
| N_m3u8DL-RE | Streams sueltos de páginas poco comunes | Solo si hace falta |
| aria2c | Descarga un archivo con varias conexiones | Fuera por ahora: complica la barra de progreso y yt-dlp ya baja en paralelo |

## Funciones tomadas del mercado

| Función | Origen | Cuándo |
|---|---|---|
| Presets | Stacher | MVP 2 |
| Modo simple y avanzado | Seal | MVP 2 |
| Subtítulos | Parabolic y usuarios en GitHub | MVP 2 |
| Botón sobre el video | Video DownloadHelper | MVP 3 |
| Clic derecho para descargar | Otras extensiones | MVP 3 |
| Recorte con línea de tiempo | Stacher | MVP 4 |
| Biblioteca y suscripciones | Stacher | Más adelante |

## En qué podemos ganar

| Ventaja | Cómo |
|---|---|
| Nunca te deja tirado | Reintenta, se actualiza sola y explica qué pasó |
| Descargar y editar en el mismo sitio | Editor rápido integrado |
| Interfaz bonita sin pagar | Tan fácil como las de pago, tan libre como las de código abierto |

## Fuentes

- [Reseñas de Video DownloadHelper](https://addons.mozilla.org/en-US/firefox/addon/video-downloadhelper/reviews/?score=2)
- [4K Video Downloader en Trustpilot](https://www.trustpilot.com/review/4kdownload.com)
- [Límites de 4K Video Downloader](https://chipp.in/software/windows/4k-video-downloader-review/)
- [SnapDownloader en Trustpilot](https://www.trustpilot.com/review/snapdownloader.com)
- [Incidente de JDownloader](https://www.techradar.com/pro/security/top-download-manager-jdownloader-hacked-installers-replaced-with-dangerous-malware)
- [Cobalt y YouTube](https://yt320mp3.com/cobalt-youtube-not-working)
- [Riesgos de Y2mate](https://vidferry.com/blog/is-y2mate-safe/)
- [Issues de Parabolic](https://github.com/NickvisionApps/parabolic/issues)
- [Comparativa de interfaces de yt-dlp](https://viralmint.net/blog/best-yt-dlp-gui/)
- [Seal](https://www.androidpolice.com/seal-youtube-instagram-tik-tok-downloader/)
- [Stacher](https://stacher.io)
- [Alternativas a yt-dlp](https://ytdlp.org/guides/yt-dlp-alternatives)
