from ex0 import FlameFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2.abstract_strategy import BattleStrategy
from ex0.creature_factory import CreatureFactory, AquaFactory
from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    print()
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, start1 = opponents[i]
            factory2, start2 = opponents[j]
            c1 = factory1.create_base()
            c2 = factory2.create_base()
            print()
            print("* Battle *")
            print(c1.describe())
            print(" vs. ")
            print(c2.describe())
            print(" now fight!")
            try:
                for line in start1.act(c1):
                    print(line)
                for line in start2.act(c2):
                    print(line)
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")
                return


if __name__ == '__main__':
    try:
        flame_factory: CreatureFactory = FlameFactory()
        healing_factory: CreatureFactory = HealingCreatureFactory()
        transform_factory: CreatureFactory = TransformCreatureFactory()
        aqua_factory: CreatureFactory = AquaFactory()
        normal_strat: BattleStrategy = NormalStrategy()
        aggressive_strat: BattleStrategy = AggressiveStrategy()
        defense_strat: BattleStrategy = DefensiveStrategy()
        print("Tournament 0 (basic)")
        print("[ (Flameling+Normal), (Healing+Defensive) ]")
        tournamnt0: list[tuple[CreatureFactory, BattleStrategy]] = [
            (flame_factory, normal_strat),
            (healing_factory, defense_strat)
        ]
        battle(tournamnt0)

        print()
        print("Tournament 1 (error)")
        print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
        tournamnt1: list[tuple[CreatureFactory, BattleStrategy]] = [
            (flame_factory, aggressive_strat),
            (healing_factory, defense_strat)
        ]

        battle(tournamnt1)

        print()

        print("Tournament 2 (multiple)")
        print(
            "[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]"
        )

        tournamnt2: list[tuple[CreatureFactory, BattleStrategy]] = [
            (aqua_factory, normal_strat),
            (healing_factory, defense_strat),
            (transform_factory, aggressive_strat)
        ]

        battle(tournamnt2)
    except Exception as e:
        print(f"Error Has accured: {e}")
