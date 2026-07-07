"""
=========================================================
Number Guessing Game
Reset Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Resets all saved game data including:
    - High Score
    - Leaderboard
    - Statistics
=========================================================
"""

from src.storage import Storage


class ResetData:
    """
    Handles resetting all saved game data.
    """

    HIGH_SCORE = {
        "player": "",
        "score": 0,
    }

    STATISTICS = {
        "games_played": 0,
        "games_won": 0,
        "games_lost": 0,
        "total_score": 0,
    }

    @staticmethod
    def reset_all():
        """
        Reset all saved game files to their default values.
        """

        # Reset the high score.
        Storage.save_json(
            "data/highscore.json",
            ResetData.HIGH_SCORE
        )

        # Clear the leaderboard.
        Storage.save_json(
            "data/leaderboard.json",
            []
        )

        # Reset overall game statistics.
        Storage.save_json(
            "data/statistics.json",
            ResetData.STATISTICS
        )

        print("\n" + "=" * 50)
        print("        ALL GAME DATA HAS BEEN RESET")
        print("=" * 50)
        print("✓ High Score Reset")
        print("✓ Leaderboard Cleared")
        print("✓ Statistics Reset")
        print("=" * 50)