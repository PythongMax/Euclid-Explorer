from __future__ import annotations

from src.maths_framework.point import Point


class Segment:
    """Represents a line segment in two-dimensional Euclidean space."""

    def __init__(self, start: Point, end: Point) -> None:
        """Initialize a segment with two distinct endpoints.

        Args:
            start: The starting point.
            end: The ending point.

        Raises:
            TypeError: If either endpoint is not a Point.
            ValueError: If the endpoints are identical.
        """
        if not isinstance(start, Point) or not isinstance(end, Point):
            raise TypeError("Both start and end must be Point objects")

        if start == end:
            raise ValueError("Start and end must not be identical")

        self._start = start
        self._end = end

    def get_start(self) -> Point:
        """Return the starting point."""
        return self._start

    def get_end(self) -> Point:
        """Return the ending point."""
        return self._end

    def length(self) -> float:
        """Return the length of the segment."""
        return self.get_start().distance_to(self.get_end())

    def midpoint(self) -> Point:
        """Return the midpoint of the segment."""
        return self.get_start().midpoint(self.get_end())

    def __repr__(self) -> str:
        """Return the string representation of the segment."""
        return f"Segment({self.get_start()},{self.get_end()})"

    def __eq__(self, other: object) -> bool:
        """Determine whether two segments have the same endpoints."""

        if not isinstance(other, Segment):
            return NotImplemented

        return (
            self.get_start() == other.get_start()
            and self.get_end() == other.get_end()
        ) or (
            self.get_start() == other.get_end()
            and self.get_end() == other.get_start()
        )