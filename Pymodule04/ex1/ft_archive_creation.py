import sys
import typing


def write_to_file(lines: list[str]) -> None:
    new_file: str = input("Enter new file name (or empty): ")
    if not new_file:
        print("Not saving data.")
        return None
    try:
        f: typing.IO = open(file=new_file, mode="w+")
        print(f"Saving data to {new_file}")
        for line in lines:
            f.write(line)
        print(f"Data saved in file '{f.name}'")
        f.close()
    except OSError as e:
        print(
            f"Error Saving to '{new_file}': {e}")
        print("Data not saved.")


def proccess_file(file_name: str) -> None:
    print(f"Accessing file: '{file_name}'")
    saved_data: str = ""
    try:
        f: typing.IO = open(file=file_name, mode='r')
        saved_data += f.read()
        print("---\n")
        print(saved_data)
        print('---')
        f.close()
        print(f"File '{f.name}' closed.")
        lines: list[str] = saved_data.splitlines()
        add_hash: list[str] = [i + "#\n" for i in lines]
        print("Transform data: ")
        print("---\n")
        for i in add_hash:
            print(i, end="")
        print("\n---")
        write_to_file(add_hash)

    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")
        return None


if __name__ == '__main__':
    av: list[str] = sys.argv[1:]
    if len(av) == 1:
        print("=== Cyber Archives Recovery & Preservation ===")
        proccess_file(av[0])
    else:
        print(f"Usage: {sys.argv[0]} <file>")
