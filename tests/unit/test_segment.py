import math

import pytest

from src.maths_framework.point import Point
from src.maths_framework.segment import Segment


def test_segment_constructor():
    a = Point(0, 0)
    b = Point(3, 4)

    segment = Segment(a, b)

    assert segment.get_start() == a
    assert segment.get_end() == b


@pytest.mark.parametrize("start, end", [
    ("hello", Point(1, 2)),
    (Point(1, 2), "hello"),
    (None, Point(3, 4)),
    (Point(3, 4), None),
    (True, Point(1, 1)),
    (Point(1, 1), False),
    (5, 10),
    ((0, 0), (3, 4)),
])
def test_segment_rejects_invalid_endpoints(start, end):
    with pytest.raises(TypeError, match="Both start and end must be Point objects"):
        Segment(start, end)


@pytest.mark.parametrize("x, y", [
    (0, 0),
    (1, 1),
    (-3, 5),
    (2.5, 3.7),
])
def test_segment_rejects_identical_endpoints(x, y):
    with pytest.raises(ValueError, match="Start and end must not be identical"):
        Segment(Point(x, y), Point(x, y))


@pytest.mark.parametrize("x1, y1, x2, y2, expected", [
    (0, 0, 3, 4, 5),
    (0, 0, 0, 5, 5),
    (0, 0, 7, 0, 7),
    (-3, -4, 0, 0, 5),
    (0, 0, 1, 1, math.sqrt(2)),
    (1, 2, 7, 10, 10),
])
def test_segment_length(x1, y1, x2, y2, expected):
    segment = Segment(Point(x1, y1), Point(x2, y2))

    assert segment.length() == pytest.approx(expected)


@pytest.mark.parametrize("x1, y1, x2, y2, expected_x, expected_y", [
    (0, 0, 4, 6, 2, 3),
    (2, 4, 6, 8, 4, 6),
    (-2, -4, 2, 4, 0, 0),
    (0, 0, 3, 5, 1.5, 2.5),
    (-5, -3, -1, -1, -3, -2),
])
def test_segment_midpoint(x1, y1, x2, y2, expected_x, expected_y):
    segment = Segment(Point(x1, y1), Point(x2, y2))

    result = segment.midpoint()

    assert isinstance(result, Point)
    assert result.get_x() == pytest.approx(expected_x)
    assert result.get_y() == pytest.approx(expected_y)


def test_equal_segments():
    a = Point(0, 0)
    b = Point(3, 4)

    assert Segment(a, b) == Segment(a, b)


def test_reversed_segments_are_equal():
    a = Point(0, 0)
    b = Point(3, 4)

    assert Segment(a, b) == Segment(b, a)


def test_different_segments():
    a = Point(0, 0)
    b = Point(3, 4)
    c = Point(5, 6)

    assert Segment(a, b) != Segment(a, c)
    assert Segment(a, b) != Segment(c, b)
    assert Segment(a, b) != Segment(c, a)


def test_segment_comparison_with_invalid_type():
    segment = Segment(Point(0, 0), Point(3, 4))

    assert segment.__eq__("hello") is NotImplemented


def test_segment_repr():
    segment = Segment(Point(0, 0), Point(3, 4))

    assert repr(segment) == "Segment(Point(0, 0), Point(3, 4))"