
import csv
import sqlite3
import os


DB_PATH = "expenses.db"


# 1. Connect to database
def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# 2. Create expenses table
def init_db():
    conn = connect_db()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                UNIQUE(date, category, description, amount)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# 3. Add expense
def add_expense(date, category, description, amount):
    conn = connect_db()

    try:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        conn.commit()

        return cursor.rowcount == 1

    finally:
        conn.close()


# 4. Get all expenses
def get_all():
    conn = connect_db()

    try:
        rows = conn.execute("""
            SELECT * FROM expenses
            ORDER BY date DESC, id DESC
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


# 5. Calculate category totals
def totals_by_category(month=None):
    conn = connect_db()

    try:
        if month:
            rows = conn.execute("""
                SELECT category, SUM(amount) AS total
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY category
            """, (month + "%",)).fetchall()

        else:
            rows = conn.execute("""
                SELECT category, SUM(amount) AS total
                FROM expenses
                GROUP BY category
                ORDER BY category
            """).fetchall()

        return {
            row["category"]: row["total"]
            for row in rows
        }

    finally:
        conn.close()


# 6. Import CSV data
def import_csv(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found: {path}")

    imported = 0
    skipped = 0
    duplicates = 0

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("CSV file is empty.")

        reader.fieldnames = [
            name.strip().lower() if name else ""
            for name in reader.fieldnames
        ]

        required = {"date", "category", "description", "amount"}

        if not required.issubset(reader.fieldnames):
            raise ValueError(
                "CSV must contain date, category, description and amount."
            )

        for row in reader:
            try:
                date = (row.get("date") or "").strip()
                category = (row.get("category") or "").strip().title()
                description = (row.get("description") or "").strip()
                amount = float((row.get("amount") or "").strip())

                if not date or not category or not description or amount <= 0:
                    skipped += 1
                    continue

                added = add_expense(
                    date, category, description, amount
                )

                if added:
                    imported += 1
                else:
                    duplicates += 1

            except (ValueError, TypeError):
                skipped += 1

    return imported, skipped, duplicates
