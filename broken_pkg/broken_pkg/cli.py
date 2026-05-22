"""CLI entry point for broken_pkg."""
from broken_pkg.core import get_version


def main():
    """Main CLI entry point."""
    print(f"broken_pkg version {get_version()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
