"""Helper utilities."""


def format_message(msg: str) -> str:
    """Format a message with a prefix."""
    return f"[broken_pkg] {msg}"


def validate_input(data) -> bool:
    """Validate that input is not None or empty."""
    if data is None:
        return False
    if isinstance(data, (str, list, dict)) and len(data) == 0:
        return False
    return True
