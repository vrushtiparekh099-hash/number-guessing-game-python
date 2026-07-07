"""
=========================================
Statistics Module
=========================================
"""

from src.storage import Storage


class Statistics:

    FILE_PATH = "data/statistics.json"

    @classmethod
    def update_statistics(cls, won, score):

        data = Storage.load_json(
            cls.FILE_PATH,
            {
                "games_played": 0,
                "games_won": 0,
                "games_lost": 0,
                "total_score": 0
            }
        )

        data["games_played"] += 1

        if won:
            data["games_won"] += 1
        else:
            data["games_lost"] += 1

        data["total_score"] += score

        Storage.save_json(cls.FILE_PATH, data)

    @classmethod
    def display_statistics(cls):

        data = Storage.load_json(
            cls.FILE_PATH,
            {
                "games_played": 0,
                "games_won": 0,
                "games_lost": 0,
                "total_score": 0
            }
        )

        games = data["games_played"]

        if games == 0:
            average_score = 0
            win_rate = 0
        else:
            average_score = round(data["total_score"] / games, 2)
            win_rate = round((data["games_won"] / games) * 100, 2)

        print("\n" + "=" * 55)
        print("               GAME STATISTICS")
        print("=" * 55)

        print(f"Games Played : {games}")
        print(f"Games Won    : {data['games_won']}")
        print(f"Games Lost   : {data['games_lost']}")
        print(f"Average Score: {average_score}")
        print(f"Win Rate     : {win_rate}%")

        print("=" * 55)