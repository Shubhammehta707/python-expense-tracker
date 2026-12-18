
# Python Expense Tracker

A command-line expense tracking application built using Python and SQLite.

## Features

- Store expenses in an SQLite database.
- Import expenses from CSV files.
- Add new expenses through the terminal.
- Calculate total spending.
- Generate category-wise expense summaries.
- Filter expenses by month.
- Prevent duplicate expense entries.
- Handle invalid data and errors.

## Technologies Used

- Python 3
- SQLite3
- CSV
- Argparse

## Project Structure

- main.py - Command-line interface
- db.py - Database operations
- tracker.py - Expense tracking logic
- data/expenses.csv - Sample expense data
- expenses.db - SQLite database

## How to Run

1. Clone this repository.
2. Open the project folder.
3. Run the following commands:

```bash
python3 main.py --help
python3 main.py import data/expenses.csv
python3 main.py summary
python3 main.py summary --month 2026-12
python3 main.py add
```

## Learning Outcome

This project helped me understand Python OOP,
SQLite database management, CSV handling,
SQL queries, error handling and argparse.
