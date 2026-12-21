from flask import request


def get_json_object():
    """Return the request body if it is a JSON object, else None."""
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else None


def is_valid_id(value):
    return isinstance(value, int) and not isinstance(value, bool)
