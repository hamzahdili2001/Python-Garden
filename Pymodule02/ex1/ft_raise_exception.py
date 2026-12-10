def input_temperature(temp_str: str) -> int:
    number: int = int(temp_str)
    if (number < 0):
        raise Exception(f'{number}°C is too cold for plants (min 0°C)')
    if (number > 40):
        raise Exception(f'{number}°C is too hot for plants (max 40°C)')

    return number


def test_temperature() -> None:
    for temp in ("25", "abc", "100", "-50"):
        try:
            print(f"Input data is '{temp}'")
            temperature: int = input_temperature(temp)
            print(f"Temperature is now {temperature}°C")
            print()
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
            print()

    print("\nAll tests completed - program didn't crash!")


if __name__ == '__main__':
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
