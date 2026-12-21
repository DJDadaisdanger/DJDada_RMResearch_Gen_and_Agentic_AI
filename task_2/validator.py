import json


class ValidationError(Exception):
    pass


def validate_output(raw_text, schema):
    try:
        obj = json.loads(raw_text)
    except json.JSONDecodeError as e:
        raise ValidationError(f"Invalid JSON: {e.msg} (line {e.lineno}, col {e.colno})") from e

    if not isinstance(obj, dict):
        raise ValidationError(f"Expected JSON object, got {type(obj).__name__}")

    missing = [k for k in schema if k not in obj]
    if missing:
        raise ValidationError(f"Missing keys: {missing}")

    for key, expected in schema.items():
        val = obj[key]
        if not isinstance(val, expected):
            raise ValidationError(f"Key '{key}': expected {expected.__name__}, got {type(val).__name__}")
        if expected is str and not val.strip():
            raise ValidationError(f"Key '{key}' is empty")
        if expected is list and (not val or not all(isinstance(x, str) and x.strip() for x in val)):
            raise ValidationError(f"Key '{key}' must be a non-empty list of strings")

    return obj