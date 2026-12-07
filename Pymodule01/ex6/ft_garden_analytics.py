class Plant:

    class Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def increase_grow(self) -> None:
            self._grow_count += 1

        def increase_age(self) -> None:
            self._age_count += 1

        def increase_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, "
                f"{self._show_count} show"
            )

    def __init__(self, name: str, age: int,
                 height: float) -> None:
        self._stats = self.Stats()
        self._name: str = name
        self._height: float = 0
        self._age: int = 0
        self.set_age(age, silent=True)
        self.set_height(height, silent=True)

    def show(self) -> None:
        self._stats.increase_show()
        print(
            f"{self._name}: "
            f"{self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def _show_error(self, value: str, silent: bool = False) -> None:
        print(f"{self._name}: error, {value} can't be negative")
        if not silent:
            print(f"{value} update rejected")

    def set_height(self, new_height: float, silent: bool = False) -> None:
        if (new_height < 0):
            self._show_error("Height")
        else:
            self._height = new_height
            if not silent:
                print(f"Height updated: {self.get_height():.1f}cm")

    def get_height(self) -> float:
        return self._height

    def set_age(self, new_age: int, silent: bool = False) -> None:
        if (new_age < 0):
            self._show_error("Age")
        else:
            self._age = new_age
            if not silent:
                print(f"Age updated: {self.get_age()} days")

    def get_age(self) -> int:
        return self._age

    def grow(self, days: int) -> None:
        self._stats.increase_grow()
        self._height += days * 2.1

    def age(self, days: int) -> None:
        self._stats.increase_age()
        self._age += days

    @staticmethod
    def is_old(age: int) -> bool:
        return (age > 365)

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls(name="Unknown plant", age=0, height=0)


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
        else:
            print(f"{self._name} is blooming beautifully!")

    def bloom(self) -> None:
        print(f"[asking the {self._name} to bloom]")
        self._bloomed = True


class Seed(Flower):
    def __init__(self, name: str, color: str, age: int,
                 height: float) -> None:
        super().__init__(name, color, age, height)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(self, name: str, trunk_diameter: float,
                 age: int, height: float) -> None:
        super().__init__(name, age, height)
        self._trunk_diameter = trunk_diameter
        self._shades_count = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}")

    def produce_shade(self) -> None:
        self._shades_count += 1
        print(f"[asking the {self._name} to produce shade]")
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self._trunk_diameter:.1f}cm wide."
            )

    def display_shades_count(self) -> None:
        print(f"{self._shades_count} shade")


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


def display_statistic(instance: Plant) -> None:
    print(f"[statistics for {instance._name}]")
    instance._stats.display()


if __name__ == '__main__':
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_old(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_old(400)}")
    print("=== Flower")
    flower: Flower = Flower(name="Rose", color="red", age=10, height=15)
    flower.show()
    display_statistic(flower)
    flower.bloom()
    flower.grow(3)  # 3.8
    flower.show()
    display_statistic(flower)
    print("\n=== Tree")
    tree: Tree = Tree(name="Oak", height=200, age=365, trunk_diameter=5)
    tree.show()
    display_statistic(tree)
    tree.display_shades_count()
    tree.produce_shade()
    display_statistic(tree)
    tree.display_shades_count()
    print("\n=== Seed")
    sunflower: Seed = Seed(name="Sunflower",
                           height=80,
                           age=45,
                           color="yellow"
                           )

    sunflower.show()
    sunflower.bloom()
    sunflower.grow(14)  # 14.3
    sunflower.show()
    display_statistic(sunflower)

    print("\n=== Anonymous")
    anonymous: Plant = Plant.create_anonymous()
    anonymous.show()
    display_statistic(anonymous)
