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

    def test_total_current_expenses(self):
     with patch("business_logic.MySQLExpensesPersistence"):
        services = FamilyExpensesServices({})

     services.add_family_expense({"amount": 50})
     services.add_family_expense({"amount": 30})

     assert services.total_current_expenses() == 80

    def test_find_current_expenses_by_category(self):
        with patch("business_logic.MySQLExpensesPersistence"):
            services = FamilyExpensesServices({})

        services.add_family_expense({"category": "Food", "amount": 50})
        services.add_family_expense({"category": "Shopping", "amount": 30})

        results = services.find_current_expenses_by_category("Food")

        assert len(results) == 1
        assert results[0]["amount"] == 50

    def test_find_current_expenses_by_date(self):
        with patch("business_logic.MySQLExpensesPersistence"):
            services = FamilyExpensesServices({})

        services.add_family_expense({"date": "2026-12-05", "amount": 50})
        services.add_family_expense({"date": "2026-11-20", "amount": 30})

        results = services.find_current_expenses_by_date(
            "2026-12-01", "2026-12-31")

        assert len(results) == 1
        assert results[0]["amount"] == 50
        