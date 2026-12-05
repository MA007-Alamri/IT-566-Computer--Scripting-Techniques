"""Implements the family expenses business logic."""

from persistence.mysql_expenses_persistence import MySQLExpensesPersistence


class FamilyExpensesServices:

    def __init__(self, config: dict) -> None:
        self.DB = MySQLExpensesPersistence(config)

    def get_all_expenses(self) -> list:
        """Returns all family expenses."""
        results = self.DB.get_all_expenses()
        return results

    def add_expense(self, category_id, amount, expense_date):
        """Adds a new family expense."""
        results = self.DB.add_expense(category_id, amount, expense_date)
        return results