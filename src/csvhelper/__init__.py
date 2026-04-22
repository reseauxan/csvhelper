"""Public API for csvhelper package."""

from .core import CSVHandler
from .reader import read_csv_dicts, iter_csv_dicts
from .writer import write_csv_dicts, append_to_csv
from .processor import filter_rows, transform_column, merge_csvs, chunked_process
from .utils import detect_delimiter
from .exceptions import CSVHelperError, CSVFileNotFoundError, CSVInvalidFormatError

__version__ = "0.2.0"

__all__ = [
    "CSVHandler",
    "read_csv_dicts",
    "iter_csv_dicts",
    "write_csv_dicts",
    "append_to_csv",
    "filter_rows",
    "transform_column",
    "merge_csvs",
    "chunked_process",
    "detect_delimiter",
    "CSVHelperError",
    "CSVFileNotFoundError",
    "CSVInvalidFormatError",
]
