#!/usr/bin/env sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if [ "$ROOT" = "/opt/cy.tools.subtitle" ]; then
    exec "$ROOT/runtime/python/bin/python" "$ROOT/app/cyinstaller_debian.py" "$@"
fi
if [ "${1:-}" = "--cli" ]; then
    shift
    exec "$ROOT/runtime/python/bin/python" "$ROOT/app/tool.py" "$@"
fi
exec "$ROOT/runtime/python/bin/python" "$ROOT/app/bootstrap.py" "$@"
