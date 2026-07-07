"""
=========================================================
Number Guessing Game
Timer Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Measures the time taken by the player to
    complete a game.
=========================================================
"""

import time


class GameTimer:
    """
    Manages the game timer.

    This class records the start and end time
    of a game and calculates the total time taken.
    """

    def __init__(self):
        """
        Initialize the game timer.
        """

        self.start_time = None
        self.end_time = None

    def start(self):
        """
        Start the timer.

        Records the current system time as the
        game's starting time.
        """

        self.start_time = time.time()

    def stop(self):
        """
        Stop the timer.

        Records the current system time as the
        game's ending time.
        """

        self.end_time = time.time()

    def get_time_taken(self):
        """
        Calculate the total time taken.

        Returns:
            float:
                Total elapsed time in seconds,
                rounded to two decimal places.

                Returns 0 if the timer has not
                been started or stopped.
        """

        # Check whether the timer has valid values.
        if self.start_time is None or self.end_time is None:
            return 0

        # Calculate elapsed time.
        elapsed_time = self.end_time - self.start_time

        return round(elapsed_time, 2)