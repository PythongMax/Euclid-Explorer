from __future__ import annotations

from src.maths_framework.point import Point
from src.maths_framework.segment import Segment
from src.maths_framework.circle import Circle


class ProofStep:
    """Represents a single step in a geometrical construction."""

    def __init__(
        self,
        description: str,
        geometry: Point | Segment | Circle,
    ) -> None:
        """Initialize a geometrical proof step.

        Args:
            description: A textual explanation of the step.
            geometry: The geometrical object being constructed.

        Raises:
            TypeError: If the description or geometry has an invalid type.
            ValueError: If the description is empty or whitespace only.
        """
        if not isinstance(description, str):
            raise TypeError("Description must be a string")

        if not description.strip():
            raise ValueError("Description cannot be empty")

        if not isinstance(geometry, Point | Segment | Circle):
            raise TypeError(
                "Geometry must be a Point, Segment or Circle object"
            )

        self._description = description
        self._geometry = geometry

    def get_description(self) -> str:
        """Return the description of the proof step."""
        return self._description

    def get_geometry(self) -> Point | Segment | Circle:
        """Return the geometrical object of the proof step."""
        return self._geometry

    def __repr__(self) -> str:
        """Return the string representation of the proof step."""
        return f"ProofStep({self.get_description()!r}, {self.get_geometry()!r})"