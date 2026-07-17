"""Decode the derived binary evidence for Game Night! without copying its word boards."""

from __future__ import annotations

from dataclasses import dataclass


BitRow = tuple[int, int, int, int, int]
BitRows = tuple[BitRow, ...]

# These are manually derived Boolean masks, not a transcription of the
# 75-word puzzle boards.  Each row is displayed left-to-right and uses 1 for a
# word satisfying the current property.  Keeping derived masks here lets the
# repository reproduce the arithmetic while respecting the source material.
CATEGORY_BITS: BitRows = (
    (1, 0, 0, 1, 1), (0, 0, 0, 1, 1), (1, 0, 0, 1, 0),
    (0, 0, 0, 0, 1), (0, 0, 0, 1, 0), (0, 0, 0, 1, 0),
    (0, 1, 1, 0, 0), (0, 0, 1, 0, 1), (1, 0, 0, 1, 1),
    (1, 0, 1, 0, 1), (0, 1, 1, 0, 1), (0, 1, 1, 1, 1),
    (0, 0, 1, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 0, 0),
)
ODD_SCRABBLE_BITS: BitRows = (
    (0, 1, 1, 0, 0), (0, 1, 1, 1, 1), (0, 1, 1, 1, 0),
    (0, 0, 1, 1, 1), (0, 0, 1, 0, 1), (1, 0, 0, 1, 0),
    (1, 0, 1, 0, 0), (0, 1, 0, 0, 0), (0, 0, 0, 0, 1),
    (0, 1, 1, 1, 0), (0, 0, 1, 1, 0), (0, 1, 0, 0, 1),
    (1, 0, 1, 1, 0), (0, 0, 1, 0, 1), (0, 0, 0, 0, 0),
)
LONGER_THAN_FIVE_BITS: BitRows = (
    (0, 1, 1, 0, 1), (0, 1, 0, 0, 1), (0, 0, 1, 0, 0),
    (0, 0, 1, 0, 0), (0, 1, 1, 0, 0), (0, 0, 1, 0, 1),
    (0, 1, 1, 0, 0), (0, 0, 1, 0, 1), (1, 0, 1, 0, 0),
    (1, 0, 1, 0, 0), (0, 0, 1, 0, 1), (1, 0, 0, 1, 0),
    (0, 1, 1, 1, 1), (0, 0, 1, 1, 0), (0, 0, 0, 0, 0),
)

# These are the five middle letters manually observed in the one residual row.
# They are derived answer-extraction facts, not a copied word list.
RESIDUAL_MIDDLE_LETTERS = ("S", "I", "E", "V", "E")


@dataclass(frozen=True)
class Decoding:
    """One five-bit decoding pass over the fifteen rows."""

    bits: BitRows
    text: str


def letter_from_bits(bits: tuple[int, ...]) -> str:
    """Convert five binary digits to 1=A through 26=Z, with zero as a blank."""
    if len(bits) != 5 or any(bit not in (0, 1) for bit in bits):
        raise ValueError("exactly five binary digits are required")
    value = sum(bit << (4 - index) for index, bit in enumerate(bits))
    if value == 0:
        return " "
    if not 1 <= value <= 26:
        raise ValueError(f"binary value {value} has no alphabetic decoding")
    return chr(ord("A") + value - 1)


def decode(bits: BitRows) -> Decoding:
    """Validate and decode fifteen derived five-bit rows."""
    if len(bits) != 15:
        raise ValueError("the puzzle has exactly fifteen binary rows")
    return Decoding(bits, "".join(letter_from_bits(row) for row in bits))


def residual_row_index(*passes: Decoding) -> int:
    """Return the unique row that is all zero in every supplied pass."""
    if not passes:
        raise ValueError("at least one decoding pass is required")
    indexes = tuple(
        index
        for index, rows in enumerate(zip(*(item.bits for item in passes)))
        if all(row == (0, 0, 0, 0, 0) for row in rows)
    )
    if len(indexes) != 1:
        raise ValueError(f"expected one all-zero residual row, got {indexes}")
    return indexes[0]


def extract_middle_letters(letters: tuple[str, ...]) -> str:
    """Join a validated sequence of single uppercase middle letters."""
    if len(letters) != 5 or any(len(letter) != 1 or not letter.isupper() for letter in letters):
        raise ValueError("exactly five single uppercase letters are required")
    return "".join(letters)


def solve() -> str:
    """Decode the recursive instructions and return their residual-row word."""
    passes = (
        decode(CATEGORY_BITS),
        decode(ODD_SCRABBLE_BITS),
        decode(LONGER_THAN_FIVE_BITS),
    )
    expected = ("SCRABBLESUMODD ", "LONGERTHANFIVE ", "MIDDLELETTEROF ")
    actual = tuple(item.text for item in passes)
    if actual != expected:
        raise ValueError(f"unexpected instruction sequence: {actual}")
    if residual_row_index(*passes) != 14:
        raise ValueError("the residual row must be the fifteenth displayed row")
    return extract_middle_letters(RESIDUAL_MIDDLE_LETTERS)


def main() -> None:
    """Print the recursive messages and final word."""
    for label, bits in (
        ("category bits", CATEGORY_BITS),
        ("odd Scrabble bits", ODD_SCRABBLE_BITS),
        ("length bits", LONGER_THAN_FIVE_BITS),
    ):
        print(f"{label}: {decode(bits).text!r}")
    print(f"answer = {solve()}")


if __name__ == "__main__":
    main()
