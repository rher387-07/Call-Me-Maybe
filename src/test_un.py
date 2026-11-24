
from .value_validator import validate_generated_value


def test_generated_values() -> None:
    tests = [
        ("42", "number", True),
        ("12.5", "number", True),
        ('"hello"', "string", True),
        ("true", "boolean", True),
        ("null", "null", True),
        ("12.5", "integer", False),
        ('"42"', "number", False),
        ("invalid", "string", False),
    ]

    for value, value_type, expected in tests:
        valid, parsed = validate_generated_value(
            value,
            value_type,
        )

        assert valid == expected, (
            f"Failed: {value} ({value_type})"
        )

        print(f"[PASS] {value} -> {parsed}")

    print("\nAll generated value tests passed!")
test_generated_values()
