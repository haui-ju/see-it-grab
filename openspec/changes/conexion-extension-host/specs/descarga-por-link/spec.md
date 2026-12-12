# Spec Delta

## Purpose

Permite al usuario entregar un link en la extensión y obtener el video como archivo en su equipo, sabiendo si la descarga terminó o falló.

## ADDED Requirements

### Requirement: Descargar un video desde un link
El sistema SHALL descargar, en la mejor calidad disponible y con audio, el video del link que el usuario envía desde el popup.

#### Scenario: Link válido
- **WHEN** el usuario pega un link de un video público y pulsa Grab
- **THEN** el archivo aparece en la carpeta de destino y se reproduce con imagen y sonido

#### Scenario: Link de un video dentro de una playlist
- **WHEN** el link apunta a un video que pertenece a una playlist
- **THEN** el sistema descarga solo ese video

### Requirement: Rechazar entradas que no son un link
El sistema MUST aceptar únicamente direcciones que empiecen con `http://` o `https://`.

#### Scenario: Texto que no es un link
- **WHEN** el usuario escribe un texto que no es una dirección web y pulsa Grab
- **THEN** el popup indica que el link no es válido y no se inicia ninguna descarga

### Requirement: Carpeta de destino
El sistema SHALL guardar las descargas en una carpeta `SeeItGrab` dentro de la carpeta de descargas del usuario, sea cual sea su nombre.

#### Scenario: Carpeta de descargas con nombre en español
- **WHEN** la carpeta de descargas del usuario se llama `Descargas`
- **THEN** el archivo se guarda en `Descargas/SeeItGrab`

#### Scenario: La carpeta no existe
- **WHEN** `SeeItGrab` todavía no existe
- **THEN** el sistema la crea antes de guardar

### Requirement: Estado de la descarga
El popup SHALL mostrar si la descarga está en curso, si terminó o si falló.

#### Scenario: Descarga terminada
- **WHEN** la descarga termina correctamente
- **THEN** el popup muestra "Grabbed!" y el nombre del archivo

#### Scenario: Descarga fallida
- **WHEN** el video no existe o no se puede obtener
- **THEN** el popup muestra un mensaje de error y permite intentar de nuevo

### Requirement: La descarga continúa sin el popup
El sistema SHALL continuar la descarga aunque el usuario cierre el popup.

#### Scenario: Cerrar y volver a abrir
- **WHEN** el usuario cierra el popup durante una descarga y lo vuelve a abrir
- **THEN** ve el estado actual de esa descarga
