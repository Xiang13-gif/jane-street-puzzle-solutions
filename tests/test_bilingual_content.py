from validate_bilingual_content import (
    conclusion_signature,
    metadata_value,
    source_consultation_signal,
    validate,
)


def test_conclusion_signature_normalizes_numbers_but_keeps_answer_words() -> None:
    assert conclusion_signature("**SIEVE**: 74,649,600") == (("74649600",), ("SIEVE",))
    assert conclusion_signature(r"\boxed{0.114845886}") == (("0.114845886",), ())


def test_verification_method_fields_and_consultation_signals_are_language_aware() -> None:
    assert metadata_value("- Verification method: exact enumeration", "Verification method") == "exact enumeration"
    assert metadata_value("- 验证方法：精确枚举", "验证方法", "：") == "精确枚举"
    assert source_consultation_signal("## Verification\n\nThe source solution was consulted.", chinese=False)
    assert source_consultation_signal("## 答案验证\n\n查阅了官方解答。", chinese=True)
    assert not source_consultation_signal("## Verification\n\nExact enumeration.", chinese=False)


def test_current_bilingual_documents_validate() -> None:
    assert validate() == []
