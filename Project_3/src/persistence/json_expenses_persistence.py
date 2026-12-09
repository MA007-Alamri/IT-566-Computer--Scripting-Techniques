"""Defines the JSON expenses persistence class."""

import json
import os


class JsonExpensesPersistence:
    """Manage expenses in JSON files."""

    def write_json_file(self, filename, records):
        """Write records to a JSON file."""
        with open(filename, "w") as family_file:
            family_file.write(json.dumps(records, indent=4))

    def read_json_file(self, filename):
        """Read records from a JSON file."""
        with open(filename, "r") as family_file:
            return json.load(family_file)

    def filter_month_expenses(self, expenses, period) -> list:
        """Filter expenses by month."""
        family_records = []
        for expense in expenses:
            if expense["date"][:7] == period:
                family_records.append(expense)

        return family_records

    def merge_expenses(self, old_records, family_records):
        """Merge expenses without duplicates."""
        for expense in family_records:
            found = any(item == expense for item in old_records)
            if not found:
                old_records.append(expense)

        return old_records

    def save_expenses(self, expenses, period):
        """Save expenses to a JSON file."""
        family_records = self.filter_month_expenses(expenses, period)
        filename = f"Alamri_Family_{period}.json"
        try:
            old_records = self.read_json_file(filename)
        except FileNotFoundError:
            old_records = []
        old_records = self.merge_expenses(old_records, family_records)

        self.write_json_file(filename, old_records)

    def load_expenses(self, period) -> list:
        """Load expenses from a JSON file."""
        filename = f"Alamri_Family_{period}.json"
        try:
            saved_expenses = self.read_json_file(filename)
        except FileNotFoundError:
            return []

        return saved_expenses