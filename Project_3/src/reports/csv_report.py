"""Export family expenses to a CSV file."""
import csv


class FamilyCSVReport:
   """Create a CSV report for family expenses."""

   def export_expenses(self, expenses):
        """Export expenses to a CSV file."""
        if not expenses:
            print("No expenses to export.")
            return

        csv_name = "Alamri_Family_Report.csv"

        with open(csv_name, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=expenses[0].keys())
            writer.writeheader()
            writer.writerows(expenses)

            