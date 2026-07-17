#!/usr/bin/env python3
"""Print a transparent progress report for the independently maintained archive."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

from build_index import END as INDEX_END
from build_index import START as INDEX_START
from build_index import generated
from validate_bilingual_content import validate as bilingual_errors
from validate_metadata import validate as metadata_errors

ROOT = Path(__file__).resolve().parents[1]


def failed_test_ids(output: str) -> list[str]:
    """Extract pytest node IDs from ordinary short-summary failure lines."""
    return re.findall(r"^FAILED\s+([^\s]+)", output, re.MULTILINE)


def test_failures() -> list[str]:
    """Run the suite once and return failed node IDs or a transparent fallback."""
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if result.returncode == 0:
        return []
    failures = failed_test_ids(result.stdout)
    return failures or [f"pytest exited {result.returncode}; inspect its output directly"]


def stale_index_files(entries: list[dict[str, object]]) -> list[str]:
    """Return language-index paths whose generated section no longer matches data."""
    errors: list[str] = []
    for filename, chinese in (("README.en.md", False), ("README.zh-CN.md", True)):
        source = (ROOT / filename).read_text(encoding="utf-8")
        _, marker, after_start = source.partition(INDEX_START)
        actual, end_marker, _ = after_start.partition(INDEX_END)
        if not marker or not end_marker or actual.strip() != generated(entries, chinese).strip():
            errors.append(filename)
    return errors


def main() -> int:
    """Generate archive, coverage, and validation facts without changing files."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--skip-tests",
        action="store_true",
        help="Do not run pytest as part of this report.",
    )
    args = parser.parse_args()
    payload = json.loads((ROOT / "data" / "puzzles.json").read_text(encoding="utf-8"))
    entries = payload["entries"]
    statuses = Counter(item["status"] for item in entries)
    years = Counter(item["year"] for item in entries)
    print(f"total archive entries: {payload.get('total_archive_entries', len(entries))}")
    print(f"total unique puzzles: {len(entries)}")
    print(f"duplicate entries: {len(payload.get('duplicates', []))}")
    print(f"earliest: {entries[0]['date']} — {entries[0]['title']}")
    print(f"latest: {entries[-1]['date']} — {entries[-1]['title']}")
    print("by year: " + ", ".join(f"{year}={count}" for year, count in sorted(years.items())))
    print("by status: " + ", ".join(f"{status}={statuses[status]}" for status in sorted(statuses)))
    metadata = metadata_errors()
    bilingual = bilingual_errors()
    missing = [error for error in metadata if ": missing " in error]
    stale = stale_index_files(entries)
    print(f"metadata errors: {len(metadata)}")
    print("missing files: none" if not missing else "missing files: " + "; ".join(missing))
    print(f"bilingual inconsistencies: {len(bilingual)}")
    if bilingual:
        print("bilingual details: " + "; ".join(bilingual))
    print("stale index entries: none" if not stale else "stale index entries: " + ", ".join(stale))
    if args.skip_tests:
        print("failing tests: skipped")
        failures: list[str] = []
    else:
        failures = test_failures()
        print("failing tests: none" if not failures else "failing tests: " + ", ".join(failures))
    return int(bool(metadata or bilingual or stale or failures))


if __name__ == "__main__":
    raise SystemExit(main())
