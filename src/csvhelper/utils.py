"""Utility functions for csvhelper."""

import csv
from pathlib import Path


def detect_delimiter(file_path: str | Path, encoding: str = "utf-8") -> str:
    """Auto-detect the delimiter of a CSV file using csv.Sniffer."""
    path = Path(file_path)
    if not path.exists():
        return ","  # safe default

    with path.open(encoding=encoding, newline="") as f:
        sample = f.read(4096)  # Read first 4KB for sniffing
        try:
            dialect = csv.Sniffer().sniff(sample)
            return dialect.delimiter
        except csv.Error:
            return ","  # fallback to comma
