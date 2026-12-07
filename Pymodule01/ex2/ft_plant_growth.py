class Plant:
    def __init__(self, plant_name: str, plant_age: int,
                 plant_height: float) -> None:
        self.plant_name = plant_name
        self.plant_age = plant_age
        self.plant_height = plant_height
        self.initial_height = plant_height

    def grow(self) -> None:
        self.plant_height = round(self.plant_height + 0.8, 1)

    def age(self) -> None:
        self.plant_age += 1

    def show(self) -> None:
        print(
            f"{self.plant_name}: "
            f"{self.plant_height:.1f}cm, "
            f"{self.plant_age} days old"
        )
        for i in range(1, 8):
            self.grow()
            self.age()
            print(f"=== Day {i} ===")
            print(
                f"{self.plant_name}: "
                f"{self.plant_height}cm, "
                f"{self.plant_age} days old"
            )
        growth = self.plant_height - self.initial_height
        print(f"Growth this week: {round(growth, 1)}cm")


if __name__ == '__main__':
    print("=== Garden Plant Growth ===")
    rose: Plant = Plant("Rose", 30, 25)
    rose.show()
