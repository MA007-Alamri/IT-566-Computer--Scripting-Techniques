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