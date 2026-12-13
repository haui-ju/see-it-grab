#!/usr/bin/env bash
# Conecta la extensión See It Grab con el script local. No usa sudo.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}"
NAME="com.seeitgrab.host"
EXTENSION_ID="mdddbemfajkohgfiojddkagdkklkgmke"
BROWSERS=(google-chrome vivaldi)

# 1. Comprobar todo antes de modificar nada.
missing=()
for cmd in uv ffmpeg node; do
  command -v "$cmd" >/dev/null || missing+=("$cmd")
done
if ((${#missing[@]})); then
  echo "Faltan programas: ${missing[*]}"
  echo "En Arch: sudo pacman -S uv ffmpeg nodejs"
  exit 1
fi

found=()
for browser in "${BROWSERS[@]}"; do
  [[ -d "$CONFIG/$browser" ]] && found+=("$browser")
done
if ((!${#found[@]})); then
  echo "No encontré Chrome ni Vivaldi en $CONFIG"
  exit 1
fi

# 2. Instalar el motor.
echo "→ Instalando el motor de descarga"
uv sync --quiet --project "$ROOT/engine"

# El navegador no hereda el PATH de tu terminal, así que lo fijamos aquí.
# Además, algunos (Vivaldi) inyectan sus propias librerías con LD_PRELOAD y eso
# rompe el ffmpeg del sistema: las quitamos antes de arrancar el script.
cat > "$ROOT/engine/run.sh" <<EOF
#!/usr/bin/env bash
unset LD_PRELOAD LD_LIBRARY_PATH
export PATH="$(dirname "$(command -v node)"):$(dirname "$(command -v ffmpeg)"):/usr/local/bin:/usr/bin:/bin"
exec "$ROOT/engine/.venv/bin/python" "$ROOT/engine/src/main.py"
EOF
chmod +x "$ROOT/engine/run.sh"

# 3. Registrar el script en cada navegador.
register() {
  mkdir -p "$1/NativeMessagingHosts"
  cat > "$1/NativeMessagingHosts/$NAME.json" <<EOF
{
  "name": "$NAME",
  "description": "See It Grab",
  "path": "$ROOT/engine/run.sh",
  "type": "stdio",
  "allowed_origins": ["chrome-extension://$EXTENSION_ID/"]
}
EOF
}

for browser in "${found[@]}"; do
  register "$CONFIG/$browser"
  echo "→ Conectado con $browser"
done

# El navegador que abre `pnpm dev` usa su propio perfil y busca el registro ahí.
register "$ROOT/ui/.dev-profile"
echo "→ Conectado con el navegador de desarrollo (pnpm dev)"

echo
echo "Listo. Recarga la extensión en tu navegador."
echo "Si mueves esta carpeta, vuelve a ejecutar project/scripts/install.sh"
