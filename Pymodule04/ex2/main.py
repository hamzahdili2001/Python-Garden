

import sys


def costume_input(message: str = ""):
    sys.stdout.write(message)
    sys.stdout.flush()
    return sys.stdin.readline()


input_from = costume_input("get in: ")
print(input_from)
print(sys.stderr.name.upper().strip('<>'))
