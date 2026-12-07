

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == "packets"):
        print("{0} seeds: {1} {2} available".format(seed_type.capitalize(),
                                                    quantity, unit))
    elif (unit == "grams"):
        print("{0} seeds: {1} {2} total".format(seed_type.capitalize(),
                                                quantity, unit))
    elif (unit == "area"):
        print("{0} seeds: covers {1} square meters".format(
            seed_type.capitalize(), quantity
        ))
    else:
        print("Unknown unit type")
