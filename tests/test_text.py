import pytest

from app.text import clean_quote


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("  hello   world  ", "hello world"),
        ("a\n\nb\t c", "a b c"),
        ("", ""),
    ],
)
def test_clean_quote_collapses_whitespace(raw, expected):
    assert clean_quote(raw) == expected


def test_clean_quote_truncates_to_max_chars():
    assert clean_quote("abcdefghij", max_chars=5) == "abcde"


def test_clean_quote_does_not_cut_short_text():
    assert clean_quote("abc", max_chars=5) == "abc"
