#!/bin/bash
# Reference solution: install the reference reducer and check it on the public examples.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p /app/gauging
cp "$DIR/reduce.py" /app/gauging/reduce.py
for d in /app/examples/*/; do
  python3 /app/gauging/reduce.py "$d/book.txt" /tmp/check.json
done
