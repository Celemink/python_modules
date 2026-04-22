def ft_count_harvest_iterative():
    day_count = int(input("Days until harvest: "))
    for day_count in range(1, day_count + 1):
        print(f"Day {day_count}")
    print("Harvest time!")
