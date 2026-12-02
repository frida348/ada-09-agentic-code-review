#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
exec python -B scripts/verify_repo.py
