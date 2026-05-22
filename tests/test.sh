#!/usr/bin/env bash
set -uo pipefail

REWARD_FILE="/logs/verifier/reward.txt"
mkdir -p "$(dirname "$REWARD_FILE")"

echo "=== Running broken_pkg test suite ==="
if python3 -m pytest /app/tests/test_broken_pkg.py -v --tb=short 2>&1; then
    echo "1" > "$REWARD_FILE"
    echo "=== All tests passed ==="
else
    echo "0" > "$REWARD_FILE"
    echo "=== Tests failed ==="
fi
