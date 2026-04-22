"""Basic smoke tests for custom exceptions."""

from csvhelper.exceptions import CSVHelperError, CSVFileNotFoundError, CSVInvalidFormatError


def test_exception_inheritance():
    assert issubclass(CSVFileNotFoundError, CSVHelperError)
    assert issubclass(CSVInvalidFormatError, CSVHelperError)


def test_exception_messages():
    err = CSVFileNotFoundError("test.csv")
    assert "test.csv" in str(err)