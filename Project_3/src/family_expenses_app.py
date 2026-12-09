"""Implements the family expenses user interface."""

import sys
from business_logic import FamilyExpensesServices
from prettytable import PrettyTable
from datetime import datetime


class FamilyExpensesApp:
    """Manage the family expenses application."""

    def __init__(self, config: dict) -> None:
        """Initialize the family expenses application."""
        self.services = FamilyExpensesServices(config)

    def display_menu(self):
        """Display the main menu."""
        print("\nAlamri Monthly Expense Tracker")
        print("1. Add Family Expense")
        print("2. View Monthly Expenses")
        print("3. Find Expenses")
        print("4. Total Expenses")
        print("5. Save Expenses")
        print("6. Open JSON File")
        print("7. Download CSV Report")
        print("8. Exit")

    def process_menu_choice(self) -> None:
        """Process the selected menu choice."""
        menu_choice = input("Select a number from 1 to 8: ")

        match menu_choice:
            case "1": self.add_expense()
            case "2": self.view_expenses()
            case "3": self.find_expenses()
            case "4": self.total_expenses()
            case "5": self.save_expenses()
            case "6": self.open_json_file()
            case "7": self.export_csv_report()
            case "8": sys.exit()
            case _: print("Invalid menu choice.")

    def start(self) -> None:
        """Start the application."""
        while True:
            self.display_menu()
            self.process_menu_choice()

    def add_expense(self) -> None:
        """Add a family expense."""
        try:
            amount = float(input("Expense amount: $"))
            category = input("Expense category: ")
            date = input("Expense date (YYYY-MM-DD): ")
            datetime.strptime(date, "%Y-%m-%d")
            expense = {"amount": amount, "category": category, "date": date}
            self.services.add_family_expense(expense)
            print("Expense added.")

        except ValueError:
            print("Invalid amount or date.")

    def view_expenses(self) -> None:
        """View family expenses."""
        expenses = self.services.expenses
        table = PrettyTable()
        table.field_names = ["Date", "Category", "Amount"]

        for expense in expenses:
            table.add_row([expense["date"],
                           expense["category"],
                           expense["amount"]])

        print(table)

    def find_expenses(self) -> None:
        """Find family expenses."""
        print("1. Current Expenses")
        print("2. Database Expenses")

        self.search_source = input("Select search source: ")

        if self.search_source not in ["1", "2"]:
            print("Invalid choice.")
            return
        
        print("1. Find by Category")
        print("2. Find by Date")
        print("3. Find by Category and Date")
        print("4. Back to Main Menu")

        choice = input("Choose an option: ")
        match choice:
            case "1": self.find_by_category()
            case "2": self.find_by_date()
            case "3": self.find_by_category_and_date()
            case "4": return
            case _: print("Invalid choice.")

    def find_by_category(self) -> None:
        """Find expenses by category."""
        category = input("Expense category: ")
        table = PrettyTable()
        table.field_names = ["Date", "Category", "Amount"]

        if self.search_source == "1":
            expenses = self.services.find_current_expenses_by_category(category)
            for expense in expenses:
                table.add_row([expense["date"],
                               expense["category"],
                               expense["amount"]])
        else:
            expenses = self.services.get_expenses_by_category(category)
            if expenses is None:
                return

            for expense in expenses:
                table.add_row([expense[1],
                               expense[2],
                               expense[3]])
        print(table)

    def find_by_date(self) -> None:
        """Find expenses by date."""
        from_date = input("From date (YYYY-MM-DD): ")
        to_date = input("To date (YYYY-MM-DD): ")
        table = PrettyTable()
        table.field_names = ["Date", "Category", "Amount"]

        if self.search_source == "1":
            expenses = self.services.find_current_expenses_by_date(from_date, to_date)
            for expense in expenses:
                table.add_row([expense["date"], expense["category"], expense["amount"]])
        else:
            expenses = self.services.get_expenses_by_date(from_date, to_date)
            if expenses is not None:
                for expense in expenses:
                    table.add_row([expense[1], expense[2], expense[3]])

        print(table)

    def find_by_category_and_date(self) -> None:
        """Find expenses by category and date."""
        category = input("Expense category: ")
        from_date = input("From date (YYYY-MM-DD): ")
        to_date = input("To date (YYYY-MM-DD): ")
        table = PrettyTable()
        table.field_names = ["Date", "Category", "Amount"]

        if self.search_source == "1":
            expenses = self.services.find_current_expenses_by_category_and_date(category, from_date, to_date)
            for e in expenses:
                table.add_row([e["date"], e["category"], e["amount"]])
        else:
            expenses = self.services.get_expenses_by_category_and_date(category, from_date, to_date)
            if expenses is not None:
                for e in expenses:
                    table.add_row([e[1], e[2], e[3]])
        print(table)

    def total_expenses(self) -> None:
        """Calculate total expenses."""
        print("1. Current Expenses")
        print("2. Database Expenses")
        choice = input("Choose an option: ")
        match choice:
            case "1":
                total = self.services.total_current_expenses()
            case "2":
                total = self.services.total_expenses()
            case _:
                print("Invalid choice.")
                return

        print(f"Total Expenses: ${total:.2f}")


    def save_expenses(self):
        """Save family expenses."""
        print("1. JSON File")
        print("2. MySQL Database")
        print("3. Both")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                period = input("Enter month (YYYY-MM): ")
                self.services.save_expenses_to_file(
                    self.services.expenses, period)
            case "2":
                self.services.save_expenses_to_database()
            case "3":
                period = input("Enter month (YYYY-MM): ")
                self.services.save_expenses_to_file(
                    self.services.expenses, period)
                self.services.save_expenses_to_database()

    def open_json_file(self) -> None:
        """Display expenses saved in a JSON file."""
        period = input("Enter month (YYYY-MM): ")
        expenses = self.services.load_expenses_from_file(period)

        table = PrettyTable()
        table.field_names = ["Date", "Category", "Amount"]
        for expense in expenses:
            table.add_row([expense["date"],
                           expense["category"],
                           expense["amount"]])

        print(table)
            
    def export_csv_report(self) -> None:
        """Export database expenses to a CSV file."""
        self.services.export_database_expenses()