#!/usr/bin/env bash
set -euo pipefail

if [ -f "/app/.env" ]; then
  set -a
  # shellcheck disable=SC1091
  source /app/.env
  set +a
fi

exec python -m app.main
