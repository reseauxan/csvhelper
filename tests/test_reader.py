"""Tests for csvhelper.reader."""

import pytest
from csvhelper.reader import read_csv_dicts, iter_csv_dicts
from csvhelper.exceptions import CSVFileNotFoundError, CSVInvalidFormatError


def test_read_csv_dicts(sample_csv):
    data = read_csv_dicts(sample_csv)
    assert len(data) == 3
    assert data[0]["name"] == "Alice"
    assert data[1]["city"] == "Los Angeles"


def test_iter_csv_dicts_streaming(sample_csv):
    rows = list(iter_csv_dicts(sample_csv))
    assert len(rows) == 3
    assert rows[2]["name"] == "Charlie"


def test_iter_csv_dicts_semicolon(semicolon_csv):
    rows = list(iter_csv_dicts(semicolon_csv))
    assert len(rows) == 2
    assert rows[0]["name"] == "Alice"


def test_read_nonexistent_file():
    with pytest.raises(CSVFileNotFoundError):
        read_csv_dicts("nonexistent.csv")


def test_empty_csv(empty_csv):
    data = read_csv_dicts(empty_csv)
    assert len(data) == 0