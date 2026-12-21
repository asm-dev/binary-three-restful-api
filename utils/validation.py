import functools

from flask import request

import utils.messages as messages


def get_json_object():
    """Return the request body if it is a JSON object, else None."""
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else None


def is_valid_id(value):
    return isinstance(value, int) and not isinstance(value, bool)


def locked(method):
    """Serialise mutating handlers: Flask's dev server is threaded and the
    in-memory structures are not thread-safe."""
    @functools.wraps(method)
    def wrapper(self, *args, **kwargs):
        with self.lock:
            return method(self, *args, **kwargs)
    return wrapper


def paginate(items):
    """Apply optional ?limit=&offset= query params. Returns (items, error)."""
    try:
        offset = int(request.args.get("offset", 0))
        limit = request.args.get("limit")
        limit = int(limit) if limit is not None else None
    except ValueError:
        return None, messages.ERROR_INVALID_PAGINATION
    if offset < 0 or (limit is not None and limit < 0):
        return None, messages.ERROR_INVALID_PAGINATION
    end = None if limit is None else offset + limit
    return items[offset:end], None
