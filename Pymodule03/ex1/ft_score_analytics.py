import sys

if __name__ == '__main__':
    print("=== Player Score Analytics ===")
    av: list[str] = sys.argv[1:]
    scores: list[int] = []
    for i in av:
        try:
            scores += [int(i)]
        except Exception:
            print(f"Invalid parameter: {i}")
    length: int = len(scores)
    if length == 0:
        print(
            "No scores provided. Usage: python3 "
            "ft_score_analytics.py <score1> <score2> ..."
              )
    else:
        print(f"Scores processed: {scores}")
        print(f"Total players: {length}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores) / length}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
