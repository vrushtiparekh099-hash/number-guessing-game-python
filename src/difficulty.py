"""
=========================================================
Number Guessing Game
Difficulty Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Stores all game difficulty levels and allows the
    player to choose one before starting the game.
=========================================================
"""


class Difficulty:
    """
    Handles all available game difficulty levels.
    """

    LEVELS = {
        "1": {
            "name": "Easy",
            "max_number": 50,
            "attempts": 10,
            "multiplier": 10,
        },
        "2": {
            "name": "Medium",
            "max_number": 100,
            "attempts": 8,
            "multiplier": 20,
        },
        "3": {
            "name": "Hard",
            "max_number": 500,
            "attempts": 6,
            "multiplier": 30,
        },
    }

    @classmethod
    def choose_difficulty(cls):
        """
        Display all available difficulty levels and
        return the selected difficulty settings.

        Returns:
            dict: Selected difficulty configuration.
        """

        print("\n========== SELECT DIFFICULTY ==========")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        while True:

            choice = input("\nEnter your choice (1-3): ").strip()

            if choice in cls.LEVELS:
                return cls.LEVELS[choice]

            print("❌ Invalid choice! Please select 1, 2 or 3.")