#!/bin/bash
cd "$(dirname "$0")" || exit 1
python3 -c 'import qrcode, PIL' 2>/dev/null || { echo "Install dependencies once: python3 -m venv .venv && .venv/bin/pip install 'qrcode[pil]'"; if [ -x .venv/bin/python ]; then exec .venv/bin/python local_server.py; fi; exit 1; }
exec python3 local_server.py
