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