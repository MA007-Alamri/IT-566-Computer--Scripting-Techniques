"""Implements the family expenses user interface."""

from business_logic import FamilyExpensesServices


class FamilyExpensesApp:

    def __init__(self, config: dict) -> None:
        self.services = FamilyExpensesServices(config)