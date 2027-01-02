import pytest

from src.domain.proof_step import ProofStep
from src.maths_framework.point import Point
from src.maths_framework.segment import Segment
from src.maths_framework.circle import Circle


@pytest.mark.parametrize("geometry", [
    Point(0, 0),
    Segment(Point(0, 0), Point(3, 4)),
    Circle(Point(0, 0), 5),
])
def test_proof_step_constructor(geometry):
    step = ProofStep("Draw geometry", geometry)

    assert step.get_description() == "Draw geometry"
    assert step.get_geometry() == geometry


@pytest.mark.parametrize("description", [
    None, 5, True, 3.14, [],
])
def test_invalid_description_type(description):
    with pytest.raises(TypeError):
        ProofStep(description, Point(0, 0))


@pytest.mark.parametrize("description", [
    "", " ", "    ", "\t", "\n",
])
def test_empty_description(description):
    with pytest.raises(ValueError):
        ProofStep(description, Point(0, 0))


@pytest.mark.parametrize("geometry", [
    None, 5, True, "hello", (0, 0), [],
])
def test_invalid_geometry(geometry):
    with pytest.raises(TypeError):
        ProofStep("Draw geometry", geometry)


def test_proof_step_repr():
    step = ProofStep("Draw point A", Point(0, 0))

    assert repr(step) == "ProofStep('Draw point A', Point(0, 0))"