import math


def validate_number(value: object, name: str) -> None:
    """Validate that a value is a finite integer or float.

    Args:
        value: The value to validate.
        name: The name of the parameter.

    Raises:
        TypeError: If the value is not an integer or float, or is a boolean.
        ValueError: If the value is infinite or NaN.
    """
    if not isinstance(value, int | float) or isinstance(value, bool):
        raise TypeError(f"{name} must be a number")

    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def validate_positive_number(value: object, name: str) -> None:
    """Validate that a value is a strictly positive finite number.

    Args:
        value: The value to validate.
        name: The name of the parameter.

    Raises:
        TypeError: If the value is not a valid numerical type.
        ValueError: If the value is non-finite, zero or negative.
    """
    validate_number(value, name)

    if value <= 0:
        raise ValueError(f"{name} must be strictly greater than 0")