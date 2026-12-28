from ex0 import AquaFactory, FlameFactory
from ex0.creature_factory import CreatureFactory, Creature


def test_creature_factory(obj: CreatureFactory) -> None:
    print("Testing factory")
    base: Creature = obj.create_base()
    evol: Creature = obj.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evol.describe())
    print(evol.attack())


def test_creature_battle(creature1: CreatureFactory,
                         creature2: CreatureFactory) -> None:
    print("Testing battle")
    base1: Creature = creature1.create_base()
    base2: Creature = creature2.create_base()
    print(base1.describe())
    print(" vs. ")
    print(base2.describe())
    print(" fight! ")
    print(base1.attack())
    print(base2.attack())


if __name__ == "__main__":
    try:
        flamefactory: CreatureFactory = FlameFactory()
        aquafactory: CreatureFactory = AquaFactory()
        test_creature_factory(flamefactory)
        print()
        test_creature_factory(aquafactory)
        print()
        test_creature_battle(flamefactory, aquafactory)
    except Exception as e:
        print(f"Got exception: {e}")
