from ex0.creature_factory import Creature, CreatureFactory
from abc import ABC, abstractmethod


class HealCapability(ABC):

    @abstractmethod
    def heal(self) -> str:
        pass


class TransformCapability(ABC):

    def __init__(self) -> None:
        self._state: bool = False

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass


class Sproutling(Creature, HealCapability):

    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        return f"{self._creature_name} uses Vine Whip!"

    def heal(self) -> str:
        return f"{self._creature_name} heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__(
            "Bloomelle", " Grass/Fairy"
        )

    def attack(self) -> str:
        return f"{self._creature_name} uses Petal Dance!"

    def heal(self) -> str:
        return (
                f"{self._creature_name} heals itself "
                "and others for a large amount"
            )


class Shiftling(Creature, TransformCapability):

    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self._state:
            return f"{self._creature_name}  performs a boosted strike!"
        return f"{self._creature_name} attacks normally."

    def transform(self) -> str:
        self._state = True
        return f"{self._creature_name} shifts into a sharper form!"

    def revert(self) -> str:
        self._state = False
        return f"{self._creature_name}  returns to normal."


class Morphagon(Creature, TransformCapability):

    def __init__(self) -> None:
        super().__init__(
            "Morphagon", "Normal/Dragon"
        )
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self._state:
            return (
                f"{self._creature_name} unleashes "
                "a devastating morph strike!"
            )
        return f"{self._creature_name} attacks normally."

    def transform(self) -> str:
        self._state = True
        return f"{self._creature_name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self._state = False
        return f"{self._creature_name} stabilizes its form."


class HealingCreatureFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return Sproutling()

    def create_evolved(self) -> Creature:
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return Shiftling()

    def create_evolved(self) -> Creature:
        return Morphagon()
