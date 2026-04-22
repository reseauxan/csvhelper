"""CSV manipulation & processing functions for csvhelper."""

from pathlib import Path
from typing import Callable, Any, Iterator

from .reader import iter_csv_dicts, read_csv_dicts


def filter_rows(
    data: list[dict[str, Any]], predicate: Callable[[dict[str, Any]], bool]
) -> list[dict[str, Any]]:
    """Filter rows based on a predicate function."""
    return [row for row in data if predicate(row)]


def transform_column(
    data: list[dict[str, Any]], column: str, func: Callable[[Any], Any]
) -> list[dict[str, Any]]:
    """Transform values in a specific column."""
    return [
        {**row, column: func(row[column])} if column in row else row for row in data
    ]


def merge_csvs(file_paths: list[str | Path], **read_kwargs) -> list[dict[str, Any]]:
    """Merge multiple CSV files into one list of dictionaries."""
    result: list[dict[str, Any]] = []
    for fp in file_paths:
        result.extend(read_csv_dicts(fp, **read_kwargs))
    return result


def chunked_process(
    file_path: str | Path,
    chunk_size: int = 10000,
    processor: Callable[[list[dict[str, Any]]], Any] = lambda x: x,
) -> Iterator[Any]:
    """Process large CSV file in chunks to save memory."""
    chunk: list[dict[str, Any]] = []
    for row in iter_csv_dicts(file_path):
        chunk.append(row)
        if len(chunk) >= chunk_size:
            yield processor(chunk)
            chunk = []
    if chunk:
        yield processor(chunk)
