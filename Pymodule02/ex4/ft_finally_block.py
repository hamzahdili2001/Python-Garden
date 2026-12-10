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


def water_plant(plant_name: str) -> None:
    if (plant_name != plant_name.capitalize()):
        raise PlantError(f"Invalid plant name to water: {plant_name}")
    else:
        print(f"Watering {plant_name}: [OK]")


def test_watering_system(names: tuple[str, ...]) -> None:
    print("Opening watering system")
    try:
        for name in names:
            water_plant(name)
    except PlantError as e:
        print(e)
        print("..ending tests and returning to main")
    finally:
        print("Closing watering system")


if __name__ == '__main__':
    print("=== Garden Watering System ===")
    print("\nTesting valid plants...")
    test_watering_system(("Tomato", "Lettuce", "Carrots"))
    print("\nTesting invalid plants...")
    test_watering_system(("Tomato", "lettuce", "Carrots"))
    print("\nCleanup always happens, even with errors!")
