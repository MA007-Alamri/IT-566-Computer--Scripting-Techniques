"""Implements the family expenses business logic."""

from persistence.mysql_expenses_persistence import MySQLExpensesPersistence


class FamilyExpensesServices:

    def __init__(self, config: dict) -> None:
        self.DB = MySQLExpensesPersistence(config)