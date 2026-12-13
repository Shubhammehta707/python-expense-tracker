
class Expense:

    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return (
            f"{self.date:<14}"
            f"{self.category:<16}"
            f"{self.description:<22}"
            f"Rs. {self.amount:.2f}"
        )
