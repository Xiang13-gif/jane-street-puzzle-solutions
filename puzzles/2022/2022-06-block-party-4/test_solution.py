import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("block_party_4_solution", Path(__file__).with_name("solution.py"))
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
GIVENS, answer, regions, solve = MODULE.GIVENS, MODULE.answer, MODULE.regions, MODULE.solve


def test_region_partition_matches_the_encoded_grid() -> None:
    partition = regions()
    assert sorted(len(region) for region in partition) == [1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 6, 6, 7, 9, 9, 10, 10]
    assert sorted(cell for region in partition for cell in region) == list(range(100))


def test_solution_respects_givens_and_final_answer() -> None:
    grid = solve()
    flat = tuple(value for row in grid for value in row)
    assert all(flat[cell] == value for cell, value in GIVENS.items())
    assert answer(grid) == 24_405_360


def test_solution_satisfies_every_distance_rule() -> None:
    flat = tuple(value for row in solve() for value in row)
    for cell, value in enumerate(flat):
        closest = min(abs(cell // 10 - other // 10) + abs(cell % 10 - other % 10) for other, other_value in enumerate(flat) if other != cell and other_value == value)
        assert closest == value
