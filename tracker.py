
from models import Expense
from storage import load_expenses, append_expense, export_report


class ExpenseTracker:

    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.expenses, self.skipped = load_expenses(csv_path)

    def total_spent(self):
        total = 0

        for expense in self.expenses:
            total += expense.amount

        return total

    def totals_by_category(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category

            totals[category] = (
                totals.get(category, 0) + expense.amount
            )

        return totals

    def biggest_expense(self):
        if not self.expenses:
            return None

        biggest = self.expenses[0]

        for expense in self.expenses:
            if expense.amount > biggest.amount:
                biggest = expense

        return biggest

    def add_expense(self, date, category, description, amount):

        expense = Expense(
            date.strip(),
            category.strip().title(),
            description.strip(),
            float(amount)
        )

        if (
            not expense.date
            or not expense.category
            or not expense.description
            or expense.amount <= 0
        ):
            raise ValueError("Invalid expense details.")

        append_expense(self.csv_path, expense)
        self.expenses.append(expense)

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        return [
            expense for expense in self.expenses
            if keyword in expense.description.lower()
        ]

    def export_report(self, path):
        export_report(path, self.totals_by_category())
