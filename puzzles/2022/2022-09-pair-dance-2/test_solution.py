import importlib.util
from pathlib import Path
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "pair_dance_2_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_pair_signature_and_normalization() -> None:
    assert MODULE.pair_distance_signature("Appall") == (3, 1, 1)
    assert MODULE.pair_distance_signature("Hot Shots!") == (4, 4, 4, 4)


def test_invalid_unpaired_letters_are_rejected() -> None:
    with pytest.raises(ValueError, match="exactly twice"):
        MODULE.pair_distance_signature("ABCA")


def test_every_clue_answer_reproduces_its_tuple() -> None:
    MODULE.validate_entries()
    assert len(MODULE.ENTRIES) == 12


def test_marked_extraction_and_final_answer() -> None:
    assert MODULE.extract_letters() == "PANCCHHENPEA"
    assert sorted(MODULE.extract_letters()) == sorted(MODULE.FINAL_WORD)
    assert MODULE.solve() == ("HAPPENCHANCE", (7, 7, 1, 7, 4, 4))
