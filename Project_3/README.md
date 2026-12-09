# Family Expenses

## Porject Overview

The purpose of this project is to help families keep track of their expenses and manage their spending. It is an updated version of my previous Expense Tracker project, with the option to save expenses in a file, a database, or both.

## Features

- Add family expenses.
- View monthly expenses.
- Find expenses by category or date.
- Calculate total expenses.
- Save expenses in a JSON file, database, or both.
- Open saved JSON files.
- Download expenses as a CSV report.

## Requirements

- Python
- Pipenv
- MAMP and MySQL
- PyYAML
- MySQL Connector
- PrettyTable
- Pytest
- Pydocstyle

## Database Setup

I used MAMP to run MySQL and created a database
called family_expenses_db. I created two related
tables: family_expenses and expense_category.

I also created a Bash script to drop and create
the database and used a YAML file to store the
database connection settings.

## Build and Run

I used Pipenv to manage the project dependencies
and created a build.sh script to run the application,
run tests, and check docstrings.

To run the application:

bash build.sh --runmain

## Testing

I created four unit tests using Pytest to test
adding expenses, calculating total expenses,
and finding expenses by category and date.

All four tests passed successfully.

To run the tests:

bash build.sh --runtests

To check docstrings:

bash build.sh --docstrings