#!/usr/bin/env python3
"""Basic usage examples for the csvhelper package.

This script demonstrates all core features of csvhelper in a practical way:
- Writing and appending CSV files
- Reading with CSVHandler (context manager)
- Streaming reader for memory-efficient processing
- Data manipulation (filter_rows, transform_column)
- Merging multiple CSV files
- Chunked processing for large files
- Auto delimiter detection
- Error handling examples

Designed as a quick-start guide for any Poetry project using csvhelper.

Run with:
    poetry run python examples/basic_usage.py
"""

from pathlib import Path
from csvhelper import (
    CSVHandler,
    read_csv_dicts,
    iter_csv_dicts,
    write_csv_dicts,
    append_to_csv,
    filter_rows,
    transform_column,
    merge_csvs,
    chunked_process,
    detect_delimiter,
    CSVFileNotFoundError,
)

def main() -> None:
    # Create output directory (clean and isolated)
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)

    people_csv = output_dir / "people.csv"
    employees_csv = output_dir / "employees.csv"

    print("🚀 csvhelper Basic Usage Demo")
    print("=" * 50)

    # ------------------------------------------------------------------
    # 1. Sample data
    # ------------------------------------------------------------------
    sample_data = [
        {"name": "Alice", "age": "30", "city": "New York"},
        {"name": "Bob", "age": "25", "city": "Los Angeles"},
        {"name": "Charlie", "age": "35", "city": "Chicago"},
    ]

    second_data = [
        {"name": "Dana", "age": "28", "city": "Boston"},
        {"name": "Eve", "age": "42", "city": "San Francisco"},
    ]

    print(f"\n📊 Sample data ready ({len(sample_data) + len(second_data)} total rows)")

    # ------------------------------------------------------------------
    # 2. Writing a new CSV
    # ------------------------------------------------------------------
    print("\n📝 1. Writing CSV with write_csv_dicts()")
    write_csv_dicts(sample_data, people_csv)
    print(f"   ✅ Written {len(sample_data)} rows to {people_csv}")

    # ------------------------------------------------------------------
    # 3. Appending to existing CSV
    # ------------------------------------------------------------------
    print("\n📌 2. Appending rows with append_to_csv()")
    append_to_csv(second_data, people_csv)
    print(f"   ✅ Appended {len(second_data)} rows → total {len(sample_data) + len(second_data)} rows")

    # ------------------------------------------------------------------
    # 4. High-level CSVHandler (recommended API)
    # ------------------------------------------------------------------
    print("\n🔧 3. Using CSVHandler context manager")
    with CSVHandler(people_csv) as handler:
        data = handler.read()
        print(f"   ✅ Read {len(data)} rows using handler.read()")
        print(f"   First row: {data[0]}")

        # You can also write/append directly from the handler
        handler.append([{"name": "Frank", "age": "31", "city": "Miami"}])
        print("   ✅ Appended one more row using handler.append()")

    # ------------------------------------------------------------------
    # 5. Streaming reader (perfect for huge files)
    # ------------------------------------------------------------------
    print("\n🌊 4. Streaming with iter_csv_dicts()")
    streamed_rows = list(iter_csv_dicts(people_csv))
    print(f"   ✅ Streamed {len(streamed_rows)} rows without loading everything into memory")

    # ------------------------------------------------------------------
    # 6. Data manipulation
    # ------------------------------------------------------------------
    print("\n🔄 5. Processing data with filter_rows() and transform_column()")
    adults = filter_rows(streamed_rows, lambda r: int(r["age"]) >= 30)
    print(f"   ✅ Filtered adults: {len(adults)} rows")

    increased_age = transform_column(adults, "age", lambda x: int(x) + 5)
    print("   ✅ Transformed age column (+5 years)")

    for row in increased_age[:2]:
        print(f"      {row}")

    # ------------------------------------------------------------------
    # 7. Merging multiple CSVs
    # ------------------------------------------------------------------
    print("\n🔗 6. Merging CSVs with merge_csvs()")
    write_csv_dicts(second_data, employees_csv)  # create second file
    merged = merge_csvs([people_csv, employees_csv])
    print(f"   ✅ Merged {len(merged)} rows from 2 files")

    # ------------------------------------------------------------------
    # 8. Chunked processing (great for ETL pipelines)
    # ------------------------------------------------------------------
    print("\n📦 7. Chunked processing with chunked_process()")
    def process_chunk(chunk):
        print(f"      Processing chunk of {len(chunk)} rows")
        return len(chunk)  # example processor

    chunk_results = list(chunked_process(people_csv, chunk_size=3, processor=process_chunk))
    print(f"   ✅ Processed {len(chunk_results)} chunks")

    # ------------------------------------------------------------------
    # 9. Auto delimiter detection
    # ------------------------------------------------------------------
    print("\n🔍 8. Auto-detect delimiter")
    delimiter = detect_delimiter(people_csv)
    print(f"   ✅ Detected delimiter: '{delimiter}'")

    # ------------------------------------------------------------------
    # 10. Error handling example
    # ------------------------------------------------------------------
    print("\n⚠️  9. Error handling")
    try:
        read_csv_dicts("nonexistent_file.csv")
    except CSVFileNotFoundError as e:
        print(f"   ✅ Caught expected error: {e}")

    print("\n🎉 All examples completed successfully!")
    print(f"   Output files created in: {output_dir.resolve()}")
    print("\n💡 Tip: This script is a perfect starting point for your own projects.")


if __name__ == "__main__":
    main()