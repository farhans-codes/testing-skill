#!/bin/bash
# টিমকে দেওয়ার zip বানায়: dist/bug-hunter.zip (ভেতরে শুধু bug-hunter/ ফোল্ডার)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"; cd "$ROOT"
if [ -f data/bugs.json ]; then python3 bug-hunter/scripts/build_refs.py >/dev/null; fi
mkdir -p dist; rm -f dist/bug-hunter.zip
zip -rq dist/bug-hunter.zip bug-hunter -x '*.DS_Store' -x '*__pycache__*' -x '*.pyc'
echo "তৈরি হলো: dist/bug-hunter.zip ($(du -h dist/bug-hunter.zip | cut -f1))"
