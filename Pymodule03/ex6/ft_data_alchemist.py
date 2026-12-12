import random as rand


if __name__ == '__main__':
    print("=== Game Data Alchemist ===")
    list_of_players: list[str] = ['Alice', 'bob', 'Charlie',
                                  'dylan', 'Emma', 'Gregory',
                                  'john', 'kevin', 'Liam']
    all_cap: list[str] = [i.capitalize() for i in list_of_players]
    only_cap: list[str] = [i for i in list_of_players if i.istitle()]
    scores: dict[str, int] = {
        k: rand.randint(0, 1000) for k in all_cap
    }
    print(f"Initial list of players: {list_of_players}")
    print(f"New list with all names capitalized: {all_cap}")
    print(f"New list of capitalized names only: {only_cap}")
    print(f"Score dict: {scores}")
    average_score: float = round(sum(scores.values()) / len(scores), 2)
    high_scores: dict[str, int] = {
        k: v for k, v in scores.items()
        if v > average_score
    }
    print(f"Score average is {average_score}")
    print(f"High scores: {high_scores}")
