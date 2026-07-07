"""
=========================================================
Number Guessing Game
Storage Module

Author  : Vrushti Parekh
Version : 1.0

Purpose:
    Handles reading and writing JSON files used
    for storing game data such as:
    - High Score
    - Leaderboard
    - Statistics
=========================================================
"""

import json
import os


class Storage:
    """
    Utility class for loading and saving JSON data.
    """

    @staticmethod
    def load_json(file_path, default_data):
        """
        Load data from a JSON file.

        If the file does not exist, it is created with
        the provided default data.

        Args:
            file_path (str): Path of the JSON file.
            default_data (dict or list): Default data to save.

        Returns:
            dict or list: Loaded JSON data.
        """

        # Create the file if it does not exist.
        if not os.path.exists(file_path):
            Storage.save_json(file_path, default_data)
            return default_data

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except (json.JSONDecodeError, FileNotFoundError):
            # Return default data if the file is corrupted
            # or cannot be found.
            return default_data

    @staticmethod
    def save_json(file_path, data):
        """
        Save data into a JSON file.

        Args:
            file_path (str): Destination file path.
            data (dict or list): Data to be stored.
        """

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4
            )