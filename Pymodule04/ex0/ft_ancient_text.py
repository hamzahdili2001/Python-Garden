import sys
import typing


def proccess_file(file_name: str) -> None:
    print(f"Accessing file: '{file_name}'")
    try:
        f: typing.IO = open(file=file_name, mode='r')
        print("---\n")
        print(f.read())
        print('---')
        f.close()
        print(f"File '{f.name}' closed.")
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{file_name}': {e}")
        return


if __name__ == '__main__':
    av: list[str] = sys.argv[1:]
    if len(av) == 1:
        print("=== Cyber Archives Recovery ===")
        proccess_file(av[0])
    else:
        print(f"Usage: {sys.argv[0]} <file>")
