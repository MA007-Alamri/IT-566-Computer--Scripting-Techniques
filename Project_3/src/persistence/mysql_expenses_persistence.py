"""Defines the MySQLExpensesPersistence class."""

from mysql.connector.pooling import MySQLConnectionPool


class MySQLExpensesPersistence:

    def __init__(self, config: dict) -> None:
        self._db_config = config["database"]

        self._db_pool = MySQLConnectionPool(
            pool_name=self._db_config["pool"]["name"],
            pool_size=self._db_config["pool"]["size"],
            pool_reset_session=self._db_config["pool"]["reset_session"],
            connection_timeout=self._db_config["pool"]["connection_timeout"],
            autocommit=self._db_config["pool"]["autocommit"],
            host=self._db_config["connection"]["config"]["host"],
            port=self._db_config["connection"]["config"]["port"],
            database=self._db_config["connection"]["config"]["database"],
            user=self._db_config["connection"]["config"]["user"],
            password=self._db_config["connection"]["config"]["password"]
        )

         # SQL Query Constants
        self._SELECT_ALL_EXPENSES = \
            f"SELECT expense_id, expense_date, category_name, expense_amount " \
            f"FROM family_expenses, expense_category " \
            f"WHERE family_expenses.category_id = expense_category.category_id"

        self._INSERT_EXPENSE = \
            f"INSERT INTO family_expenses " \
            f"(category_id, expense_amount, expense_date) " \
            f"values(%s, %s, %s)"

        self._SELECT_EXPENSES_BY_CATEGORY = \
            f"SELECT expense_id, expense_date, category_name, expense_amount " \
            f"FROM family_expenses, expense_category " \
            f"WHERE family_expenses.category_id = expense_category.category_id " \
            f"AND category_name = %s"

        self._SELECT_EXPENSES_BY_DATE = \
            f"SELECT expense_id, expense_date, category_name, expense_amount " \
            f"FROM family_expenses, expense_category " \
            f"WHERE family_expenses.category_id = expense_category.category_id " \
            f"AND expense_date >= %s AND expense_date <= %s"

        self._SELECT_EXPENSES_BY_CATEGORY_AND_DATE = \
            f"SELECT expense_id, expense_date, category_name, expense_amount " \
            f"FROM family_expenses, expense_category " \
            f"WHERE family_expenses.category_id = expense_category.category_id " \
            f"AND category_name = %s " \
            f"AND expense_date >= %s AND expense_date <= %s"

        self._SELECT_CATEGORY_ID = \
            f"SELECT category_id FROM expense_category " \
            f"WHERE category_name = %s"

        self._INSERT_CATEGORY = \
            f"INSERT INTO expense_category " \
            f"(category_name) VALUES (%s)"


    def get_all_expenses(self) -> list:
        """Returns a list of all expenses."""
        try:
            connection = self._db_pool.get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self._SELECT_ALL_EXPENSES)
                    results = cursor.fetchall()
                return results

        except Exception as e:
            print(f"Problem accessing database: {e}") 


    def add_expense(self, category_id, amount, expense_date):
        """Saves a new family expense."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor() as cursor:
                    expense = (category_id, amount, expense_date)
                    cursor.execute(self._INSERT_EXPENSE, expense)
                    connection.commit()
                    return cursor.lastrowid

        except Exception as error:
            print(f"Unable to save expense: {error}")

    
    def get_expenses_by_category(self, category) -> list:
        """Returns expenses for a selected category."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(self._SELECT_EXPENSES_BY_CATEGORY, ([category]))
                    results = cursor.fetchall()
                    return results

        except Exception as e:
            print(f"Problem accessing database: {e}")

    def get_expenses_by_date(self, from_date, to_date) -> list:
        """Returns expenses by date."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(self._SELECT_EXPENSES_BY_DATE,
                                   (from_date, to_date))
                    return cursor.fetchall()

        except Exception as e:
            print(f"Problem accessing database: {e}")


    def get_expenses_by_category_and_date(self, category, from_date, to_date) -> list:
        """Returns expenses by category and date."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(self._SELECT_EXPENSES_BY_CATEGORY_AND_DATE,
                                   (category, from_date, to_date))
                    return cursor.fetchall()
        except Exception as e:
            print(f"Problem accessing database: {e}")

    def get_category_id(self, category):
        """Returns the category ID."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(self._SELECT_CATEGORY_ID, (category,))
                    result = cursor.fetchone()
                    if result is not None:
                        return result[0]
        except Exception as e:
            print(f"Problem accessing database: {e}")

    def add_category(self, category):
        """Adds a new expense category."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(self._INSERT_CATEGORY, (category,))
                    connection.commit()
                    return cursor.lastrowid

        except Exception as e:
            print(f"Unable to add category: {e}")