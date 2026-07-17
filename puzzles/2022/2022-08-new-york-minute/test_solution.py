import importlib.util
from pathlib import Path
import sys

SPEC = importlib.util.spec_from_file_location(
    "new_york_minute_solution", Path(__file__).with_name("solution.py")
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_metric_prefix_substitution_examples() -> None:
    assert MODULE.encode_task("Central Park") == "meptrzlfzrk"
    assert MODULE.encode_task("Statue of Liberty") == "stztueoaliberty"
    assert MODULE.decode_character("z") == "a"
    assert MODULE.decode_character("Y") == "Y"


def test_all_23_tasks_have_unique_placements() -> None:
    placements = MODULE.task_placements()
    assert len(placements) == 23
    assert len({placement.text for placement in placements}) == 23


def test_short_bus_decoy_and_final_extraction() -> None:
    assert len(MODULE.find_word("bus")) == 2
    assert MODULE.extract_answer() == "Little Italy"
