# Regla de commits

Todo commit de este repositorio sigue [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) con un emoji de [gitmoji](https://gitmoji.dev).

**Nunca hagas commit, push ni otra operación que modifique git si el usuario no lo pide.**

## Formato

```
<tipo>(<alcance>)!: <emoji> <descripción>

<cuerpo opcional>

<pies opcionales>
```

- `tipo`: obligatorio, en minúsculas, de la tabla de abajo.
- `alcance`: opcional, la parte del proyecto que cambia.
- `!`: solo si el cambio rompe compatibilidad.
- Dos puntos y un espacio, luego el emoji, un espacio y la descripción.
- `descripción`: en español, en imperativo ("agrega", no "agregado"), en minúscula, sin punto final. La primera línea, de 72 caracteres como máximo.
- `cuerpo`: separado por una línea en blanco; explica el porqué.
- `pies`: separados por una línea en blanco, como `Refs: #12`.

## Tipos y emojis

| Tipo | Emoji | Cuándo | Versión |
|---|---|---|---|
| `feat` | ✨ | Funcionalidad nueva | minor |
| `fix` | 🐛 | Corrige un error | patch |
| `fix` | 🚑 | Corrección urgente | patch |
| `fix` | 🔒 | Corrige un problema de seguridad o privacidad | patch |
| `docs` | 📝 | Solo documentación | |
| `style` | 🎨 | Formato o estructura del código, sin cambiar lo que hace | |
| `style` | 💄 | Estilos y apariencia de la interfaz | |
| `refactor` | ♻️ | Reorganiza código sin añadir ni corregir nada | |
| `refactor` | 🔥 | Elimina código o archivos | |
| `perf` | ⚡️ | Mejora el rendimiento | |
| `test` | ✅ | Agrega o corrige pruebas | |
| `build` | 📦 | Sistema de compilación o empaquetado | |
| `build` | ⬆️ | Actualiza dependencias | |
| `ci` | 👷 | Integración continua | |
| `chore` | 🔧 | Configuración y mantenimiento | |
| `chore` | 🎉 | Inicio del proyecto | |
| `revert` | ⏪ | Revierte un commit; incluir `Refs: <hash>` | |

## Alcances

| Alcance | Qué cubre |
|---|---|
| `ui` | La extensión (`project/ui/`) |
| `engine` | El script local en Python (`project/engine/`) |
| `installer` | El instalador (`project/scripts/`) |
| `spec` | OpenSpec (`openspec/`) |

Si el cambio toca varias partes, se omite el alcance.

## Cambios que rompen compatibilidad

Llevan `!` antes de los dos puntos y el emoji 💥. Corresponden a una versión major.

```
feat(engine)!: 💥 cambia el formato de los mensajes con la extensión

BREAKING CHANGE: hay que volver a ejecutar el instalador.
```

## Ejemplos

```
feat(ui): ✨ agrega vista previa antes de descargar
fix(engine): 🐛 corrige descargas sin audio en facebook
docs: 📝 actualiza el plan de los mvps
chore(ui): 🔧 configura wxt con react
perf(engine): ⚡️ descarga fragmentos en paralelo
```

Mal:

```
init project                      # sin tipo ni emoji
✨ feat: nueva vista               # el emoji va después de los dos puntos
fix: 🐛 Se corrigieron errores.    # en pasado, con mayúscula y punto, y no dice cuáles
```

## Al hacer un commit

1. Revisa los cambios antes de redactar.
2. Un commit, un propósito: si hay cambios sin relación, propón separarlos.
3. Elige el tipo por lo que logra el cambio, no por los archivos que toca.
