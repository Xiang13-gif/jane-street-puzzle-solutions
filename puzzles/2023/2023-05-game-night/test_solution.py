import importlib.util
from pathlib import Path
import sys

import pytest


SPEC = importlib.util.spec_from_file_location(
    "game_night_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_derived_masks_decode_the_three_recursive_instructions() -> None:
    assert MODULE.decode(MODULE.CATEGORY_BITS).text == "SCRABBLESUMODD "
    assert MODULE.decode(MODULE.ODD_SCRABBLE_BITS).text == "LONGERTHANFIVE "
    assert MODULE.decode(MODULE.LONGER_THAN_FIVE_BITS).text == "MIDDLELETTEROF "


def test_binary_decoder_rejects_non_letters() -> None:
    assert MODULE.letter_from_bits((1, 0, 0, 1, 1)) == "S"
    assert MODULE.letter_from_bits((0, 0, 0, 0, 0)) == " "
    with pytest.raises(ValueError, match="no alphabetic"):
        MODULE.letter_from_bits((1, 1, 1, 1, 1))
    with pytest.raises(ValueError, match="exactly five"):
        MODULE.letter_from_bits((1, 0))


def test_residual_row_is_unique_and_extracts_the_answer() -> None:
    passes = tuple(
        MODULE.decode(bits)
        for bits in (
            MODULE.CATEGORY_BITS,
            MODULE.ODD_SCRABBLE_BITS,
            MODULE.LONGER_THAN_FIVE_BITS,
        )
    )
    assert MODULE.residual_row_index(*passes) == 14
    assert MODULE.extract_middle_letters(MODULE.RESIDUAL_MIDDLE_LETTERS) == "SIEVE"
    assert MODULE.solve() == "SIEVE"


def test_input_validation_for_rows_and_middle_letters() -> None:
    with pytest.raises(ValueError, match="fifteen"):
        MODULE.decode(MODULE.CATEGORY_BITS[:-1])
    with pytest.raises(ValueError, match="single uppercase"):
        MODULE.extract_middle_letters(("S", "I", "eve", "V", "E"))
    with pytest.raises(ValueError, match="at least one"):
        MODULE.residual_row_index()
