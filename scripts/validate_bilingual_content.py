#!/usr/bin/env python3
"""Check bilingual structure and cross-language status facts."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EN_SECTIONS = ("Metadata", "Original Problem Summary", "Key Observations", "Hints", "Solution Approach", "Detailed Derivation", "Algorithm or Computational Method", "Complexity", "Implementation", "Verification", "Final Answer", "Assumptions and Limitations", "Official Reference")
ZH_SECTIONS = ("基本资料", "原创题目摘要", "关键观察", "提示", "解题思路", "详细推导", "算法或计算方法", "时间与空间复杂度", "程序实现", "答案验证", "最终答案", "假设与限制", "官方参考链接")


def heading_set(text: str) -> set[str]:
    """Extract level-two Markdown headings."""
    return set(re.findall(r"^##\s+(.+?)\s*$", text, re.MULTILINE))


def section_body(text: str, heading: str) -> str:
    """Return the content between one level-two heading and the next."""
    match = re.search(rf"^##\s+{re.escape(heading)}\s*$\n+(.*?)(?=^##\s|\Z)", text, re.MULTILINE | re.DOTALL)
    return match.group(1).strip() if match else ""


def final_answer(text: str, heading: str) -> str:
    """Return the paragraph immediately following a final-answer heading."""
    return section_body(text, heading)


def metadata_value(text: str, label: str, punctuation: str = ":") -> str:
    """Return a nonempty value from a top-level Markdown metadata bullet."""
    match = re.search(
        rf"^-\s+{re.escape(label)}{re.escape(punctuation)}\s*(.+?)\s*$",
        text,
        re.MULTILINE,
    )
    return match.group(1).strip() if match else ""


def source_consultation_signal(text: str, *, chinese: bool) -> bool:
    """Detect a documented source-solution consultation in relevant sections.

    English and Chinese verification prose should be original prose rather
    than literal translations, so equality of sentences is not meaningful.
    This checks the material independence fact instead: neither language may
    silently omit a source-consultation limitation recorded by the other.
    """
    headings = ("答案验证", "假设与限制") if chinese else ("Verification", "Assumptions and Limitations")
    relevant = "\n".join(section_body(text, heading) for heading in headings)
    if chinese:
        return bool(re.search(r"(?:查阅|参考).{0,24}(?:官方|公开|源).{0,16}解答|(?:官方|公开|源).{0,16}解答.{0,24}(?:查阅|参考)|源模型选择", relevant))
    return bool(re.search(r"(?:\b(?:official|published|source)\s+solution\b.{0,80}\bconsult(?:ed|ation)?\b|\bconsult(?:ed|ation)?\b.{0,80}\b(?:official|published|source)\s+solution\b|\bsource-informed\b)", relevant, re.IGNORECASE | re.DOTALL))


def conclusion_signature(answer: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Return comparable numerical and all-caps answer evidence.

    Natural-language wording is intentionally not compared: English and
    Chinese should not be literal translations.  Exact numbers and distinctive
    all-capital answer words, however, must agree whenever both versions state
    them.  Commas in thousands separators are normalized away.
    """
    numbers = tuple(
        token.replace(",", "")
        for token in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", answer)
    )
    words = tuple(re.findall(r"\b[A-Z][A-Z0-9_]*\b", answer))
    return numbers, words


def validate() -> list[str]:
    """Return bilingual contract violations for solved and placeholder records."""
    entries = json.loads((ROOT / "data" / "puzzles.json").read_text(encoding="utf-8"))["entries"]
    errors: list[str] = []
    for item in entries:
        folder = ROOT / "puzzles" / str(item["year"]) / f"{item['year']}-{item['month_number']:02d}-{item['slug']}"
        en_path, zh_path = folder / "README.en.md", folder / "README.zh-CN.md"
        if not en_path.is_file() or not zh_path.is_file():
            errors.append(f"{item['title']}: one or both language files are missing")
            continue
        en, zh = en_path.read_text(encoding="utf-8"), zh_path.read_text(encoding="utf-8")
        for section in EN_SECTIONS:
            if section not in heading_set(en):
                errors.append(f"{item['title']}: English section missing: {section}")
        for section in ZH_SECTIONS:
            if section not in heading_set(zh):
                errors.append(f"{item['title']}: Chinese section missing: {section}")
        if item["official_url"] not in en or item["official_url"] not in zh:
            errors.append(f"{item['title']}: official URL is not identical in both language files")
        status = str(item["status"])
        if f"Status: {status}" not in en or f"完成状态：{status}" not in zh:
            errors.append(f"{item['title']}: language status differs from manifest")
        expected_verification = "verified" if item["verified"] else "not verified"
        if (
            f"Verification status: {expected_verification}" not in en
            or f"验证状态：{expected_verification}" not in zh
        ):
            errors.append(f"{item['title']}: language verification status differs from manifest")
        if status in {"solved", "verified"}:
            en_method = metadata_value(en, "Verification method")
            zh_method = metadata_value(zh, "验证方法", "：")
            if not en_method or not zh_method or not str(item["verification_method"]).strip():
                errors.append(f"{item['title']}: completed status lacks a bilingual verification method")
            if source_consultation_signal(en, chinese=False) != source_consultation_signal(zh, chinese=True):
                errors.append(f"{item['title']}: source-consultation limitation differs between languages")
        if status in {"solved", "verified"}:
            en_answer = final_answer(en, "Final Answer")
            zh_answer = final_answer(zh, "最终答案")
            if "Not yet determined." in en_answer or "尚未确定。" in zh_answer:
                errors.append(f"{item['title']}: completed status has placeholder final answer")
            if len(en_answer) < 8 or len(zh_answer) < 4:
                errors.append(f"{item['title']}: completed status needs final answers in both languages")
            if len(final_answer(en, "Detailed Derivation")) < 80 or len(final_answer(zh, "详细推导")) < 40:
                errors.append(f"{item['title']}: completed status lacks detailed derivation")
            en_numbers, en_words = conclusion_signature(en_answer)
            zh_numbers, zh_words = conclusion_signature(zh_answer)
            if en_numbers and zh_numbers and en_numbers != zh_numbers:
                errors.append(f"{item['title']}: final numerical conclusions differ between languages")
            if en_words and zh_words and en_words != zh_words:
                errors.append(f"{item['title']}: final answer words differ between languages")
        if status == "verified" and not item["verification_method"]:
            errors.append(f"{item['title']}: verified status lacks a documented method")
    return errors


def main() -> int:
    errors = validate()
    print("bilingual validation passed" if not errors else "bilingual validation failed:\n- " + "\n- ".join(errors))
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
