"""Entry point for the family expenses application."""

import yaml
from family_expenses_app import FamilyExpensesApp

def main():
    """Run the family expenses application."""
    with open("config/family_expenses_config.yaml", "r") as expense_file:
       expense_config = yaml.safe_load(expense_file)

    app = FamilyExpensesApp(expense_config)
    app.start()


if __name__ == "__main__":
    main()



