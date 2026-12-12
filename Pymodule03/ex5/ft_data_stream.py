from typing import Generator
import random as rand


def gen_event() -> Generator:
    players: list[str] = ["bob", "alice", "dylan", "charlie"]
    actions: list[str] = ["run", "eat", "sleep", "grab", "move",
                          "climb", "swim", "release", "use"]

    while True:
        yield (rand.choice(players), rand.choice(actions))


def consume_event(arr: list[tuple[str, str]]) -> Generator:
    while True:
        yield (rand.randrange(len(arr)))


if __name__ == '__main__':
    print("=== Game Data Stream Processor ===")
    stream: Generator = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}:  Player {name} did action {action}")
    arr: list[tuple[str, str]] = [next(stream) for _ in range(10)]
    print(f"Built list of {len(arr)} events: {arr}")
    for _ in range(len(arr)):
        print("Got event from list: ", end='')
        print(arr.pop(next(consume_event(arr))))
        print(f"Remains in list: {arr}")
