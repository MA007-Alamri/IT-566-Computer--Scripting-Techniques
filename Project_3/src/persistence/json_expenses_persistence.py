"""Defines the JSON expenses persistence class."""

import json
import os


class JsonExpensesPersistence:

    def write_json_file(self, filename, records):
        """Writes family expenses to a JSON file."""
        with open(filename, "w") as family_file:
            family_file.write(json.dumps(records, indent=4))

    def read_json_file(self, filename):
        """Reads family expenses from a JSON file."""
        with open(filename, "r") as family_file:
            return json.load(family_file)
