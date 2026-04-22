"""Tests for csvhelper.writer."""

from csvhelper.writer import write_csv_dicts, append_to_csv
from csvhelper.reader import read_csv_dicts


def test_write_csv_dicts(temp_output_csv, sample_data):
    write_csv_dicts(sample_data, temp_output_csv)
    data = read_csv_dicts(temp_output_csv)
    assert len(data) == 3
    assert data[0]["name"] == "Alice"


def test_append_to_csv(temp_output_csv, sample_data):
    # First write
    write_csv_dicts([sample_data[0]], temp_output_csv)
    # Then append
    append_to_csv(sample_data[1:], temp_output_csv)
    data = read_csv_dicts(temp_output_csv)
    assert len(data) == 3


def test_write_empty_list_does_nothing(temp_output_csv):
    write_csv_dicts([], temp_output_csv)
    assert not temp_output_csv.exists() or temp_output_csv.stat().st_size == 0