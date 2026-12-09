"""Implements the family expenses business logic."""

from persistence.mysql_expenses_persistence import MySQLExpensesPersistence
from persistence.json_expenses_persistence import JsonExpensesPersistence
from reports.csv_report import FamilyCSVReport

class FamilyExpensesServices:
    """Manage family expenses."""

    def __init__(self, config: dict) -> None:
        """Initialize the family expenses services."""
        self.DB = MySQLExpensesPersistence(config)
        self.JSON = JsonExpensesPersistence()
        self.CSV = FamilyCSVReport()
        self.expenses = []

    def get_all_expenses(self) -> list:
        """Return all family expenses."""
        results = self.DB.get_all_expenses()
        return results

    def add_expense(self, category_id, amount, expense_date):
        """Add a new family expense."""
        results = self.DB.add_expense(category_id, amount, expense_date)
        return results

    def add_family_expense(self, expense):
        """Add a family expense."""
        self.expenses.append(expense)

    def total_expenses(self):
        """Return the total family expenses."""
        expenses = self.get_all_expenses()
        total = sum(item[3] for item in expenses)
        return total

    def get_expenses_by_category(self, category) -> list:
        """Return expenses for a selected category."""
        results = self.DB.get_expenses_by_category(category)
        return results

    def get_expenses_by_date(self, from_date, to_date) -> list:
        """Return expenses by date."""
        results = self.DB.get_expenses_by_date(from_date, to_date)
        return results

    def get_expenses_by_category_and_date(self, category, from_date, to_date) -> list:
        """Return expenses by category and date."""
        results = self.DB.get_expenses_by_category_and_date(category, from_date, to_date)
        return results

    def save_expenses_to_file(self, expenses, period):
        """Save expenses to a JSON file."""
        self.JSON.save_expenses(expenses, period)

    def load_expenses_from_file(self, period) -> list:
        """Load expenses from a JSON file."""
        results = self.JSON.load_expenses(period)
        return results

    def find_file_expenses_by_category(self, period, category) -> list:
        """Find expenses by category in the file."""
        saved_expenses = self.load_expenses_from_file(period)
        results = []
        for expense in saved_expenses:
            if expense["category"].lower() == category.lower():
                results.append(expense)

        return results

    def find_file_expenses_by_date(self, family_date) -> list:
        """Find expenses by date in the file."""
        period = family_date[:7]
        saved_expenses = self.load_expenses_from_file(period)
        results = []
        for expense in saved_expenses:
            if expense["date"] == family_date:
                results.append(expense)

        return results
    
    def export_database_expenses(self):
        """Export database expenses to a CSV file."""
        expenses = self.get_all_expenses()
        records = []
        if expenses is None:
            return

        for expense in expenses:
            records.append({
                "date": expense[1],
                "category": expense[2],
                "amount": expense[3]
            })

        self.CSV.export_expenses(records)

    def find_current_expenses_by_category(self, category) -> list:
        """Find current expenses by category."""
        results = []
        for expense in self.expenses:
            if expense["category"].lower() == category.lower():
                results.append(expense)
        return results

    def find_current_expenses_by_date(self, from_date, to_date) -> list:
        """Find current expenses by date."""
        results = []
        for expense in self.expenses:
            if from_date <= expense["date"] <= to_date:
                results.append(expense)

        return results

    def find_current_expenses_by_category_and_date(self, category, from_date, to_date) -> list:
        """Find current expenses by category and date."""
        results = []
        for expense in self.expenses:
            if expense["category"].lower() == category.lower():
                if from_date <= expense["date"] <= to_date:
                    results.append(expense)

        return results

    def total_current_expenses(self):
        """Calculate the total of current expenses."""
        total = 0
        for expense in self.expenses:
            total += expense["amount"]
        return total


    def save_expenses_to_database(self):
        """Save current expenses to the database."""
        for expense in self.expenses:
            if expense.get("saved_to_db"):
                continue
            category = expense["category"]
            category_id = self.DB.get_category_id(category)

            if category_id is None:
                category_id = self.DB.add_category(category)

            expense_id = self.DB.add_expense(
                category_id,
                expense["amount"],
                expense["date"])

            if expense_id is not None:
                expense["saved_to_db"] = True
            