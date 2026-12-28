import pytest
import math

from src.maths_framework.point import Point

@pytest.mark.parametrize("x, y", [
    (3, 5),
    (-2, -4),
    (0, 0),
    (1.5, 2.7),
    (-3, 4.5),
])
def test_point_constructor(x, y):
    point = Point(x, y)

    assert point.get_x() == x
    assert point.get_y() == y

@pytest.mark.parametrize("x, y", [
    ("hello", 5),
    (3, "hello"),
    (True, 2),
    (4, False),
    (None, 3),
    (2, None),
])
def test_point_rejects_invalid_types(x, y):
    with pytest.raises(TypeError):
        Point(x, y)

@pytest.mark.parametrize("x, y", [
    (float("inf"), 2),
    (3, float("-inf")),
    (float("nan"), 5),
    (1, float("nan")),
])
def test_point_rejects_non_finite_coordinates(x, y):
    with pytest.raises(ValueError):
        Point(x, y)

def test_point_repr():
    point = Point(3, 5)

    assert repr(point) == "Point(3, 5)"

def test_equal_points():
    a = Point(2, 3)
    b = Point(2, 3)

    assert a == b


def test_different_points():
    a = Point(2, 3)
    b = Point(5, 7)

    assert a != b


def test_point_comparison_with_invalid_type():
    point = Point(2, 3)

    assert point.__eq__("hello") is NotImplemented

@pytest.mark.parametrize("x1, y1, x2, y2, expected", [
    (0, 0, 3, 4, 5),
    (2, 3, 5, 7, 5),
    (1, 1, 1, 1, 0),
    (-3, -4, 0, 0, 5),
    (0, 0, 1, 1, math.sqrt(2)),
])
def test_distance_to(x1, y1, x2, y2, expected):
    a = Point(x1, y1)
    b = Point(x2, y2)

    assert a.distance_to(b) == pytest.approx(expected)
    assert b.distance_to(a) == pytest.approx(expected)

@pytest.mark.parametrize("other", [
    5, "hello", None, True, (2, 3),
])
def test_distance_to_rejects_invalid_types(other):
    point = Point(0, 0)

    with pytest.raises(TypeError, match="Other must be a Point object"):
        point.distance_to(other)

@pytest.mark.parametrize("x1, y1, x2, y2, expected_x, expected_y", [
    (2, 4, 6, 8, 4, 6),
    (0, 0, 4, 6, 2, 3),
    (-2, -4, 2, 4, 0, 0),
    (1, 1, 1, 1, 1, 1),
    (0, 0, 3, 5, 1.5, 2.5),
])
def test_midpoint(x1, y1, x2, y2, expected_x, expected_y):
    a = Point(x1, y1)
    b = Point(x2, y2)

    result = a.midpoint(b)

    assert isinstance(result, Point)
    assert result.get_x() == pytest.approx(expected_x)
    assert result.get_y() == pytest.approx(expected_y)
    assert result is not a
    assert result is not b

@pytest.mark.parametrize("other", [
    5, "hello", None, True, (2, 3),
])
def test_midpoint_rejects_invalid_types(other):
    point = Point(0, 0)

    with pytest.raises(TypeError, match="Other must be a Point object"):
        point.midpoint(other)