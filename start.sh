#!/usr/bin/env bash
set -euo pipefail

# Defaults
HOST="0.0.0.0"
PORT="${PORT:-8000}"

# Run the FastAPI app using uvicorn
exec uvicorn main:app --host "$HOST" --port "$PORT" --reload
