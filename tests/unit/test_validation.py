import pytest

from src.maths_framework.validation import (
    validate_number,
    validate_positive_number,
)

@pytest.mark.parametrize("value", [5, -3, 0, 2.5, -4.7])
def test_validate_number_accepts_valid_numbers(value):
    assert validate_number(value, "x") is None

@pytest.mark.parametrize("value", [True, False, "hello", None])
def test_validate_number_rejects_invalid_types(value):
    with pytest.raises(TypeError, match="x must be a number"):
        validate_number(value, "x")

@pytest.mark.parametrize("value", [float("inf"),float("-inf"),float("nan")])
def test_validate_number_rejects_non_finite(value):
    with pytest.raises(ValueError, match="x must be finite"):
        validate_number(value, "x")

@pytest.mark.parametrize("value", [1, 2, 0.5, 10.7])
def test_validate_positive_number_accepts_positive(value):
    assert validate_positive_number(value, "x") is None


@pytest.mark.parametrize("value", [0, -1, -2, -3.5])
def test_validate_positive_number_rejects_non_positive(value):
    with pytest.raises(ValueError, match="x must be strictly greater than 0"):
        validate_positive_number(value, "x")


@pytest.mark.parametrize("value", ["hello", True, False, None])
def test_validate_positive_number_rejects_invalid_types(value):
    with pytest.raises(TypeError, match="x must be a number"):
        validate_positive_number(value, "x")