"""
=========================================================
Number Guessing Game
Leaderboard Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Manages the game's leaderboard by:
    - Adding player records
    - Displaying the Top 10 players
    - Clearing leaderboard data
=========================================================
"""

from src.storage import Storage


class Leaderboard:
    """
    Handles all leaderboard-related operations.
    """

    FILE_PATH = "data/leaderboard.json"

    @classmethod
    def add_player(cls, player):
        """
        Add a player's result to the leaderboard.

        Args:
            player (Player): Player object containing
                             game statistics.
        """

        leaderboard = Storage.load_json(cls.FILE_PATH, [])

        # Add the current player's result.
        leaderboard.append(
            {
                "name": player.name,
                "difficulty": player.difficulty,
                "score": player.score,
                "time_taken": player.time_taken,
                "attempts": player.attempts_used,
            }
        )

        # Sort by highest score.
        leaderboard.sort(
            key=lambda record: record["score"],
            reverse=True
        )

        # Keep only the Top 10 players.
        leaderboard = leaderboard[:10]

        Storage.save_json(cls.FILE_PATH, leaderboard)

    @classmethod
    def display_leaderboard(cls):
        """
        Display the Top 10 leaderboard.
        """

        leaderboard = Storage.load_json(cls.FILE_PATH, [])

        print("\n" + "=" * 80)
        print("                  TOP 10 LEADERBOARD")
        print("=" * 80)

        if not leaderboard:
            print("\nNo leaderboard records found.")
            print("=" * 80)
            return

        print(
            f"{'Rank':<6}"
            f"{'Player':<20}"
            f"{'Difficulty':<15}"
            f"{'Score':<10}"
            f"{'Time(s)':<12}"
            f"{'Attempts':<10}"
        )

        print("-" * 80)

        for rank, player in enumerate(leaderboard, start=1):

            print(
                f"{rank:<6}"
                f"{player['name']:<20}"
                f"{player['difficulty']:<15}"
                f"{player['score']:<10}"
                f"{player['time_taken']:<12}"
                f"{player['attempts']:<10}"
            )

        print("=" * 80)

    @classmethod
    def clear_leaderboard(cls):
        """
        Remove all leaderboard records.
        """

        Storage.save_json(cls.FILE_PATH, [])