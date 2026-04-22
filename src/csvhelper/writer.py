"""CSV writing functions for csvhelper."""

from pathlib import Path
from typing import Any
import csv

from .exceptions import CSVHelperError


def write_csv_dicts(
    data: list[dict[str, Any]],
    file_path: str | Path,
    fieldnames: list[str] | None = None,
    encoding: str = "utf-8",
    mode: str = "w",
    **csv_kwargs,
) -> None:
    """Write list of dictionaries to a CSV file."""
    if not data:
        return

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if fieldnames is None:
        fieldnames = list(data[0].keys())

    try:
        with path.open(mode=mode, encoding=encoding, newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, **csv_kwargs)
            if mode == "w" or not path.exists() or path.stat().st_size == 0:
                writer.writeheader()
            writer.writerows(data)
    except Exception as e:
        raise CSVHelperError(f"Failed to write CSV to {path}: {e}") from e


def append_to_csv(
    data: list[dict[str, Any]],
    file_path: str | Path,
    encoding: str = "utf-8",
    **kwargs,
) -> None:
    """Append data to an existing CSV. Writes header only if file is new."""
    path = Path(file_path)
    mode = "w" if not path.exists() or path.stat().st_size == 0 else "a"
    write_csv_dicts(data, path, mode=mode, encoding=encoding, **kwargs)
