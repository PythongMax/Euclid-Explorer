import math

import pytest

from src.maths_framework.point import Point
from src.maths_framework.circle import Circle


@pytest.mark.parametrize("x, y, radius", [
    (0, 0, 5),
    (2, 3, 10),
    (-4, -7, 2.5),
    (1.5, 3.7, 0.5),
])
def test_circle_constructor(x, y, radius):
    center = Point(x, y)
    circle = Circle(center, radius)

    assert circle.get_center() == center
    assert circle.get_radius() == radius


@pytest.mark.parametrize("center", [
    None, True, False, "hello", 5, (0, 0),
])
def test_circle_rejects_invalid_center(center):
    with pytest.raises(TypeError):
        Circle(center, 5)


@pytest.mark.parametrize("radius", [
    None, True, False, "5", [5],
])
def test_circle_rejects_invalid_radius_type(radius):
    with pytest.raises(TypeError):
        Circle(Point(0, 0), radius)


@pytest.mark.parametrize("radius", [
    0, -1, -5.5,
    float("inf"),
    float("-inf"),
    float("nan"),
])
def test_circle_rejects_invalid_radius_value(radius):
    with pytest.raises(ValueError):
        Circle(Point(0, 0), radius)

@pytest.mark.parametrize("radius, expected", [
    (1, 2),
    (5, 10),
    (2.5, 5),
    (0.5, 1),
])
def test_circle_diameter(radius, expected):
    circle = Circle(Point(0, 0), radius)

    assert circle.diameter() == pytest.approx(expected)


@pytest.mark.parametrize("radius, expected", [
    (1, 2 * math.pi),
    (5, 10 * math.pi),
    (2.5, 5 * math.pi),
    (0.5, math.pi),
])
def test_circle_circumference(radius, expected):
    circle = Circle(Point(0, 0), radius)

    assert circle.circumference() == pytest.approx(expected)


@pytest.mark.parametrize("radius, expected", [
    (1, math.pi),
    (5, 25 * math.pi),
    (2.5, 6.25 * math.pi),
    (0.5, 0.25 * math.pi),
])
def test_circle_area(radius, expected):
    circle = Circle(Point(0, 0), radius)

    assert circle.area() == pytest.approx(expected)

@pytest.mark.parametrize("x, y, expected", [
    (0, 0, True),
    (1, 1, True),
    (3, 4, True),
    (-3, -4, True),
    (5, 0, True),
    (6, 0, False),
    (10, 10, False),
])
def test_circle_contains(x, y, expected):
    circle = Circle(Point(0, 0), 5)

    assert circle.contains(Point(x, y)) is expected


@pytest.mark.parametrize("x, y, expected", [
    (3, 4, True),
    (-3, -4, True),
    (5, 0, True),
    (0, -5, True),
    (0, 0, False),
    (1, 1, False),
    (6, 0, False),
])
def test_is_on_circle(x, y, expected):
    circle = Circle(Point(0, 0), 5)

    assert circle.is_on_circle(Point(x, y)) is expected


@pytest.mark.parametrize("point", [
    None, True, "hello", 5, (3, 4),
])
def test_contains_rejects_invalid_point(point):
    circle = Circle(Point(0, 0), 5)

    with pytest.raises(TypeError):
        circle.contains(point)


@pytest.mark.parametrize("point", [
    None, True, "hello", 5, (3, 4),
])
def test_is_on_circle_rejects_invalid_point(point):
    circle = Circle(Point(0, 0), 5)

    with pytest.raises(TypeError):
        circle.is_on_circle(point)

def test_circle_floating_point_precision():
    circle = Circle(Point(0, 0), 0.3)
    point = Point(0.1 + 0.2, 0)

    assert circle.is_on_circle(point)
    assert circle.contains(point)


def test_circle_with_non_origin_center():
    circle = Circle(Point(2, 3), 5)

    assert circle.contains(Point(2, 3))
    assert circle.is_on_circle(Point(5, 7))
    assert not circle.contains(Point(10, 10))

def test_equal_circles():
    a = Circle(Point(0, 0), 5)
    b = Circle(Point(0, 0), 5)

    assert a == b


def test_circles_with_different_centers():
    a = Circle(Point(0, 0), 5)
    b = Circle(Point(1, 2), 5)

    assert a != b


def test_circles_with_different_radii():
    a = Circle(Point(0, 0), 5)
    b = Circle(Point(0, 0), 10)

    assert a != b


def test_circle_comparison_with_invalid_type():
    circle = Circle(Point(0, 0), 5)

    assert circle.__eq__("hello") is NotImplemented


def test_circle_repr():
    circle = Circle(Point(2, 3), 5)

    assert repr(circle) == "Circle(Point(2, 3),5)"