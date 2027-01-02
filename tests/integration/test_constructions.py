import math

import pytest

from src.maths_framework.point import Point
from src.maths_framework.segment import Segment
from src.services.constructions import construct_equilateral_triangle

# Testing equilateral triangle construction
@pytest.mark.parametrize("x1, y1, x2, y2", [
    (0, 0, 6, 0),       # Horizontal base
    (0, 0, 0, 6),       # Vertical base
    (0, 0, 3, 4),       # Diagonal base
    (-3, -2, 4, 5),     # Negative coordinates
    (-5, -5, -2, -1),   # Entirely negative coordinates
    (1.5, 2.5, 4.5, 6.5),  # Floating-point coordinates
    (6, 0, 0, 0),       # Reversed endpoints
])
def test_construct_equilateral_triangle(x1, y1, x2, y2):
    start = Point(x1, y1)
    end = Point(x2, y2)

    base = Segment(start, end)

    a, b, c = construct_equilateral_triangle(base)

    assert a == start
    assert b == end
    assert isinstance(c, Point)

    assert c != a
    assert c != b

    ab = a.distance_to(b)
    ac = a.distance_to(c)
    bc = b.distance_to(c)

    assert math.isclose(ab, ac)
    assert math.isclose(ab, bc)
    assert math.isclose(ac, bc)

# Test invalid inputs
@pytest.mark.parametrize("invalid_base", [
    None,
    True,
    False,
    5,
    "hello",
    Point(0, 0),
    (0, 0),
    [1, 2],
])
def test_construct_equilateral_triangle_invalid_base(invalid_base):
    with pytest.raises(TypeError, match="Base must be a Segment object"):
        construct_equilateral_triangle(invalid_base)

# Testing exact expected coordinates
def test_equilateral_triangle_expected_coordinates():
    base = Segment(Point(0, 0), Point(6, 0))

    a, b, c = construct_equilateral_triangle(base)

    assert c.get_x() == pytest.approx(3)
    assert abs(c.get_y()) == pytest.approx(3 * math.sqrt(3))
    
# Testing intersection failure
@pytest.mark.parametrize("intersections", [
    [],
    [Point(1, 1)],
])
def test_equilateral_triangle_invalid_intersections(
    monkeypatch, intersections
):
    def fake_intersections(circle1, circle2):
        return intersections

    monkeypatch.setattr(
        "src.services.constructions.circle_circle_intersections",
        fake_intersections,
    )

    base = Segment(Point(0, 0), Point(6, 0))

    with pytest.raises(ValueError, match="Expected two intersection points"):
        construct_equilateral_triangle(base)