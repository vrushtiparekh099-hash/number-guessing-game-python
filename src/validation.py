"""
=========================================================
Number Guessing Game
Validation Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Validates the player's input before it is
    processed by the game.
=========================================================
"""


class Validator:
    """
    Provides methods to validate player input.
    """

    @staticmethod
    def validate_guess(user_input, max_number):
        """
        Validate the player's guessed number.

        The input must:
        - Not be empty.
        - Contain only numeric characters.
        - Be within the allowed range.

        Args:
            user_input (str):
                Value entered by the player.

            max_number (int):
                Maximum allowed number based on
                the selected difficulty.

        Returns:
            tuple:
                (True, guess) if the input is valid.

                (False, error_message) if the input
                is invalid.
        """

        # Remove unwanted spaces.
        user_input = user_input.strip()

        # Check for empty input.
        if user_input == "":
            return False, "Input cannot be empty."

        # Ensure only numbers are entered.
        if not user_input.isdigit():
            return False, "Only numbers are allowed."

        guess = int(user_input)

        # Verify the number is within the allowed range.
        if guess < 1 or guess > max_number:
            return (
                False,
                f"Enter a number between 1 and {max_number}."
            )

        return True, guess