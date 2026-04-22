def ft_count_harvest_recursive():
    day_count = int(input("Days until harvest: "))

    def print_day(i):
        if i > day_count:
            print("Harvest time!")
            return
        print(f"Day {i}")
        print_day(i + 1)

    print_day(1)
