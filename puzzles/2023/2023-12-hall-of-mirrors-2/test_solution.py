"""Deterministic checks for the Hall of Mirrors 2 extraction certificate."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location("hall_of_mirrors_2_solution", Path(__file__).with_name("solution.py"))
assert SPEC is not None and SPEC.loader is not None
solution = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = solution
SPEC.loader.exec_module(solution)


def test_panel_extraction_matches_final_phrase() -> None:
    assert len(solution.PANEL_LETTERS) == 16
    assert solution.decode_panels(solution.PANEL_LETTERS) == "SEASON'S GREETINGS"
    assert solution.answer() == "SEASON'S GREETINGS"


def test_apostrophe_position_is_explicit() -> None:
    assert solution.APOSTROPHE_AFTER == 6
    assert solution.answer()[6] == "'"


@pytest.mark.parametrize(
    "letters",
    [
        solution.PANEL_LETTERS[:-1],
        solution.PANEL_LETTERS + ("X",),
        ("S",) * 15 + ("12",),
        ("S",) * 15 + ("s",),
    ],
)
def test_invalid_panel_certificates_are_rejected(letters: tuple[str, ...]) -> None:
    with pytest.raises(ValueError):
        solution.decode_panels(letters)
