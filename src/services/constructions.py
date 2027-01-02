from __future__ import annotations

from src.maths_framework.point import Point
from src.maths_framework.segment import Segment
from src.maths_framework.circle import Circle
from src.maths_framework.intersections import (
    circle_circle_intersections,
)


def construct_equilateral_triangle(
    base: Segment,
) -> tuple[Point, Point, Point]:
    """Construct an equilateral triangle on a given segment.

    Args:
        base: The segment on which the triangle is constructed.

    Returns:
        A tuple containing the three vertices of the triangle.

    Raises:
        TypeError: If the base is not a Segment object.
        ValueError: If two intersection points cannot be obtained.
    """
    if not isinstance(base, Segment):
        raise TypeError("Base must be a Segment object")

    a = base.get_start()
    b = base.get_end()

    radius = base.length()

    circle1 = Circle(a, radius)
    circle2 = Circle(b, radius)

    intersections = circle_circle_intersections(circle1, circle2)

    if len(intersections) != 2:
        raise ValueError("Expected two intersection points")

    c = intersections[0]

    return a, b, c