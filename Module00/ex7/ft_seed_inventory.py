def ft_seed_inventory(seed_type: str, qty: int, unit: str) -> None:
    type_str = seed_type.capitalize()
    if unit == "packets":
        print(f"{type_str} seeds: {qty} packets available")
    elif unit == "grams":
        print(f"{type_str} seeds: {qty} grams total")
    elif unit == "area":
        print(f"{type_str} seeds: covers {qty} square meters")
    else:
        print("Unknown unit type")
