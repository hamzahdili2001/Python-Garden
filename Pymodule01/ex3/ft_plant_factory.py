class Plant:
    def __init__(self, name: str, starting_age: int,
                 starting_height: float) -> None:
        self.name = name
        self.starting_age = starting_age
        self.starting_height = starting_height

    def show(self) -> None:
        print(
            f"Created: {self.name}: "
            f"{self.starting_height:.1f}cm, "
            f"{self.starting_age} days old"
        )


if __name__ == '__main__':
    print("=== Plant Factory Output ===")
    rose: Plant = Plant("Rose", 30, 25)
    oak: Plant = Plant("Oak", 365, 200)
    cactus: Plant = Plant("Cactus", 90, 5)
    sunflower: Plant = Plant("Sunflower", 45, 80)
    fren: Plant = Plant("Fern", 120, 15)

    for i in [rose, oak, cactus, sunflower, fren]:
        i.show()
