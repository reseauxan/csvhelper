"""Tests for csvhelper.processor."""

from csvhelper.processor import (
    filter_rows,
    transform_column,
    merge_csvs,
    chunked_process,
)
from csvhelper.reader import read_csv_dicts


def test_filter_rows(sample_data):
    filtered = filter_rows(sample_data, lambda r: int(r["age"]) > 28)
    assert len(filtered) == 2
    assert filtered[0]["name"] == "Alice"


def test_transform_column(sample_data):
    transformed = transform_column(sample_data, "age", lambda x: int(x) + 5)
    assert transformed[0]["age"] == 35
    assert transformed[1]["age"] == 30


def test_merge_csvs(sample_csv, semicolon_csv):
    merged = merge_csvs([sample_csv, semicolon_csv])
    assert len(merged) == 5
    assert merged[3]["name"] == "Alice"  # from second file


def test_chunked_process(sample_csv):
    chunks = list(chunked_process(sample_csv, chunk_size=2))
    assert len(chunks) == 2  # 3 rows → two chunks
    assert len(chunks[0]) == 2
    assert len(chunks[1]) == 1