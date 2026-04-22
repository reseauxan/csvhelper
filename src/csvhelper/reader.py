"""CSV reading functions for csvhelper."""

from pathlib import Path
from typing import Iterator
import csv

from .exceptions import CSVFileNotFoundError, CSVInvalidFormatError
from .utils import detect_delimiter


def iter_csv_dicts(
    file_path: str | Path,
    encoding: str = "utf-8",
    delimiter: str | None = None,
    **csv_kwargs,
) -> Iterator[dict[str, str]]:
    """Memory-efficient streaming reader. Yields rows as dictionaries."""
    path = Path(file_path)
    if not path.exists():
        raise CSVFileNotFoundError(f"File not found: {path}")

    if delimiter is None:
        delimiter = detect_delimiter(path, encoding)

    try:
        with path.open(encoding=encoding, newline="") as f:
            reader = csv.DictReader(f, delimiter=delimiter, **csv_kwargs)
            yield from reader
    except Exception as e:
        raise CSVInvalidFormatError(f"Failed to read CSV {path}: {e}") from e


def read_csv_dicts(file_path: str | Path, **kwargs) -> list[dict[str, str]]:
    """Read entire CSV into list of dictionaries (convenience)."""
    return list(iter_csv_dicts(file_path, **kwargs))
