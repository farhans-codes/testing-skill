#!/bin/bash
# টিমকে দেওয়ার zip বানায়: dist/flutter-bug-hunter.zip (ভেতরে শুধু flutter-bug-hunter/ ফোল্ডার)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"; cd "$ROOT"
if [ -f data/bugs.json ]; then python3 flutter-bug-hunter/scripts/build_refs.py >/dev/null; fi
mkdir -p dist; rm -f dist/flutter-bug-hunter.zip
zip -rq dist/flutter-bug-hunter.zip flutter-bug-hunter -x '*.DS_Store' -x '*__pycache__*' -x '*.pyc'
echo "তৈরি হলো: dist/flutter-bug-hunter.zip ($(du -h dist/flutter-bug-hunter.zip | cut -f1))"
