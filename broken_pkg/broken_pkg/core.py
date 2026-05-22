# core module - has a circular import bug
from broken_pkg import __version__  # BUG: circular import with __init__.py


def get_version():
    return "0.1.0"


def process(data):
    return {"result": data, "version": get_version()}
