"""
=========================================================
Number Guessing Game
Main Entry Point

Author  : Vrushti Parekh
Version : 1.0
Purpose : Starts the application and controls the main menu.
=========================================================
"""

from src.menu import display_main_menu, display_instructions
from src.player import Player
from src.difficulty import Difficulty
from src.game import NumberGuessingGame
from src.storage import Storage
from src.leaderboard import Leaderboard
from src.statistics import Statistics
from src.reset import ResetData

# Application version
VERSION = "1.0"


def start_game():
    """
    Start a new Number Guessing Game.

    This function:
    - Takes the player's name.
    - Allows the player to choose a difficulty.
    - Displays the selected game settings.
    - Starts the gameplay.
    """

    print("\n========== START GAME ==========\n")

    # Get a valid player name.
    while True:
        player_name = input("Enter your name: ").strip()

        if not player_name:
            print("❌ Name cannot be empty.\n")
            continue

        break

    player = Player(player_name)

    # Let the player choose the difficulty level.
    difficulty = Difficulty.choose_difficulty()
    player.set_difficulty(difficulty["name"])

    print("\n========== GAME DETAILS ==========")
    print(f"Player Name      : {player.name}")
    print(f"Difficulty       : {difficulty['name']}")
    print(f"Number Range     : 1 - {difficulty['max_number']}")
    print(f"Maximum Attempts : {difficulty['attempts']}")

    input("\nPress Enter to start the game...")

    # Create and start the game.
    game = NumberGuessingGame(player, difficulty)
    game.play()

    input("\nPress Enter to return to the Main Menu...")


def view_highscore():
    """
    Display the current highest score saved in the project.
    """

    highscore = Storage.load_json(
        "data/highscore.json",
        {
            "player": "",
            "score": 0,
        },
    )

    print("\n" + "=" * 60)
    print("                     HIGH SCORE")
    print("=" * 60)

    if highscore["score"] == 0:
        print("\nNo high score available.")
    else:
        print(f"\nPlayer : {highscore['player']}")
        print(f"Score  : {highscore['score']}")

    print("=" * 60)

    input("\nPress Enter to continue...")


def main():
    """
    Main program loop.

    Displays the menu continuously until the user chooses to exit.
    """

    while True:

        display_main_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            start_game()

        elif choice == "2":
            view_highscore()

        elif choice == "3":
            Leaderboard.display_leaderboard()
            input("\nPress Enter to continue...")

        elif choice == "4":
            Statistics.display_statistics()
            input("\nPress Enter to continue...")

        elif choice == "5":
            display_instructions()
            input("\nPress Enter to continue...")

        elif choice == "6":

            confirmation = input(
                "\nAre you sure you want to reset all saved data? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                ResetData.reset_all()
            else:
                print("\nReset cancelled.")

            input("\nPress Enter to continue...")

        elif choice == "7":

            print("\n" + "=" * 42)
            print("   Thank you for playing!")
            print("      Number Guessing Game")
            print(f"          Version {VERSION}")
            print("=" * 42)

            break

        else:
            print("\n❌ Invalid choice! Please try again.")


if __name__ == "__main__":
    main()