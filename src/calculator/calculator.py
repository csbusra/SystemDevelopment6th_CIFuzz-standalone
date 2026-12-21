
"""Calculator module with basic arithmetic operations."""


class InvalidInputException(Exception):
    """Exception raised for invalid input values."""


class Calculator:
    """A simple calculator class."""

    def add(self, a, b):
        """Calculate a + b."""
        return a + b

    def subtract(self, a, b):
        """Calculate a - b."""
        return a - b

    def multiply(self, a, b):
        """Calculate a * b."""
        return a * b

    def divide(self, a, b):
        """Calculate a / b."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    # TODO: Implement modulo operation
    def modulo(self, a, b):
        """Calculate a modulo b.

        Args:
            a: First number
            b: Second number

        Returns:
            Remainder of a divided by b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        if b == 0:
            raise ValueError("Cannot modulo by zero")
        return a % b
