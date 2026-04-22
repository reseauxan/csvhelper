"""Main high-level CSVHandler class for csvhelper."""

from pathlib import Path
from typing import Any, Iterator, Callable

from .reader import read_csv_dicts, iter_csv_dicts
from .writer import write_csv_dicts, append_to_csv
from .processor import filter_rows


class CSVHandler:
    """Main high-level class for CSV operations with context manager support."""

    def __init__(self, file_path: str | Path):
        self.path = Path(file_path)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass  # No need to close anything

    def read(self, **kwargs) -> list[dict[str, Any]]:
        """Read CSV as list of dicts."""
        return read_csv_dicts(self.path, **kwargs)

    def read_stream(self, **kwargs) -> Iterator[dict[str, Any]]:
        """Stream CSV rows (memory efficient)."""
        return iter_csv_dicts(self.path, **kwargs)

    def write(self, data: list[dict[str, Any]], **kwargs) -> None:
        """Write data to CSV."""
        write_csv_dicts(data, self.path, **kwargs)

    def append(self, data: list[dict[str, Any]], **kwargs) -> None:
        """Append data to existing CSV."""
        append_to_csv(data, self.path, **kwargs)

    def filter(
        self, predicate: Callable[[dict[str, Any]], bool]
    ) -> list[dict[str, Any]]:
        """Filter rows using the handler's file."""
        data = self.read()
        return filter_rows(data, predicate)
