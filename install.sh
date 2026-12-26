#!/usr/bin/env bash
# Install Chalk & Charcoal (Chalk Light / Charcoal Dark + adaptive Chalk Icons)
# and optionally apply the minimal layout preset.
#
# Usage:
#   ./install.sh                  install the VSIX and apply layout preset (Chalk Light)
#   ./install.sh --theme dark     install, apply layout preset and switch to Charcoal Dark
#   ./install.sh --no-settings    only install the VSIX, leave settings.json untouched
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
VSIX="$DIR/chalk-charcoal-1.0.0.vsix"

if [ "${1:-}" = "--no-settings" ]; then
  SKIP_SETTINGS=1
  shift
else
  SKIP_SETTINGS=0
fi

if command -v code >/dev/null 2>&1; then
  echo "==> Installing $VSIX"
  code --install-extension "$VSIX" --force
else
  echo "The 'code' CLI was not found. In VS Code use: Extensions -> ... -> Install from VSIX... -> $VSIX"
fi

if [ "$SKIP_SETTINGS" != "1" ]; then
  echo "==> Applying minimal layout preset"
  python3 "$DIR/extras/apply-layout.py" "$@"
fi

echo "Done. If VS Code does not refresh immediately, run \"Developer: Reload Window\" from the Command Palette."
