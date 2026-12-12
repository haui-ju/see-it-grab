#!/usr/bin/env bash
# Desconecta See It Grab de los navegadores. Tus descargas no se tocan.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}"

for browser in google-chrome vivaldi; do
  rm -f "$CONFIG/$browser/NativeMessagingHosts/com.seeitgrab.host.json"
done
rm -f "$ROOT/ui/.dev-profile/NativeMessagingHosts/com.seeitgrab.host.json"
rm -f "$ROOT/engine/run.sh"

echo "Desconectado. Puedes quitar la extensión desde tu navegador."
