import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    av: list[str] = sys.argv
    length: int = len(av)
    i: int = 1
    print(f"Program name: {av[0]}")
    if (length == 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {length - 1}")
        while i < length:
            print(f"Argument {i}: {av[i]}")
            i += 1
    print(f"Total arguments: {length}")
