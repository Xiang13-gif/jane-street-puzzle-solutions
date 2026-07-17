"""Reconstruct and verify the New York Minute word search."""

from __future__ import annotations

from dataclasses import dataclass

GRID = (
    "YtimoiczrYzwbus",
    "tegcirbpYlkoorb",
    "retpemplompilzY",
    "erhighlipetzxiz",
    "btmloisterslicp",
    "isstopestreetrk",
    "llteczerepzucze",
    "almeptrzlfzrkue",
    "oztbropxyoolegs",
    "ewuipwotzerokzt",
    "usgrzpcmeptrzlz",
    "ttzlmopeYislzpc",
    "zerzuqsposiczμi",
    "tlepputcpzllohu",
    "srzbzyYpewnseuμ",
)

# Moving one rung toward smaller SI prefixes:
# deci -> centi -> milli -> micro -> nano -> pico -> femto -> atto
# -> zepto -> yocto.
ENCODE = str.maketrans(
    {"d": "c", "c": "m", "m": "μ", "μ": "n", "n": "p",
     "p": "f", "f": "a", "a": "z", "z": "y"}
)
DECODE = str.maketrans(
    {"c": "d", "m": "c", "μ": "m", "n": "μ", "p": "n",
     "f": "p", "a": "f", "z": "a", "y": "z"}
)

# "New Museum" uses μ as a rebus for its initial "mu" syllable before encoding.
TASKS = (
    "Bronx Zoo", "Brooklyn Bridge", "Central Park", "Chinatown",
    "Cloisters", "Coney Island", "Duane Reade", "Grand Central",
    "High Line", "Holland Tunnel", "Koreatown", "La Guardia",
    "Lincoln Center", "Madison Square", "newμseum", "Radio City",
    "Statue of Liberty", "Stone Street", "subway", "taxi",
    "Wall Street", "Yankee Stadium", "Zabars",
)

DIRECTIONS = (
    (-1, -1), (-1, 0), (-1, 1), (0, -1),
    (0, 1), (1, -1), (1, 0), (1, 1),
)

Coordinate = tuple[int, int]


@dataclass(frozen=True)
class Placement:
    """One straight-line word-search placement."""

    text: str
    encoded: str
    cells: tuple[Coordinate, ...]


def compact(text: str) -> str:
    """Remove spaces and normalize a task name for the grid."""
    return "".join(text.lower().split())


def encode_task(text: str) -> str:
    """Apply the one-rung metric-prefix substitution to a task."""
    return compact(text).translate(ENCODE)


def find_word(word: str) -> tuple[tuple[Coordinate, ...], ...]:
    """Find every case-insensitive straight-line occurrence of ``word``."""
    height, width = len(GRID), len(GRID[0])
    matches: list[tuple[Coordinate, ...]] = []
    for row in range(height):
        for column in range(width):
            for delta_row, delta_column in DIRECTIONS:
                cells = tuple(
                    (row + index * delta_row, column + index * delta_column)
                    for index in range(len(word))
                )
                if not all(0 <= r < height and 0 <= c < width for r, c in cells):
                    continue
                candidate = "".join(GRID[r][c] for r, c in cells)
                if candidate.casefold() == word.casefold():
                    matches.append(cells)
    return tuple(matches)


def task_placements() -> tuple[Placement, ...]:
    """Return the unique placement of each of the 23 encoded tasks."""
    result: list[Placement] = []
    for task in TASKS:
        encoded = encode_task(task)
        matches = find_word(encoded)
        if len(matches) != 1:
            raise ValueError(f"{task!r} has {len(matches)} placements, expected 1")
        result.append(Placement(task, encoded, matches[0]))
    return tuple(result)


def decode_character(character: str) -> str:
    """Undo the prefix substitution while preserving intentional uppercase Y."""
    return character if character == "Y" else character.translate(DECODE)


def extract_answer() -> str:
    """Cross the tasks and the disallowed three-letter BUS decoy."""
    covered = {cell for placement in task_placements() for cell in placement.cells}

    # There are two BUS occurrences.  One lies wholly inside SUBWAY; the other
    # contributes the two otherwise extraneous residual letters.  The explicit
    # minimum length of four identifies BUS as the short decoy, not a 24th task.
    candidates: list[str] = []
    for bus_cells in find_word("bus"):
        remaining = [
            decode_character(GRID[row][column])
            for row in range(len(GRID))
            for column in range(len(GRID[row]))
            if (row, column) not in covered | set(bus_cells)
        ]
        phrase = "".join(remaining).casefold()
        if phrase == "littleitaly":
            candidates.append(phrase)
    if candidates != ["littleitaly"]:
        raise ValueError("answer extraction was not unique")
    return "Little Italy"


def main() -> None:
    """Print all verified tasks and the final meeting place."""
    for placement in task_placements():
        print(f"{placement.text}: {placement.encoded} {placement.cells[0]}->{placement.cells[-1]}")
    print(f"answer = {extract_answer()}")


if __name__ == "__main__":
    main()
