class Plant():
    def __init__(self, name, height, age, growth):
        self.name = name
        self.height = height
        self.age = age
        self.growth = growth

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        for i in range(7):
            print(f"=== Day {i + 1} ===")
            self.height += self.growth
            self.age += 1
            self.height = round(self.height, 2)
            self.show()
        print(f"Growth this week: {round(self.growth * 7, 2)}cm")


def main():
    print("=== Garden Plant Growth ===")
    plant1 = Plant("Rose", 25.0, 30, 0.8)
    plant1.show()
    plant1.grow()


if __name__ == "__main__":
    main()
