#!/usr/bin/env sh
# Cold Fold · HYDROGENESIS bootstrap (macOS / Linux). Runs bootstrap.py.
cd "$(dirname "$0")" && exec python3 bootstrap.py "$@"
