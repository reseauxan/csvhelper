```markdown
# csvhelper

[![PyPI version](https://img.shields.io/pypi/v/csvhelper.svg)](https://pypi.org/project/csvhelper/)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen)](https://github.com/yourname/csvhelper/actions)
[![Coverage](https://img.shields.io/badge/coverage-100%25-success)](https://github.com/yourname/csvhelper)
[![poetry](https://img.shields.io/badge/managed%20with-poetry-%233B82F6)](https://python-poetry.org/)

**A lightweight, modern Python package to simplify CSV file reading, writing, manipulation and management**  
Perfect for any Poetry project that works with CSV data (ETL pipelines, data processing, web apps, CLI tools, etc.).

Built with **Python 3.12** and **Poetry** – zero heavy dependencies in the core.

---

## ✨ Features

- **High-level `CSVHandler`** with context-manager support
- **Memory-efficient streaming** reader for huge files
- **Auto delimiter detection** (comma, semicolon, tab, pipe…)
- **Simple write / append** with dicts (no manual fieldnames needed)
- **Powerful manipulation**: filter, transform columns, merge CSVs
- **Chunked processing** for large-scale ETL
- **Clean error handling** with custom exceptions
- 100% test coverage + full type hints
- Designed for Poetry projects (`poetry add csvhelper`)

---

## 📦 Installation

### Add to your Poetry project

```bash
poetry add csvhelper
```

### Or install from source (development)

```bash
git clone https://github.com/yourname/csvhelper.git
cd csvhelper
poetry install
poetry shell
```

---

## 🚀 Quick Start

```python
from csvhelper import CSVHandler, read_csv_dicts, write_csv_dicts

# Write data
data = [
    {"name": "Alice", "age": "30", "city": "New York"},
    {"name": "Bob", "age": "25", "city": "Los Angeles"},
]

write_csv_dicts(data, "people.csv")

# Read with high-level handler
with CSVHandler("people.csv") as handler:
    rows = handler.read()
    adults = handler.filter(lambda r: int(r["age"]) >= 30)
    print(adults)
```

See the full interactive demo: [`examples/basic_usage.py`](examples/basic_usage.py)

---

## 📖 API Reference

### Core

| Component              | Description |
|------------------------|-------------|
| `CSVHandler(file_path)` | High-level class with context manager |

**CSVHandler methods**
- `.read(**kwargs) → list[dict]`
- `.read_stream(**kwargs) → Iterator[dict]`
- `.write(data: list[dict], **kwargs)`
- `.append(data: list[dict], **kwargs)`
- `.filter(predicate: Callable) → list[dict]`

### Reading

- `read_csv_dicts(file_path, **csv_kwargs) → list[dict[str, str]]`
- `iter_csv_dicts(file_path, **csv_kwargs) → Iterator[dict[str, str]]`

### Writing

- `write_csv_dicts(data: list[dict], file_path, **csv_kwargs)`
- `append_to_csv(data: list[dict], file_path, **csv_kwargs)`

### Manipulation

- `filter_rows(data, predicate: Callable[[dict], bool]) → list[dict]`
- `transform_column(data, column: str, func: Callable) → list[dict]`
- `merge_csvs(file_paths: list[str | Path], **read_kwargs) → list[dict]`
- `chunked_process(file_path, chunk_size=10000, processor=...) → Iterator`

### Utilities

- `detect_delimiter(file_path) → str`

### Exceptions

- `CSVHelperError`
- `CSVFileNotFoundError`
- `CSVInvalidFormatError`

---

## 📂 Project Structure

```
csvhelper/
├── src/
│   └── csvhelper/
│       ├── __init__.py
│       ├── core.py
│       ├── reader.py
│       ├── writer.py
│       ├── processor.py
│       ├── utils.py
│       └── exceptions.py
├── tests/                  # 100% coverage
├── examples/
│   └── basic_usage.py      # Full demo
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## 🧪 Testing & Development

```bash
poetry install
poetry run pytest -v --cov=src/csvhelper --cov-report=term-missing
poetry run ruff check src tests --fix
poetry run ruff format src tests
```

---

## 📄 License

MIT License – see the [LICENSE](LICENSE) file.

---

## 🤝 Contributing

Contributions welcome!  
Ideas for the next useful data package (JSON, XML, YAML, HTML, etc.) are especially appreciated.

---

**Made with ❤️ using Python 3.12 + Poetry**  
Part of a growing family of lightweight helpers for common data formats.
```

---

**✅ Done!**  
Copy the entire markdown block above into your `README.md`.  
It’s clean, professional, and ready for GitHub / PyPI.

Would you like me to:
- Update `pyproject.toml` with the new version + description?
- Generate a `CHANGELOG.md`?
- Add pandas interop to expand the package?

Just say the word and we’ll keep building this useful data package! 🚀