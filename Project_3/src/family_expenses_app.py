"""Implements the family expenses user interface."""

from business_logic import FamilyExpensesServices


class FamilyExpensesApp:

    def __init__(self, config: dict) -> None:
        self.services = FamilyExpensesServices(config)

    def display_menu(self):
        print("\nAlamri Monthly Expense Tracker")
        print("1. Add Family Expense")
        print("2. View Monthly Expenses")
        print("3. Find Expenses")
        print("4. Total Expenses")
        print("5. Save Expenses")
        print("6. Open JSON File")
        print("7. Download CSV Report")
        print("8. Exit")
