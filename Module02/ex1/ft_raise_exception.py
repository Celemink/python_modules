def input_temperature(temp_str) -> int:
    temperature = int(temp_str)

    if temperature > 40:
        raise Exception(f"{temperature} °C is too hot for plants (max 40°C)")
    if temperature < 0:
        raise Exception(f"{temperature}°C is too cold for plants (min 0°C)")
    return temperature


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

    try:
        print("Input data is '100'")
        temperature = input_temperature("100")
        print(f"Temperature is now {temperature}°C")
    except Exception as error:
        print("Caught input_temperature error:", error)

    try:
        print("Input data is '-50'")
        temperature = input_temperature("100")
        print(f"Temperature is now {temperature}°C")
    except Exception as error:
        print("Caught input_temperature error:", error)

    print()
    print("All tests completed - program didn't crash!")


test_temperature()
