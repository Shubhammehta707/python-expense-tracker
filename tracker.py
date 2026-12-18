
from db import (
    init_db,
    add_expense,
    get_all,
    totals_by_category,
    import_csv
)


class ExpenseTracker:

    def __init__(self):
        init_db()

    def add_expense(self, date, category, description, amount):
        date = date.strip()
        category = category.strip().title()
        description = description.strip()

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Amount must be a valid number.")

        if not date or not category or not description:
            raise ValueError("All fields are required.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        return add_expense(date, category, description, amount)

    def get_all(self):
        return get_all()

    def totals_by_category(self, month=None):
        return totals_by_category(month)

    def import_csv(self, path):
        return import_csv(path)
