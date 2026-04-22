"""Tests for csvhelper.utils."""

from pathlib import Path
from csvhelper.utils import detect_delimiter


def test_detect_delimiter_comma(sample_csv: Path):
    assert detect_delimiter(sample_csv) == ","


def test_detect_delimiter_semicolon(semicolon_csv: Path):
    assert detect_delimiter(semicolon_csv) == ";"


def test_detect_delimiter_nonexistent_file():
    # Should return safe default without raising
    assert detect_delimiter("nonexistent.csv") == ","