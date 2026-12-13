
import csv
import json
import os

from models import Expense


def load_expenses(path):
    expenses = []
    skipped = 0

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required = {"date", "category", "description", "amount"}

            if not required.issubset(reader.fieldnames or []):
                print("Invalid CSV headers!")
                return expenses, skipped + 1

            for row in reader:
                try:
                    if not row or not any(
                        value and value.strip()
                        for value in row.values()
                        if isinstance(value, str)
                    ):
                        skipped += 1
                        continue

                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip().title()
                    description = (row.get("description") or "").strip()
                    amount_text = (row.get("amount") or "").strip()

                    if not date or not category or not description:
                        skipped += 1
                        continue

                    amount = float(amount_text)

                    if amount <= 0:
                        skipped += 1
                        continue

                    expenses.append(
                        Expense(date, category, description, amount)
                    )

                except (ValueError, TypeError):
                    skipped += 1

    except FileNotFoundError:
        print("CSV file not found. A new file will be created.")

    return expenses, skipped


def append_expense(path, expense):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)

    file_exists = os.path.exists(path) and os.path.getsize(path) > 0

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(
                ["date", "category", "description", "amount"]
            )

        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(path, category_totals):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(category_totals, file, indent=4)

    print("Report exported successfully!")
