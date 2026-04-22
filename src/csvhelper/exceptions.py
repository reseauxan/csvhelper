"""Custom exceptions for the csvhelper package."""


class CSVHelperError(Exception):
    """Base exception for csvhelper package."""

    pass


class CSVFileNotFoundError(CSVHelperError):
    """Raised when the CSV file does not exist."""

    pass


class CSVInvalidFormatError(CSVHelperError):
    """Raised when CSV format is invalid or cannot be parsed."""

    pass
