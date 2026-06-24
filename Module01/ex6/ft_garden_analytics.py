class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.__name = name
        self.__height = height
        self.__age = age

    def get_name(self):
        return self.__name

    def get_height(self):
        return self.__height

    def get_age(self):
        return self.__age

    def grow(self, amount):
        self.__height += amount

    def age(self, days):
        self.__age += days

    def show(self):
        print(
            f"{self.__name}: {self.__height:.1f}cm, "
            f"{self.__age} days old"
        )

    def set_height(self, height: int):
        if height < 0:
            print(f"{self.__name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.__height = height
            print(f"Height updated: {self.__height}cm")

    def set_age(self, age: int):
        if age < 0:
            print(f"{self.__name}: Error, age can't be negative")
            print("Age update rejected \n")
        else:
            self.__age = age
            print(f"Age updated: {self.__age} days \n")


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str):
        super().__init__(name, height, age)
        self.__color = color
        self.__bloomed = False
        self.__seed_counter = 0

    def bloom(self):
        self.__bloomed = True
        self.__seed_counter += 1

    def show(self):
        super().show()
        print(f"Color: {self.__color}")
        if self.__bloomed:
            print(f"{self.get_name()} is blooming beautifully!")
        else:
            print(f"{self.get_name()} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int, trunk_diameter: int):
        super().__init__(name, height, age)
        self.__trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(
            f"Tree {self.get_name()} now produces a shade of"
            f" {self.get_height():.1f}cm long and"
            f" {self.__trunk_diameter:.1f}cm wide."
            )

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.__trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(
        self, name: str, height: int, age: int,
        harvest_season: str
    ):
        super().__init__(name, height, age)
        self.__harvest_season = harvest_season
        self.__nutritional_value = 0

    def grow(self, amount):
        super().grow(amount)

    def age(self, days):
        super().age(days)
        self.__nutritional_value += days

    def show(self):
        super().show()
        print(f"Harvest season: {self.__harvest_season}")
        print(f"Nutritional value: {self.__nutritional_value}")


def main():
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print("=== Is 30 days more than a year? -> False")
    print("Is 400 days more than a year? -> True\n")
    
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    print("Stats ")
    rose.bloom()
    rose.show()
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.grow(42)
    tomato.age(20)
    tomato.show()


if __name__ == "__main__":
    main()
