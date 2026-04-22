"""Pytest fixtures for csvhelper test suite."""

from pathlib import Path
import csv
import pytest

@pytest.fixture
def sample_data():
    """Shared sample data used by multiple tests."""
    return [
        {"name": "Alice", "age": "30", "city": "New York"},
        {"name": "Bob", "age": "25", "city": "Los Angeles"},
        {"name": "Charlie", "age": "35", "city": "Chicago"},
    ]


@pytest.fixture
def sample_csv(tmp_path: Path, sample_data) -> Path:
    """Create a standard comma-separated CSV file."""
    file_path = tmp_path / "sample.csv"
    with file_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "age", "city"])
        writer.writeheader()
        writer.writerows(sample_data)
    return file_path


@pytest.fixture
def semicolon_csv(tmp_path: Path) -> Path:
    """Create a semicolon-separated CSV (tests auto-detect)."""
    file_path = tmp_path / "semicolon.csv"
    with file_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["name", "age", "city"], delimiter=";"
        )
        writer.writeheader()
        writer.writerows([
            {"name": "Alice", "age": "30", "city": "New York"},
            {"name": "Bob", "age": "25", "city": "Los Angeles"},
        ])
    return file_path


@pytest.fixture
def empty_csv(tmp_path: Path) -> Path:
    """Empty CSV file (header only)."""
    file_path = tmp_path / "empty.csv"
    with file_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "age", "city"])
        writer.writeheader()
    return file_path


@pytest.fixture
def temp_output_csv(tmp_path: Path) -> Path:
    """Temporary file path for write/append tests."""
    return tmp_path / "output.csv"