#!/usr/bin/env bash
# One-command setup for the face-labeller vehicle.
#
#   ./setup.sh
#
# Everything is uv-managed: uv fetches the right Python (3.11), creates the
# venv, and installs the locked dependencies. dlib is deliberately avoided so
# this stays a single command on a high-setup-variance day.
set -euo pipefail

cd "$(dirname "$0")"

if ! command -v uv >/dev/null 2>&1; then
  echo "uv is not installed. Install it first:"
  echo "  macOS/Linux:  curl -LsSf https://astral.sh/uv/install.sh | sh"
  echo "  Windows:      powershell -c \"irm https://astral.sh/uv/install.ps1 | iex\""
  echo "  (or: brew install uv)"
  exit 1
fi

echo "==> Syncing environment (Python 3.11 + face stack) with uv…"
uv sync

echo
echo "==> Done. Verify the Act 0 slice runs:"
echo "    uv run face-labeller scan data"
echo
echo "==> Get the public LFW sample (one-time ~170MB download):"
echo "    uv run python scripts/fetch_lfw_sample.py"
echo
echo "==> Run the tests:"
echo "    uv run pytest -q"
