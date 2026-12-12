# Spec Delta

## Purpose

Permite instalar y desinstalar la pieza local que la extensión necesita para descargar, y avisa al usuario cuando todavía no está instalada.

## ADDED Requirements

### Requirement: Instalación en un solo paso
El instalador SHALL dejar la extensión conectada en Chrome y Vivaldi con una sola ejecución, sin permisos de administrador ni datos que el usuario deba copiar.

#### Scenario: Instalación correcta
- **WHEN** el usuario ejecuta el instalador con los requisitos presentes
- **THEN** la extensión puede descargar sin ninguna configuración adicional

#### Scenario: Falta un requisito
- **WHEN** falta un programa necesario
- **THEN** el instalador indica cuál falta y termina sin modificar el equipo

### Requirement: Solo la extensión puede usar el script
El sistema MUST permitir que solo la extensión See It Grab se comunique con el script local.

#### Scenario: Otra extensión
- **WHEN** una extensión distinta intenta conectarse con el script
- **THEN** el navegador rechaza la conexión

### Requirement: Aviso de instalación pendiente
El popup SHALL avisar cuando no puede comunicarse con el script local.

#### Scenario: Sin instalar
- **WHEN** el usuario abre el popup sin haber ejecutado el instalador
- **THEN** ve un mensaje que indica que falta un paso y qué debe ejecutar

### Requirement: Desinstalación
El desinstalador SHALL quitar el registro del script en los navegadores sin borrar los archivos descargados.

#### Scenario: Desinstalar
- **WHEN** el usuario ejecuta el desinstalador
- **THEN** la extensión deja de conectarse y las descargas siguen en su carpeta
