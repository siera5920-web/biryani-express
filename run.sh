#!/usr/bin/env bash
# Starts the whole app on this computer: the order app (which also serves the web pages) and the kitchen ticket printer.
# Stop it with Ctrl+C.
set -euo pipefail
cd "$(dirname "$0")"

PY=python3
if ! python3 -c "import fastapi, uvicorn, psycopg, prometheus_client" 2>/dev/null; then    # first start on a laptop: get the packages
  echo "First start: getting the packages. This takes a minute."
  [ -d .venv ] || python3 -m venv .venv
  .venv/bin/pip install -q -r api/requirements-dev.txt
  PY="$PWD/.venv/bin/python"
fi
export WEB_DIR="$PWD/web" DATABASE_URL="${DATABASE_URL:-sqlite:///$PWD/orders.db}"

ready() { "$PY" -c "import urllib.request as u; u.urlopen('http://localhost:8000/health', timeout=2)" 2>/dev/null; }
if ready; then echo "Biryani Express is already open in another terminal. Close that one first with Ctrl+C."; exit 1; fi
(                                                                                           # the printer waits until the app is ready
  until ready; do sleep 0.5; done
  echo "Biryani Express is open."
  echo "  Customers: http://localhost:8000"
  echo "  Kitchen:   http://localhost:8000/kitchen.html"
  exec "$PY" worker/worker.py
) &
trap 'kill $! 2>/dev/null || true; echo; echo "Biryani Express is closed."' EXIT
"$PY" -m uvicorn app.main:app --app-dir api --host 0.0.0.0 --port 8000 --log-level "${LOG_LEVEL:-warning}"
