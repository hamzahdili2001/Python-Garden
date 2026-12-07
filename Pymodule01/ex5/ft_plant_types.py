class Plant:
    def __init__(self, name: str, age: int,
                 height: float) -> None:
        self._name: str = name
        self._height: float = 0
        self._age: int = 0
        self.set_height(height, True)
        self.set_age(age, True)

    def show(self) -> None:
        print(
            f"{self._name}: "
            f"{self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def _show_error(self, value: str, silent: bool) -> None:
        print(
            f"{self._name}: error, {value} can't be negative"
        )
        if not silent:
            print(f"{value} update rejected")

    def set_height(self, new_height: float, silent: bool = False) -> None:
        if (new_height < 0):
            self._show_error("Height", silent)
        else:
            self._height = new_height
            if not silent:
                print(f"Height updated: {self.get_height():.1f}cm")

    def get_height(self) -> float:
        return self._height

    def set_age(self, new_age: int, silent: bool = False) -> None:
        if (new_age < 0):
            self._show_error("Age", silent)
        else:
            self._age = new_age
            if not silent:
                print(f"Age updated: {self.get_age()} days")

    def get_age(self) -> int:
        return self._age

    def grow(self, days: int) -> None:
        self._height += days * 2.1

    def age(self, days: int) -> None:
        self._age += days


class Flower(Plant):
    def __init__(self, name: str, color: str, age: int, height: float) -> None:
        super().__init__(name, age, height)
        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if not self._bloomed:
            print(f"{self._name} has not bloomed yet")

    def bloom(self) -> None:
        print(f"[asking the {self._name} to bloom]")
        self._bloomed = True
        print(f"{self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, trunk_diameter: float,
                 age: int, height: float) -> None:
        super().__init__(name, age, height)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}")

    def produce_shade(self) -> None:
        print(f"[asking the {self._name} to produce shade]")
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self._trunk_diameter:.1f}cm wide."
            )


class Vegetable(Plant):
    def __init__(self, name: str, harvest_season: str,
                 age: int, height: float) -> None:
        super().__init__(name, age, height)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self, days: int) -> None:
        super().grow(days)
        super().age(days)
        print(f"[make tomato grow and age for {days} days]")
        self._nutritional_value += days

    def age(self, days: int) -> None:
        super().age(days)
        self._nutritional_value += days


if __name__ == '__main__':
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower: Flower = Flower(name="Rose", color="red", age=10, height=15)
    flower.show()
    flower.bloom()
    print("\n=== Tree")
    tree: Tree = Tree(name="Oak", height=200, age=365, trunk_diameter=5)
    tree.show()
    tree.produce_shade()
    print("\n=== Vegetable")
    vegetable: Vegetable = Vegetable(name="Tomato",
                                     height=5,
                                     age=10,
                                     harvest_season="April",
                                     )
    vegetable.show()
    vegetable.grow(20)
    vegetable.show()
