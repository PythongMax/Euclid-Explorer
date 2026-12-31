from __future__ import annotations

import math

from src.maths_framework.point import Point
from src.maths_framework.validation import validate_positive_number


class Circle:
    """Represents a circle in two-dimensional Euclidean space."""

    def __init__(self, center: Point, radius: float) -> None:
        """Initialize a circle with a center and a positive radius.

        Args:
            center: The center of the circle.
            radius: The radius of the circle.

        Raises:
            TypeError: If the center or radius has an invalid type.
            ValueError: If the radius is non-positive or non-finite.
        """
        if not isinstance(center, Point):
            raise TypeError("Center must be a Point object")

        validate_positive_number(radius, "Radius")

        self._center = center
        self._radius = radius

    def get_center(self) -> Point:
        """Return the center of the circle."""
        return self._center

    def get_radius(self) -> float:
        """Return the radius of the circle."""
        return self._radius

    def diameter(self) -> float:
        """Return the diameter of the circle."""
        return self.get_radius() * 2

    def circumference(self) -> float:
        """Return the circumference of the circle."""
        return math.pi * 2 * self.get_radius()

    def area(self) -> float:
        """Return the area enclosed by the circle."""
        return math.pi * self.get_radius() ** 2

    def contains(self, point: Point) -> bool:
        """Determine whether a point is inside or on the circle."""
        if not isinstance(point, Point):
            raise TypeError("The point must be a Point object")

        distance = self.get_center().distance_to(point)
        radius = self.get_radius()

        return distance < radius or math.isclose(distance, radius)
    
    def is_on_circle(self, point: Point) -> bool:
        """Determine whether a point lies on the circumference."""
        if not isinstance(point, Point):
            raise TypeError("The point must be a Point object")
        
        distance = self.get_center().distance_to(point)
        radius = self.get_radius()
        
        return math.isclose(distance, radius)

    def __eq__(self, other: object) -> bool:
        """Determine whether two circles are equal."""
        if not isinstance(other,Circle):
            return NotImplemented

        return self.get_center() == other.get_center() and self.get_radius() == other.get_radius()

    def __repr__(self) -> str:
        """Return the string representation of the circle."""
        return f"Circle({self.get_center()},{self.get_radius()})"
