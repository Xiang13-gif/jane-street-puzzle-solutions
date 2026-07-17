import json
from pathlib import Path

from repository_report import ROOT, failed_test_ids, stale_index_files


def test_failed_test_ids_extracts_pytest_short_summary_nodes() -> None:
    output = """\
FAILED tests/test_example.py::test_one - AssertionError
FAILED puzzles/2023/example/test_solution.py::test_two - ValueError
"""
    assert failed_test_ids(output) == [
        "tests/test_example.py::test_one",
        "puzzles/2023/example/test_solution.py::test_two",
    ]


def test_current_generated_indexes_match_the_manifest() -> None:
    entries = json.loads((ROOT / "data" / "puzzles.json").read_text(encoding="utf-8"))["entries"]
    assert stale_index_files(entries) == []
