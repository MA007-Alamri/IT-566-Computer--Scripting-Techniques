import unittest
from unittest.mock import patch
from context import FamilyExpensesServices


class TestFamilyExpenses(unittest.TestCase):

    def test_add_family_expense(self):
        with patch("business_logic.MySQLExpensesPersistence"):
            services = FamilyExpensesServices({})

        expense = {
            "category": "Food",
            "amount": 50,
            "date": "2026-12-09"
        }

        services.add_family_expense(expense)

        assert len(services.expenses) == 1