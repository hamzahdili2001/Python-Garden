from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.creature_capabilities import (
        Creature,
        HealCapability,
        TransformCapability
    )


def testing_healing_factory(obj: HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability")
    base: Creature = obj.create_base()
    evol: Creature = obj.create_evolved()
    print(" base: ")
    print(base.describe())
    print(base.attack())
    if isinstance(base, HealCapability):
        print(base.heal())
    print(" evolved: ")
    print(evol.describe())
    print(evol.attack())
    if isinstance(evol, HealCapability):
        print(evol.heal())


def testing_transform_factory(obj: TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability")
    base: Creature = obj.create_base()
    evol: Creature = obj.create_evolved()
    print(" base: ")
    print(base.describe())
    print(base.attack())
    if isinstance(base, TransformCapability):
        print(base.transform())
    print(base.attack())
    if isinstance(base, TransformCapability):
        print(base.revert())
    print(" evolved: ")
    print(evol.describe())
    print(evol.attack())
    if isinstance(evol, TransformCapability):
        print(evol.transform())
    print(evol.attack())
    if isinstance(evol, TransformCapability):
        print(evol.revert())


if __name__ == "__main__":
    try:
        healing_factory: HealingCreatureFactory = HealingCreatureFactory()
        transform_factory: TransformCreatureFactory = (
                TransformCreatureFactory()
            )
        testing_healing_factory(healing_factory)
        print()
        testing_transform_factory(transform_factory)
    except Exception as e:
        print(f"Got exception: {e}")
