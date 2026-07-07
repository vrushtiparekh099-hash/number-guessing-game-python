"""
=========================================================
Number Guessing Game
Game Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Controls the complete gameplay including:
    - Random number generation
    - User guesses
    - Hint generation
    - Score calculation
    - Statistics
    - Leaderboard
    - High score management
=========================================================
"""

import random

from src.validation import Validator
from src.hints import HintGenerator
from src.timer import GameTimer
from src.score import ScoreCalculator
from src.storage import Storage
from src.leaderboard import Leaderboard
from src.statistics import Statistics


class NumberGuessingGame:
    """
    Represents one complete game session.
    """

    def __init__(self, player, difficulty):
        """
        Initialize a new game.

        Args:
            player (Player): Current player object.
            difficulty (dict): Selected difficulty settings.
        """

        self.player = player
        self.difficulty = difficulty

        # Generate a random secret number.
        self.secret_number = random.randint(
            1,
            difficulty["max_number"]
        )

        self.max_attempts = difficulty["attempts"]
        self.remaining_attempts = self.max_attempts

        # Start the game timer.
        self.timer = GameTimer()

    def play(self):
        """
        Start the gameplay loop.

        Returns:
            bool:
                True if the player wins.
                False if the player loses.
        """

        print("\n" + "=" * 55)
        print("               GAME STARTED")
        print("=" * 55)

        print(
            f"\nGuess a number between 1 and {self.difficulty['max_number']}"
        )

        self.timer.start()

        while self.remaining_attempts > 0:

            print("\n" + "-" * 55)
            print(f"Remaining Attempts : {self.remaining_attempts}")

            user_input = input("Enter your guess : ")

            # Validate user input.
            valid, result = Validator.validate_guess(
                user_input,
                self.difficulty["max_number"]
            )

            if not valid:
                print("❌", result)
                continue

            guess = result
            self.player.attempts_used += 1

            # Player guessed correctly.
            if guess == self.secret_number:

                self.timer.stop()

                self.player.set_time_taken(
                    self.timer.get_time_taken()
                )

                # Calculate final score.
                score = ScoreCalculator.calculate_score(
                    self.remaining_attempts,
                    self.difficulty["multiplier"],
                    self.player.time_taken
                )

                self.player.set_score(score)

                print("\n🎉 Congratulations!")
                print("You guessed the correct number!")

                print("\n========== RESULT ==========")
                print(f"Player      : {self.player.name}")
                print(f"Difficulty  : {self.player.difficulty}")
                print(f"Attempts    : {self.player.attempts_used}")
                print(f"Time Taken  : {self.player.time_taken} sec")
                print(f"Score       : {self.player.score}")

                # Update game statistics.
                Statistics.update_statistics(
                    won=True,
                    score=self.player.score
                )

                # Load current high score.
                highscore = Storage.load_json(
                    "data/highscore.json",
                    {
                        "player": "",
                        "score": 0
                    }
                )

                # Save new high score if beaten.
                if self.player.score > highscore["score"]:

                    highscore["player"] = self.player.name
                    highscore["score"] = self.player.score

                    Storage.save_json(
                        "data/highscore.json",
                        highscore
                    )

                    print("\n🏆 NEW HIGH SCORE!")

                # Save player to leaderboard.
                Leaderboard.add_player(self.player)

                return True

            # Display hints for incorrect guess.
            print(
                HintGenerator.high_low(
                    self.secret_number,
                    guess
                )
            )

            print(
                HintGenerator.generate_hint(
                    self.secret_number,
                    guess
                )
            )

            self.remaining_attempts -= 1

        # Player lost.
        self.timer.stop()

        self.player.set_time_taken(
            self.timer.get_time_taken()
        )

        print("\n" + "=" * 55)
        print("              GAME OVER")
        print("=" * 55)
        print(f"The correct number was : {self.secret_number}")

        Statistics.update_statistics(
            won=False,
            score=0
        )

        return False