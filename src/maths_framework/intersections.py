from __future__ import annotations

import math

from src.maths_framework.point import Point
from src.maths_framework.circle import Circle


def circle_circle_intersections(
    circle1: Circle,
    circle2: Circle
) -> list[Point]:
    """Calculate the intersection points of two circles.

    Args:
        circle1: The first circle.
        circle2: The second circle.

    Returns:
        An empty list if the circles do not intersect.
        A list containing one Point if the circles are tangent.
        A list containing two Points if the circles intersect twice.

    Raises:
        TypeError: If either argument is not a Circle object.
        ValueError: If the circles are coincident.
    """
    if not isinstance(circle1,Circle) or not isinstance(circle2,Circle):
        raise TypeError("Both circles must be Circle objects")
    
    center1 = circle1.get_center() 
    center2 = circle2.get_center()

    r1 = circle1.get_radius() 
    r2 = circle2.get_radius() 

    d = center1.distance_to(center2)

    if circle1 == circle2:
        raise ValueError("The circles are coincident")

    if d > r1 + r2:
        return []

    if d < abs(r1 - r2):
        return []

    a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
    h = math.sqrt(max(0.0, r1 ** 2 - a ** 2))

    dx = center2.get_x() - center1.get_x()
    dy = center2.get_y() - center1.get_y()

    Mx = center1.get_x() + a * dx / d
    My = center1.get_y() + a * dy / d

    # Handle tangent circles
    if h <= 1e-9 * min(r1, r2):
        return [Point(Mx, My)]

    # Calculate the first intersection point
    x3 = Mx - h * dy / d
    y3 = My + h * dx / d

    # Calculate the second intersection point
    x4 = Mx + h * dy / d
    y4 = My - h * dx / d

    return [Point(x3, y3), Point(x4, y4)]