# pylint: disable=invalid-name
"""Demonstrate basic text and CSV file handling."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

# Module 12: File Handling
# Topic 5: Basic text and CSV file handling
#
# Text files hold characters. CSV files represent tabular rows; use the csv
# module because fields may contain commas, quotes, and newline characters.


with TemporaryDirectory() as temporary_directory:
    directory = Path(temporary_directory)
csv_path = directory / "books.csv"
books = [
        ["title", "author", "price"],
        ["Python Basics", "Asha, Ravi", "19.5"],
        ["Learning CSV", "Morgan", "12.0"],
    ]
with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(books)
print("Example 2 - CSV file created:", csv_path.name)
    # Output: Example 2 - CSV file created: books.csv