#!/usr/bin/env bash
set -euo pipefail

PKG_DIR="/app/broken_pkg"

echo "=== Fix 1: Correct the build-backend in pyproject.toml ==="
sed -i 's|setuptools.backends.legacy:build|setuptools.build_meta|' "$PKG_DIR/pyproject.toml"

echo "=== Fix 2: Fix the entry point (nonexistent_main -> main) ==="
sed -i 's|broken_pkg.cli:nonexistent_main|broken_pkg.cli:main|' "$PKG_DIR/pyproject.toml"

echo "=== Fix 3: Add missing __init__.py to utils subpackage ==="
touch "$PKG_DIR/broken_pkg/utils/__init__.py"

echo "=== Fix 4: Remove circular import from core.py ==="
sed -i '/^from broken_pkg import __version__/d' "$PKG_DIR/broken_pkg/core.py"

echo "=== Installing fixed package ==="
pip install -e "$PKG_DIR" --quiet

echo "=== Done ==="
