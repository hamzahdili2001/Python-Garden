class Plant:
    def __init__(self, name: str, age: int,
                 height: float) -> None:
        self._name: str = name
        if (height < 0):
            print("Height cannot be negative")
            self._height: float = 0
        else:
            self._height = height

        if (age < 0):
            print("Age cannot be negative")
            self._age = 0
        else:
            self._age = age

    def show_current_state(self) -> None:
        print(
            f"Current stat: {self._name}: "
            f"{self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def show(self) -> None:
        print(
            f"Plant created: {self._name}: "
            f"{self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def _show_error(self, value: str) -> None:
        print(
            f"{self._name}: error, {value} can't be negative\n"
            f"{value} update rejected"
        )

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            self._show_error("Height")
        else:
            self._height = new_height
            print(f"Height updated: {self.get_height():.1f}cm")

    def get_height(self) -> float:
        return self._height

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            self._show_error("Age")
        else:
            self._age = new_age
            print(f"Age updated: {self.get_age()} days")

    def get_age(self) -> int:
        return self._age


if __name__ == '__main__':
    print("=== Garden security system ===")
    rose: Plant = Plant("rose", 10, 15.0)
    rose.show()
    rose.set_height(25)
    rose.get_height()
    rose.set_age(30)
    rose.get_age()
    rose.set_height(-25)
    rose.get_height()
    rose.set_age(-30)
    rose.get_age()

    rose.show_current_state()
