from sys import argv as av


def analyze_inventory(inv: dict[str, int]) -> None:
    if not inv:
        return
    total_items: int = len(inv)
    total_q: int = sum(inv.values())
    print(f"Total quantity of the {total_items} items: {total_q}")

    if total_q > 0:
        for i, q in inv.items():
            pct: float = round((q / total_q) * 100, 1)
            print(f"Item {i} represents {pct}%")

    max_ubundant: str = max(inv, key=inv.__getitem__)
    min_ubundant: str = min(inv, key=inv.__getitem__)
    print(
        f"Item most abundant: {max_ubundant} "
        f"with quantity {inv[max_ubundant]}"
    )
    print(
        f"Item least abundant: {min_ubundant} "
        f"sword with quantity {inv[min_ubundant]}"
    )


def parser(arr: list[str]) -> dict:
    inv: dict[str, int] = {}
    for i in arr:
        parts: list[str] = i.split(':')
        if len(parts) != 2:
            print(f"Error - invalid parameter '{i}'")
            continue
        k, v = parts[0].strip(), parts[1].strip()
        if not k:
            print(f"Error - invalid parameter '{i}'")
            continue
        if k in inv:
            print(f"Redundant item '{k}' - discarding")
            continue
        try:
            inv[k] = int(v)
        except ValueError:
            print(
                f"Quantity error for '{k}': "
                f"invalid literal for int() with base 10: '{v}'"
               )
    return inv


if __name__ == '__main__':
    print("=== Inventory System Analysis ===")
    inventory: dict = parser(av[1:])
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    analyze_inventory(inventory)
    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")
