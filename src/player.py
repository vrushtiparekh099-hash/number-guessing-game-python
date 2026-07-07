"""
=========================================================
Number Guessing Game
Player Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Stores player information such as name,
    score, attempts, difficulty, and time taken.
=========================================================
"""


class Player:
    """
    Represents a player participating in the game.
    """

    def __init__(self, name):
        """
        Initialize a player.

        Args:
            name (str): Name of the player.
        """

        self.name = name
        self.score = 0
        self.time_taken = 0
        self.attempts_used = 0
        self.difficulty = ""

    def set_score(self, score):
        """
        Update the player's score.

        Args:
            score (int): Final score.
        """
        self.score = score

    def set_time_taken(self, seconds):
        """
        Store the time taken to finish the game.

        Args:
            seconds (float): Time in seconds.
        """
        self.time_taken = seconds

    def set_attempts_used(self, attempts):
        """
        Store the number of attempts used.

        Args:
            attempts (int): Total attempts.
        """
        self.attempts_used = attempts

    def set_difficulty(self, difficulty):
        """
        Save the selected difficulty level.

        Args:
            difficulty (str): Difficulty name.
        """
        self.difficulty = difficulty

    def get_summary(self):
        """
        Return the player's game summary.

        Returns:
            dict: Player details.
        """

        return {
            "Player": self.name,
            "Difficulty": self.difficulty,
            "Score": self.score,
            "Time": round(self.time_taken, 2),
            "Attempts": self.attempts_used,
        }