def ft_seed_inventory(seed_type: str, qty: int, unit: str) -> None:
    type = seed_type.capitalize()
    if unit == "packets":
        print(f"{type} seeds: {qty} packets available")
    elif unit == "grams":
        print(f"{type} seeds: {qty} grams total")
    elif unit == "area":
        print(f"{type} seeds: covers {qty} square meters")
    else:
        print("Unknown unit type")
