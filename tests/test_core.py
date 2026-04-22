"""Tests for csvhelper.core (the high-level CSVHandler)."""

import pytest
from csvhelper.core import CSVHandler
from csvhelper.reader import read_csv_dicts
from csvhelper.exceptions import CSVFileNotFoundError


def test_csvhandler_read_write(sample_csv, temp_output_csv, sample_data):
    with CSVHandler(sample_csv) as handler:
        data = handler.read()
        assert len(data) == 3

    # Write new file
    handler = CSVHandler(temp_output_csv)
    handler.write(sample_data)
    assert temp_output_csv.exists()
    assert len(read_csv_dicts(temp_output_csv)) == 3


def test_csvhandler_append(sample_csv, temp_output_csv, sample_data):
    handler = CSVHandler(temp_output_csv)
    handler.write([sample_data[0]])
    handler.append(sample_data[1:])

    data = read_csv_dicts(temp_output_csv)
    assert len(data) == 3
    assert data[1]["name"] == "Bob"


def test_csvhandler_context_manager(sample_csv):
    with CSVHandler(sample_csv) as handler:
        data = handler.read()
        assert data[0]["name"] == "Alice"
    # No exception – context manager works


def test_csvhandler_nonexistent_file():
    handler = CSVHandler("nonexistent.csv")
    with pytest.raises(CSVFileNotFoundError):
        handler.read()