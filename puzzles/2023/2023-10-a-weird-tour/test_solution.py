"""Exact checks for the A Weird Tour vowel-permutation certificate."""

from __future__ import annotations

import importlib.util
from itertools import combinations
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "a_weird_tour_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_known_names_have_the_required_vowel_orders() -> None:
    """Representative single- and multi-word entries preserve their signatures."""
    assert MODULE.vowel_signature("facetious") == "aeiou"
    assert MODULE.vowel_signature("reading up on") == "eaiuo"
    assert MODULE.vowel_signature("burst into tears") == "uioea"
    assert MODULE.vowel_signature("subcontinental") == "uoiea"


def test_every_vowel_pair_is_used_once() -> None:
    """The ten moves are precisely the ten transpositions on five vowels."""
    expected = {frozenset(pair) for pair in combinations(MODULE.VOWELS, 2)}
    observed = {frozenset(pair) for pair in MODULE.SWAP_SCHEDULE}
    assert len(MODULE.SWAP_SCHEDULE) == 10
    assert observed == expected


def test_route_is_the_expected_distinct_sequence_of_regions() -> None:
    """Successive swaps generate the certified eleven-stop vowel route."""
    assert MODULE.route_orders() == (
        "aeiou",
        "eaiou",
        "eaiuo",
        "eauio",
        "euaio",
        "ueaio",
        "ueiao",
        "ueioa",
        "uieoa",
        "uioea",
        "uoiea",
    )
    assert len(MODULE.all_region_orders()) == 120
    assert len(set(MODULE.route_orders())) == 11


def test_extraction_and_missing_name_form_an_exact_certificate() -> None:
    """The selected letters identify a group element and its missing order."""
    assert MODULE.extract_meta_clue() == "groupelement"
    assert MODULE.vowel_signature(MODULE.MISSING_NAME) == "euaio"
    assert MODULE.answer() == "PERMUTATION"


def test_complete_validation_report() -> None:
    """The public verifier checks all answers, route states, and extraction data."""
    report = MODULE.validate_solution()
    assert report.region_count == 120
    assert report.extracted_clue == "group element"
    assert report.answer == "PERMUTATION"


def test_invalid_orders_swaps_and_indexes_are_rejected() -> None:
    """Boundary errors cannot silently create a false regional certificate."""
    with pytest.raises(ValueError, match="exactly once"):
        MODULE.route_orders("aeiouu")
    with pytest.raises(ValueError, match="distinct vowels"):
        MODULE.swap_vowels("aeiou", "a", "a")
    with pytest.raises(ValueError, match="outside"):
        MODULE.indexed_letter("facetious", 0)
    with pytest.raises(ValueError, match="eleven"):
        MODULE.extract_meta_clue(("facetious",))
