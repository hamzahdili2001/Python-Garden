class GardenError(Exception):
    def __init__(self, message: str = "") -> None:
        self.message: str = "Unknown plant error"
        self.set_message(message)
        super().__init__(self.message)

    def set_message(self, message: str) -> None:
        if (message):
            self.message = message

    def get_message(self) -> str:
        return self.message

    def __str__(self) -> str:
        return f"Caught {self.__class__.__name__}: {self.get_message()}"


class PlantError(GardenError):
    ...


class WaterError(GardenError):
    ...


def plant_error(n: int) -> None:
    if (n > 10):
        raise PlantError("The tomato plant is wilting!")
    else:
        print("the tomato plant is fine")


def water_error(water_in_tank: int) -> None:
    if (water_in_tank > 10):
        raise WaterError("Not enough water in the tank!")
    else:
        print("Watter in tank is fine")


def testing_errors() -> None:
    print("\nTesting PlantError...")
    try:
        plant_error(11)
    except PlantError as e:
        print(e)
    print("\nTesting WaterError...")
    try:
        water_error(11)
    except WaterError as e:
        print(e)

    print("\nTesting catching all garden errors...")
    for op in (water_error, plant_error):
        try:
            if op == water_error:
                op(11)
            else:
                op(11)
        except GardenError as e:
            print(f"Caught GardenError: {e.get_message()}")

    print("\nAll custom error types work correctly!")


if __name__ == '__main__':
    print("=== Custom Garden Errors Demo ===")
    testing_errors()
