from __future__ import annotations

import math

from src.maths_framework.validation import validate_number

class Point:
    """Represents a point in two-dimensional Euclidean space."""

    def __init__(self, x: float, y: float) -> None:
        """Initialize a point with two coordinates.

    Args:
        x: The x-coordinate.
        y: The y-coordinate.

    Raises:
        TypeError: If either coordinate is not a valid number.
        ValueError: If either coordinate is infinite or NaN.
    """
        validate_number(x, "x")
        validate_number(y, "y")

        self._x = x
        self._y = y

    def get_x(self) -> float:
        """Return the x-coordinate."""
        return self._x

    def get_y(self) -> float:
        """Return the y-coordinate."""
        return self._y

    def __repr__(self) -> str:
        """Return the string representation of the point."""
        return f"Point({self.get_x()}, {self.get_y()})"

    def __eq__(self, other: object) -> bool:
        """Determine whether two points have equal coordinates."""
        if not isinstance(other, Point):
            return NotImplemented

        return self.get_x() == other.get_x() and self.get_y() == other.get_y()

    def distance_to(self, other: Point) -> float:
        """Calculate the Euclidean distance to another point.

        Args:
            other: The point to calculate the distance to.

        Returns:
            The Euclidean distance between the two points.

        Raises:
            TypeError: If other is not a Point object.
        """
        if not isinstance(other, Point):
            raise TypeError("Other must be a Point object")

        dx = other.get_x() - self.get_x()
        dy = other.get_y() - self.get_y()

        return math.sqrt(dx**2 + dy**2)

    def midpoint(self, other: Point) -> Point:
        """Calculate the midpoint between two points.

        Args:
            other: The second point.

        Returns:
            A new Point representing the midpoint.

        Raises:
            TypeError: If other is not a Point object.
        """
        if not isinstance(other, Point):
            raise TypeError("Other must be a Point object")

        mid_x = (self.get_x() + other.get_x()) / 2
        mid_y = (self.get_y() + other.get_y()) / 2

        return Point(mid_x, mid_y)
