def input_temperature(temp_str: str) -> int:
    number: int = int(temp_str)
    return number


def test_temperature() -> None:
    for temp in ("25", "abc"):
        try:
            print(f"Input data is '{temp}'")
            temperature: int = input_temperature(temp)
            print(f"Temperature is now {temperature}°C\n")
        except Exception as e:
            print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == '__main__':
    print("=== Garden Temperature ===\n")
    test_temperature()
