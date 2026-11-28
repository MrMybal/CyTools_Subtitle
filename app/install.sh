#!/usr/bin/env sh
set -eu
APP=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(dirname -- "$APP")
if [ "$(uname -s)" != Linux ] || [ "$(uname -m)" != x86_64 ]; then
    printf '%s\n' 'This installer requires Linux x86-64.' >&2
    exit 1
fi
if ! command -v python3.12 >/dev/null 2>&1; then
    printf '%s\n' 'Install Python 3.12 with venv, then run this script again.' >&2
    exit 1
fi
WHEEL=${1:-}
if [ -z "$WHEEL" ]; then
    for candidate in "$APP"/packages/cytools_core-0.14.2-*-linux_x86_64.whl; do
        if [ -f "$candidate" ]; then
            WHEEL=$candidate
            break
        fi
    done
fi
if [ ! -f "$WHEEL" ]; then
    printf '%s\n' 'Pass the built CyToolsCore 0.14.2 Linux wheel as the first argument.' >&2
    exit 1
fi
PYTHON="$ROOT/runtime/python/bin/python"
if [ ! -x "$PYTHON" ]; then
    python3.12 -m venv "$ROOT/runtime/python"
fi
"$PYTHON" -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12))' || {
    printf '%s\n' 'The existing runtime/python uses another Python version. Select a fresh Tool folder.' >&2
    exit 1
}
if [ -f "$APP/requirements-base-linux.txt" ]; then
    "$PYTHON" -m pip install --keyring-provider disabled "$WHEEL" -r "$APP/requirements-base-linux.txt"
    "$PYTHON" -m pip install --keyring-provider disabled --no-deps 'fermion-research==0.2.14'
else
    "$PYTHON" -m pip install --keyring-provider disabled "$WHEEL" -r "$APP/requirements.txt"
fi
"$PYTHON" -I -c 'from cytools_core.transports._native import library; library()'
chmod +x "$ROOT/CyTools_Subtitle.sh"
printf 'Linux runtime installed in %s/runtime/python\n' "$ROOT"
