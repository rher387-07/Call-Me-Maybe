
import json
import math
from typing import Any


def validate_generated_value(
    value: str,
    value_type: str,
) -> tuple[bool, Any]:
    """Validate a generated JSON value."""

    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        return False, None

    validators = {
        "string": lambda v: isinstance(v, str),
        "number": lambda v: (
            isinstance(v, (int, float))
            and not isinstance(v, bool)
            and (not isinstance(v, float) or math.isfinite(v))
        ),
        "integer": lambda v: (
            isinstance(v, int)
            and not isinstance(v, bool)
        ),
        "boolean": lambda v: isinstance(v, bool),
        "null": lambda v: v is None,
    }

    validator = validators.get(value_type)

    if validator is None:
        return False, None

    if not validator(parsed):
        return False, None

    return True, parsed

