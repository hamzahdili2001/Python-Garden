import math as m


def validate_format(format: str) -> bool:
    if ',' in format:
        f: list[str] = format.split(',')
        if len(f) == 3:
            return True
    return False


def get_player_pos() -> tuple[float, float, float] | None:

    while True:
        try:
            user_input: str = input(
                "Enter new coordinates "
                "as floats in format 'x,y,z': "
            )
        except (KeyboardInterrupt, EOFError):
            return None
        if not validate_format(user_input):
            print("Invalid syntax")
            continue
        parsed: list[float] = []
        for i in user_input.split(','):
            try:
                parsed.append(float(i))
            except ValueError:
                print(
                    f"Error on parameter '{i}': "
                    f"could not convert string to float: {i}"
                )
                break
            if len(parsed) == 3:
                return (parsed[0], parsed[1], parsed[2])


if __name__ == '__main__':
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    crd1: tuple[float, float, float] | None = get_player_pos()
    if crd1 is not None:
        x1, y1, z1 = crd1
        print(f"Got a first tuple: {crd1}")
        print(f"It includes: x={x1}, y={y1}, z={z1}")
        dist_center: float = round(m.sqrt(x1**2 + y1**2 + z1**2), 4)
        print(f"Distance to center: {dist_center}")
        print("Get a second set of coordinates")
        crd2: tuple[float, float, float] | None = get_player_pos()
        if crd2 is not None:
            x2, y2, z2 = crd2
            dist: float = round(
                m.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2),
                4
            )
            print(f"Distance between the 2 sets of coordinates: {dist}")
