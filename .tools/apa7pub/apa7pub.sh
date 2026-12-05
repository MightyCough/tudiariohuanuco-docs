#!/bin/sh
# Launcher: uses uv if present, otherwise a local .venv with plain Python + python-docx.
D="$(cd "$(dirname "$0")" && pwd)"
if command -v uv >/dev/null 2>&1; then
  exec uv run --quiet --project "$D" python -m apa7pub "$@"
fi
PY="$(command -v python3 || command -v python)"
[ -n "$PY" ] || { echo "Python 3.9+ not found. Install it from https://www.python.org/downloads/"; exit 1; }
[ -x "$D/.venv/bin/python" ] || "$PY" -m venv "$D/.venv" || exit 1
"$D/.venv/bin/python" -c "import docx" 2>/dev/null || "$D/.venv/bin/python" -m pip install -q python-docx || exit 1
PYTHONPATH="$D" exec "$D/.venv/bin/python" -m apa7pub "$@"
