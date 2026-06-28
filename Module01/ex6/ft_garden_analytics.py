class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.__name = name
        self.__height = height
        self.__age = age
        self.__stats = Plant.Statistics()

    def get_name(self) -> str:
        return self.__name

    def get_height(self) -> float:
        return self.__height

    def get_age(self) -> int:
        return self.__age

    def grow(self, amount: float) -> None:
        self.__height += amount
        self.__stats.add_grow()

    def age(self, days: int) -> None:
        self.__age += days
        self.__stats.add_age()

    def add_shade_stat(self) -> None:
        self.__stats.add_shade()

    def get_shade_stat(self) -> int:
        return self.__stats.get_shade()

    def show(self) -> None:
        print(
            f"{self.__name}: {self.__height:.1f}cm, "
            f"{self.__age} days old"
        )
        self.__stats.add_show()

    def show_statistics(self) -> None:
        self.__stats.show_statistics()

    @classmethod
    def create_anonymous(
        cls,
        name: str = "Unknown plant",
        height: float = 0.0,
        age: int = 0
    ) -> "Plant":
        return cls(name, height, age)

    @staticmethod
    def check_age(age: int) -> bool:
        if age < 365:
            return False
        else:
            return True

    class Statistics:
        def __init__(self) -> None:
            self.__show_counter = 0
            self.__age_counter = 0
            self.__grow_counter = 0
            self.__shade_counter = 0

        def add_grow(self) -> None:
            self.__grow_counter += 1

        def add_age(self) -> None:
            self.__age_counter += 1

        def add_show(self) -> None:
            self.__show_counter += 1

        def add_shade(self) -> None:
            self.__shade_counter += 1

        def get_shade(self) -> int:
            return self.__shade_counter

        def show_statistics(self) -> None:
            print(
                f"Stats: {self.__grow_counter} grow, {self.__age_counter} age,"
                f" {self.__show_counter} show"
            )


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self.__color = color
        self.__bloomed = False

    def bloom(self) -> None:
        self.__bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.__color}")
        if self.__bloomed:
            print(f"{self.get_name()} is blooming beautifully!")
        else:
            print(f"{self.get_name()} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float
                 ) -> None:
        super().__init__(name, height, age)
        self.__trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self.get_name()} now produces a shade of"
            f" {self.get_height():.1f}cm long and"
            f" {self.__trunk_diameter:.1f}cm wide."
            )
        self.add_shade_stat()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.__trunk_diameter:.1f}cm")

    def show_statistics(self) -> None:
        super().show_statistics()
        print(f"{self.get_shade_stat()} shade")


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int,
        color: str
    ) -> None:
        super().__init__(name, height, age, color)
        self.__seed_counter = 0

    def bloom(self) -> None:
        super().bloom()
        self.__seed_counter += 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.__seed_counter}")


def display_statistics(plant: Plant) -> None:
    plant.show_statistics()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}\n")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.bloom()
    rose.grow(8)
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_statistics(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "Yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_statistics(sunflower)
    print()

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    anonymous.show_statistics()


if __name__ == "__main__":
    main()
