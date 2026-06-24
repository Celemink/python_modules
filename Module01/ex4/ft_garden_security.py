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


def main():
    plant1 = Plant("Rose", 15.0, 10)
    print("=== Garden Security System ===")
    print(
        f"Plant created: {plant1.get_name()}: "
        f"{plant1.get_height()}cm, {plant1.get_age()} days old \n"
        )
    plant1.set_height(25.0)
    plant1.set_age(30)
    plant1.set_height(-10)
    plant1.set_age(-30)

    print(
        f"Current state: {plant1.get_name()}: "
        f"{plant1.get_height()}cm, {plant1.get_age()} days old"
        )


if __name__ == "__main__":
    main()
