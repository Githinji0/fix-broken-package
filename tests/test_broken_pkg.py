"""
Tests for the fixed broken_pkg package.
These tests must FAIL before solve.sh runs and PASS after.
"""
import subprocess
import sys
import importlib


def test_package_is_importable():
    """The top-level broken_pkg package must import without errors."""
    result = subprocess.run(
        [sys.executable, "-c", "import broken_pkg"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, (
        f"'import broken_pkg' failed:\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}"
    )


def test_package_version_attribute():
    """broken_pkg.__version__ must be accessible after import."""
    result = subprocess.run(
        [sys.executable, "-c", "import broken_pkg; print(broken_pkg.__version__)"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, (
        f"Accessing __version__ failed:\nSTDERR: {result.stderr}"
    )
    assert result.stdout.strip() != "", "__version__ must not be empty"


def test_core_module_importable():
    """broken_pkg.core must be importable and free of circular imports."""
    result = subprocess.run(
        [sys.executable, "-c", "from broken_pkg.core import get_version; print(get_version())"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, (
        f"broken_pkg.core import failed:\nSTDERR: {result.stderr}"
    )
    assert result.stdout.strip() == "0.1.0", (
        f"get_version() returned unexpected value: {result.stdout.strip()!r}"
    )


def test_utils_subpackage_importable():
    """broken_pkg.utils must be importable (requires __init__.py to exist)."""
    result = subprocess.run(
        [sys.executable, "-c", "from broken_pkg.utils.helpers import format_message"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, (
        f"broken_pkg.utils.helpers import failed:\nSTDERR: {result.stderr}"
    )


def test_format_message_function():
    """format_message must return a correctly prefixed string."""
    result = subprocess.run(
        [sys.executable, "-c",
         "from broken_pkg.utils.helpers import format_message; print(format_message('hello'))"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, f"format_message call failed:\nSTDERR: {result.stderr}"
    assert "[broken_pkg] hello" in result.stdout, (
        f"Unexpected output: {result.stdout.strip()!r}"
    )


def test_cli_entry_point_exists():
    """The 'broken-pkg' CLI command must be available on PATH."""
    result = subprocess.run(
        ["broken-pkg"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, (
        f"'broken-pkg' command failed or not found:\nSTDOUT: {result.stdout}\nSTDERR: {result.stderr}"
    )


def test_cli_entry_point_output():
    """The CLI command must print a version string."""
    result = subprocess.run(
        ["broken-pkg"],
        capture_output=True, text=True
    )
    assert result.returncode == 0
    assert "broken_pkg" in result.stdout.lower() or "0.1.0" in result.stdout, (
        f"CLI output didn't mention version: {result.stdout.strip()!r}"
    )


def test_process_function():
    """core.process() must return a dict with result and version keys."""
    result = subprocess.run(
        [sys.executable, "-c",
         "from broken_pkg.core import process; r = process('test'); "
         "assert 'result' in r and 'version' in r, f'Bad output: {r}'; print('ok')"],
        capture_output=True, text=True
    )
    assert result.returncode == 0, (
        f"process() test failed:\nSTDERR: {result.stderr}"
    )
    assert result.stdout.strip() == "ok"
