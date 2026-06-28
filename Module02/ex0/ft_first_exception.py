def input_temperature(temp_str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    print("Input data is '25'")
    temperature = input_temperature("25")
    print(f"Temperature is now {temperature}°C\n")

    try:
        print("Input data is 'abc'")
        temperature = input_temperature("abc")
    except Exception as error:
        print("Caught input_temperature error:", error)

    print()
    print("All tests completed - program didn't crash!")


test_temperature()
