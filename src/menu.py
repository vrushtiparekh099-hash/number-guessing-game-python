"""
=========================================================
Number Guessing Game
Menu Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Displays the main menu and game instructions.
=========================================================
"""

SEPARATOR = "=" * 60


def display_main_menu():
    """
    Display the main menu options for the player.
    """

    print("\n" + SEPARATOR)
    print("              NUMBER GUESSING GAME")
    print(SEPARATOR)

    print("1. Start Game")
    print("2. View High Score")
    print("3. View Leaderboard")
    print("4. View Statistics")
    print("5. How to Play")
    print("6. Reset Game Data")
    print("7. Exit")

    print(SEPARATOR)


def display_instructions():
    """
    Display the rules and gameplay instructions.
    """

    print("\n" + SEPARATOR)
    print("                 HOW TO PLAY")
    print(SEPARATOR)

    print("Welcome to the Number Guessing Game!\n")

    print("1. Enter your player name.")
    print("2. Select a difficulty level.\n")

    print("Difficulty Levels")
    print("-" * 30)

    print("Easy")
    print("   Number Range : 1 - 50")
    print("   Attempts     : 10\n")

    print("Medium")
    print("   Number Range : 1 - 100")
    print("   Attempts     : 8\n")

    print("Hard")
    print("   Number Range : 1 - 500")
    print("   Attempts     : 6\n")

    print("Game Rules")
    print("-" * 30)
    print("• Guess the secret number.")
    print("• Follow the hints after every incorrect guess.")
    print("• Guess the number before you run out of attempts.\n")

    print("Your score depends on:")
    print("• Remaining attempts")
    print("• Time taken\n")

    print("The game automatically saves:")
    print("• High Score")
    print("• Leaderboard")
    print("• Statistics\n")

    print("Use 'Reset Game Data' to clear all saved records.\n")

    print("Good Luck!")
    print(SEPARATOR)