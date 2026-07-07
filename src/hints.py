"""
=========================================================
Number Guessing Game
Hints Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Generates hints to help the player after
    each incorrect guess.
=========================================================
"""


class HintGenerator:
    """
    Provides hint messages based on the player's guess.
    """

    @staticmethod
    def generate_hint(secret_number, guess):
        """
        Generate a hint based on how close the guess is
        to the secret number.

        Args:
            secret_number (int):
                The randomly generated number.

            guess (int):
                The player's guessed number.

        Returns:
            str:
                A hint indicating how close the guess is.
        """

        # Calculate the distance between the guess
        # and the secret number.
        difference = abs(secret_number - guess)

        if difference == 0:
            return "🎉 Perfect Guess!"

        elif difference <= 5:
            return "🔥 Very Close!"

        elif difference <= 15:
            return "😊 Close!"

        elif difference <= 30:
            return "🙂 Not Too Far."

        else:
            return "😅 Far Away."

    @staticmethod
    def high_low(secret_number, guess):
        """
        Indicate whether the player's guess is
        higher or lower than the secret number.

        Args:
            secret_number (int):
                The randomly generated number.

            guess (int):
                The player's guessed number.

        Returns:
            str:
                'Too High!' or 'Too Low!'
        """

        # Compare the guess with the secret number.
        if guess > secret_number:
            return "📈 Too High!"

        return "📉 Too Low!"