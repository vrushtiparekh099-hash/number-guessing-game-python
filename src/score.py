"""
=========================================================
Number Guessing Game
Score Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Calculates the player's final score based on:
    - Remaining attempts
    - Difficulty multiplier
    - Time taken
=========================================================
"""


class ScoreCalculator:
    """
    Provides methods to calculate the player's score.
    """

    @staticmethod
    def calculate_score(remaining_attempts, multiplier, time_taken):
        """
        Calculate the player's final score.

        The score is calculated using the formula:

            Score = (Remaining Attempts × Multiplier) − Time Taken

        The final score can never be negative.

        Args:
            remaining_attempts (int):
                Attempts left after winning.

            multiplier (int):
                Difficulty multiplier.

            time_taken (float):
                Total time taken to finish the game.

        Returns:
            int:
                Final calculated score.
        """

        # Calculate the base score.
        score = (
            remaining_attempts * multiplier
        ) - int(time_taken)

        # Prevent negative scores.
        return max(score, 0)