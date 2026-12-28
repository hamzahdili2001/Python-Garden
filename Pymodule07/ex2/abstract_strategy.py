from ex1.creature_capabilities import TransformCapability, HealCapability
from ex0.creature_factory import Creature
from abc import ABC, abstractmethod
from typing import Any


class BattleStrategy(ABC):

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> Any:
        pass


class NormalStrategy(BattleStrategy):

    def is_valid(self, creature: Creature) -> bool:

        if isinstance(creature, Creature):
            return True
        return False

    def act(self, creature: Creature) -> list[str]:
        if not self.is_valid(creature):
            raise Exception(
                f"Invalid creature '{creature.__class__.__name__}' "
                f"for '{self.__class__.__name__}'"
            )
        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, TransformCapability):
            return True
        return False

    def act(self, creature: Creature) -> list[str] | None:
        if not self.is_valid(creature):
            raise Exception(
                f"Invalid creature '{creature.__class__.__name__}' "
                f"for '{self.__class__.__name__}'"
            )
        if isinstance(creature, TransformCapability):
            return [creature.transform(), creature.attack(), creature.revert()]
        return None


class DefensiveStrategy(BattleStrategy):

    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, HealCapability):
            return True
        return False

    def act(self, creature: Creature) -> list[str] | None:
        if not self.is_valid(creature):
            raise Exception(
                f"Invalid creature '{creature.__class__.__name__}' "
                f"for '{self.__class__.__name__}'"
            )
        if isinstance(creature, HealCapability):
            return [creature.attack(), creature.heal()]
        return None
