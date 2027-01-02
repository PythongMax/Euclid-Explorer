import math

import pytest

from src.maths_framework.point import Point
from src.maths_framework.circle import Circle
from src.maths_framework.intersections import (
    circle_circle_intersections,
)

#Input Validation
@pytest.mark.parametrize("invalid", [
    None, True, 5, "hello", Point(0, 0)
])
def test_invalid_first_circle(invalid):
    circle = Circle(Point(0, 0), 5)

    with pytest.raises(TypeError):
        circle_circle_intersections(invalid, circle)


@pytest.mark.parametrize("invalid", [
    None, False, 3.5, "hello", Point(1, 2)
])
def test_invalid_second_circle(invalid):
    circle = Circle(Point(0, 0), 5)

    with pytest.raises(TypeError):
        circle_circle_intersections(circle, invalid)

#Special cases
def test_coincident_circles():
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(0, 0), 5)

    with pytest.raises(ValueError, match="The circles are coincident"):
        circle_circle_intersections(c1, c2)


def test_separate_circles():
    c1 = Circle(Point(0, 0), 2)
    c2 = Circle(Point(10, 0), 3)

    assert circle_circle_intersections(c1, c2) == []


def test_nested_circles():
    c1 = Circle(Point(0, 0), 10)
    c2 = Circle(Point(2, 0), 3)

    assert circle_circle_intersections(c1, c2) == []


def test_concentric_circles():
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(0, 0), 3)

    assert circle_circle_intersections(c1, c2) == []

#Tangent Circles
def test_externally_tangent_circles():
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(8, 0), 3)

    result = circle_circle_intersections(c1, c2)

    assert len(result) == 1
    assert result[0] == Point(5, 0)


def test_internally_tangent_circles():
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(2, 0), 3)

    result = circle_circle_intersections(c1, c2)

    assert len(result) == 1
    assert result[0] == Point(5, 0)

#Two intersection points
def test_two_intersections():
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(6, 0), 5)

    result = circle_circle_intersections(c1, c2)

    assert len(result) == 2
    assert Point(3, 4) in result
    assert Point(3, -4) in result


def test_vertical_intersections():
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(0, 6), 5)

    result = circle_circle_intersections(c1, c2)

    assert len(result) == 2
    assert Point(4, 3) in result
    assert Point(-4, 3) in result

# Verify mathematical correctenss
@pytest.mark.parametrize("x1, y1, r1, x2, y2, r2", [
    (0, 0, 5, 6, 0, 3),
    (0, 0, 5, 6, 0, 5),
    (1, 2, 4, 5, 5, 4),
    (-3, -2, 5, 2, 2, 5),
])
def test_intersections_belong_to_both_circles(
    x1, y1, r1, x2, y2, r2
):
    c1 = Circle(Point(x1, y1), r1)
    c2 = Circle(Point(x2, y2), r2)

    result = circle_circle_intersections(c1, c2)

    assert len(result) == 2
    assert result[0] != result[1]

    for point in result:
        assert c1.is_on_circle(point)
        assert c2.is_on_circle(point)

# Test the foundation of Euclid's first preposition
def test_equilateral_triangle_intersections():
    a = Point(0, 0)
    b = Point(6, 0)

    c1 = Circle(a, 6)
    c2 = Circle(b, 6)

    result = circle_circle_intersections(c1, c2)

    assert len(result) == 2

    for point in result:
        assert point.get_x() == pytest.approx(3)
        assert abs(point.get_y()) == pytest.approx(3 * math.sqrt(3))
        assert a.distance_to(point) == pytest.approx(6)
        assert b.distance_to(point) == pytest.approx(6)