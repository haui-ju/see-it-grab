# See It Grab

Extensión para descargar video y audio pegando un link.

**Estado:** en planificación. Lo siguiente es la Fase 0 (prueba técnica).

Ver también el [benchmark de otras apps](BENCHMARK.md).

## Nombre

| Dónde | Cómo se escribe |
|---|---|
| Nombre visible | See It Grab |
| Repo y carpeta | `see-it-grab` |
| Botón sobre los videos | Grab |
| Al terminar | Grabbed! |
| Eslogan | Lo viste, chápalo |

## Soluciones acordadas

| Tema | Solución |
|---|---|
| Qué es | Extensión de navegador para descargar video y audio |
| Distribución | GitHub, en modo desarrollador (sin Web Store) |
| Motor | Script local con Native Messaging, sin servidor |
| Instalación | Un instalador una sola vez (Linux primero, Windows después) |
| Interfaz | Popup para lo rápido y pestaña completa para trabajar cómodo |
| Calidad | Todas las disponibles, la más alta arriba; se marcan las listas para editar |
| Velocidad | Fragmentos en paralelo, unión sin recodificar y GPU al convertir |
| Anti-bloqueo | Modo adaptativo de 1 a 3 descargas, con pausas y avisos claros |
| Playlists | Configuración general, excepciones por video y selección |
| Historial | Recientes con acceso al archivo; antiguos solo con link y datos |
| Spotify | Se avisa que no se puede y se ofrecen coincidencias de YouTube Music |
| Flujo de descarga | Enter busca y muestra la vista previa; solo descarga al pulsar Grab |
| Subtítulos | Se ofrecen solo cuando el video los tiene |
| Contenido privado | Con la sesión del usuario y su permiso |
| Navegadores | Chrome y Vivaldi |
| Carpeta de descargas | La elige el usuario; por defecto `SeeItGrab` dentro de su carpeta de descargas, se llame como se llame |
| Idioma | Español; otros idiomas en el MVP 6, con los textos separados del código desde el MVP 1 |
| Estilo visual | Por definir; en la Fase 0 la interfaz es simple |

## Flujo: pegar, ver, decidir

| Paso | Qué pasa |
|---|---|
| 1. Pegar y dar Enter | Aparecen miniatura y título primero, luego las calidades |
| 2. Elegir | Video o MP3, calidad y subtítulos (si el video tiene) |
| 3. Grab | Descarga; Recortar y Editar quedan a mano |
| Atajo: Ctrl+Enter | Descarga directa con el preset elegido, sin vista previa |
| Varios links o playlist | La vista previa se convierte en una lista con casillas |

## Interfaz

| Elemento | Cómo es |
|---|---|
| Barra principal | Grande, con las opciones escritas con texto |
| Calidades | Solo las que el video tiene, con su tamaño |
| Presets | "Para editar", "Para WhatsApp", "Solo música" |
| Al terminar | Abrir, ver en carpeta y editar a la vista |
| Tema | Claro y oscuro |
| Modos | Simple por defecto; avanzado aparte |

## Fiabilidad

| Mejora | Qué problema evita |
|---|---|
| Reintento y reanudación automática | Descargas que se cortan a la mitad |
| Verificar que tenga audio | Videos que salen mudos |
| Nombres de archivo cortos y limpios | Errores por títulos demasiado largos |
| Actualizar el motor (yt-dlp) en segundo plano | "Ayer funcionaba y hoy no" |
| Verificación del instalador | Versiones alteradas |

## Tecnologías

| Parte | Herramientas |
|---|---|
| Extensión | WXT, React, TypeScript |
| Diseño | Tailwind CSS, shadcn/ui, Motion |
| Estado | Zustand |
| Comunicación | Native Messaging |
| Motor | Python, yt-dlp, ffmpeg, Node.js |
| Fotos y carruseles | gallery-dl |
| Potencia extra | curl_cffi, mutagen (aria2c solo si al medir hace falta) |
| Conversión por GPU | NVENC / VAAPI (vía ffmpeg) |
| Spotify | ytmusicapi |
| Instalador | Bash, uv |
| Distribución | GitHub Releases |

## Fase 0: prueba técnica (lo primero)

Objetivo: comprobar que lo arriesgado funciona antes de diseñar nada.

| Qué se prueba | Se da por bueno cuando |
|---|---|
| Extensión base con WXT | Carga en Chrome y en Vivaldi en modo desarrollador |
| Script en Python con Native Messaging | La extensión le envía un link y recibe el progreso |
| Instalador básico | Deja todo conectado con una sola ejecución |
| YouTube, Shorts y YouTube Music | Se descarga un link real de cada uno, en video y en audio |
| Instagram (obligatorio) | Se descarga un reel y un video; se anota si pide sesión |
| Facebook (obligatorio) | Se descarga un video y un reel; se anota si pide sesión |
| X y TikTok | Se descarga un link real de cada uno |

Si Instagram o Facebook fallan sin iniciar sesión, el uso de la sesión del usuario pasa al MVP 1.

### Links de prueba

| Plataforma | Qué se necesita |
|---|---|
| YouTube | Un video, un short y una playlist |
| YouTube Music | Una canción |
| Instagram | Un reel y un video, uno de ellos de una cuenta privada |
| Facebook | Un video y un reel, uno de ellos de un grupo privado |
| X | Un post con video |
| TikTok | Un video |

