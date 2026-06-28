class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.__name = name
        self.__height = height
        self.__age = age

    def get_name(self) -> str:
        return self.__name

    def get_height(self) -> float:
        return self.__height

    def get_age(self) -> int:
        return self.__age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.__name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.__height = height
            print(f"Height updated: {self.__height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.__name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self.__age = age
            print(f"Age updated: {self.__age} days")


def main() -> None:
    plant1 = Plant("Rose", 15.0, 10)

    print("=== Garden Security System ===")
    print(
        f"Plant created: {plant1.get_name()}: "
        f"{plant1.get_height()}cm, {plant1.get_age()} days old\n"
    )

    plant1.set_height(25.0)
    plant1.set_age(30)
    print()
    plant1.set_height(-10)
    plant1.set_age(-30)
    print()

    print(
        f"Current state: {plant1.get_name()}: "
        f"{plant1.get_height()}cm, {plant1.get_age()} days old"
    )


if __name__ == "__main__":
    main()
