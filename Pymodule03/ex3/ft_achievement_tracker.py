import random as rand


def gen_player_achievements() -> None:
    achievements: list[str] = [
        "Boss Slayer",
        "Collector Supreme",
        "Crafting Genius",
        "First Steps",
        "Hidden Path Finder",
        "Master Explorer",
        "Sharp Mind",
        "Speed Runner",
        "Strategist",
        "Survivor",
        "Treasure Hunter",
        "Untouchable",
        "Unstoppable",
        "World Savior"
    ]

    players: list[str] = [
        "Alice",
        "Bob",
        "Charlie",
        "Dylan"
    ]

    collection_of_player: dict[str, set[str]] = {}

    for i in players:
        random_number: int = rand.randint(1, len(achievements) - 1)
        player_set: set[str] = set(rand.sample(achievements, random_number))
        collection_of_player[i] = player_set
        print(f"Player {i}: {player_set}")

    print()
    print(f"All distinct achievements: {achievements}")

    print()
    common_achievment: set = set.intersection(*collection_of_player.values())
    print(f"Common achievements: {common_achievment}")

    print()
    for player_name, player_set in collection_of_player.items():
        others_union: set[str] = set()
        for other_name, other_set in collection_of_player.items():
            if (player_name != other_name):
                others_union = others_union.union(*other_set)
        result: set[str] = player_set.difference(others_union)
        print(f"Only {player_name} has: {result}")

    print()
    for player_name, player_set in collection_of_player.items():
        missing: set[str] = set(achievements).difference(player_set)
        print(f"{player_name} is missing: {missing}")


if __name__ == '__main__':
    print("=== Achievement Tracker System ===")
    gen_player_achievements()