## MVPs

Cada uno entrega algo que ya se puede usar.

| MVP | Valor que entrega | Qué incluye |
|---|---|---|
| 1. Un link | Ya puedes usarlo a diario | Pegar un link o tomar el de la pestaña actual · vista previa antes de descargar · calidades reales con tamaño y MP3 · progreso · verificación de audio · nombres limpios · errores claros · actualización del motor en segundo plano · popup y pestaña completa · barra grande con opciones en texto · instalador Linux verificado<br>**Plataformas:** YouTube, Shorts, YouTube Music, Instagram, Facebook, X, TikTok |
| 2. Muchos links | Descargas en cantidad sin vigilar | Varios links · playlists · cola · modo adaptativo · reintento y reanudación · historial · presets · subtítulos (si el video tiene) · Ctrl+Enter · acciones visibles al terminar · modo claro y oscuro · modo simple y avanzado |
| 3. Un clic | Descargas sin salir de la página | Botón flotante sobre videos y shorts · un clic para la mejor calidad · menú para elegir otra · clic derecho → Grab · fotos y carruseles de Instagram, X y Pinterest · contenido privado con tu sesión |
| 4. Editor rápido | Retocas sin abrir otro programa | Recorte con línea de tiempo y varios tramos, también desde la vista previa · crop · velocidad · formatos 9:16, 1:1, 4:5, 16:9 · fondo negro o desenfocado · preset liviano para WhatsApp |
| 5. Ampliar | Llegas a más sitios y personas | Spotify · Dailymotion, SoundCloud, Reddit, Pinterest (video), Vimeo, Twitch · instalador para Windows |
| 6. Idiomas (i18n) | La usa gente de otros idiomas | Interfaz traducida y selector de idioma |

## Ideas para después

| Idea | Qué hace |
|---|---|
| Biblioteca con reproductor | Buscar y ver lo descargado |
| Suscripciones a canales | Descargar lo nuevo automáticamente |
| Saltar patrocinios | Quitarlos con SponsorBlock |
| Paleta de comandos (Ctrl+K) | Acceder a todo desde el teclado |
| Exportar a GIF | Compartir fragmentos rápido |
| Transcribir a texto | Sacar el texto del video en la laptop |
| Transmisiones en vivo | Grabar directos |
| Mascota (un cuy) | Identidad propia |

## Plataformas

| Plataforma | MVP | Detalle |
|---|---|---|
| YouTube y Shorts | 1 | Hasta 4K u 8K, con playlists |
| YouTube Music | 1 | Audio con portada y datos |
| Instagram | 1 | Reels y videos públicos; lo privado pide sesión |
| Facebook y Reels | 1 | Públicos bien; es de las que más se rompe |
| X (Twitter) | 1 | Algunos posts piden sesión |
| TikTok | 1 | |
| Dailymotion | 5 | |
| SoundCloud | 5 | |
| Reddit | 5 | |
| Pinterest | 5 | Video; las fotos llegan en el MVP 3 |
| Vimeo | 5 | |
| Twitch | 5 | Clips |
| Spotify | 5 | Sin descarga directa (DRM); se busca en YouTube Music |

## Editor rápido (MVP 4)

| Función | Cómo se usa |
|---|---|
| Recortar tiempo | Arrastrar inicio y fin en una línea de tiempo; permite varios tramos |
| Crop | Mover un recuadro sobre el video |
| Velocidad | 0.5x, 1.25x, 1.5x, 2x, sin que la voz suene rara |
| Formato | 9:16, 1:1, 4:5, 16:9 |
| Fondo | Negro, o el mismo video ampliado, desenfocado y oscurecido |

## Historial

| | Recientes (últimos 7 días, configurable) | Antiguos |
|---|---|---|
| Se ve | Tarjeta con miniatura grande | Lista compacta |
| Guarda | Datos y ubicación del archivo | Link, título, fecha y calidad |
| Acciones | Abrir, ver en carpeta, editar | Volver a descargar, copiar link |

## Anti-bloqueo

| Nivel | Cuándo |
|---|---|
| 3 descargas a la vez | Todo va muy bien |
| 2 descargas a la vez | Punto de partida |
| 1 descarga a la vez | Hay señales de riesgo |
| Pausa, y luego vuelve con 1 | Bloqueo; se avisa cuánto falta |

## Metas de velocidad y calidad

| Qué | Meta | Cómo se logra |
|---|---|---|
| Abrir la extensión | Menos de 0.3 s | Popup liviano; el editor solo se carga cuando se usa |
| Reconocer un link | Instantáneo | La plataforma se identifica por la URL |
| Mostrar título y miniatura | Lo antes posible | Se pintan primero, las calidades llegan después |
| Mostrar calidades | 2 a 4 s | Se analiza apenas se pega el link y se guarda en caché |
| Interfaz fluida | 60 fps | Descargas fuera de la interfaz; en listas largas solo se dibuja lo visible |
| Descargar | Casi todo el ancho de banda | Fragmentos en paralelo |
| Unir video y audio | Segundos | Sin recodificar |
| Exportar ediciones | Lo más rápido posible | GPU, con ajustes de alta calidad |
