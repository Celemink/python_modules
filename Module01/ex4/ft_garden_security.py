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
            print(f"Height update rejected")
        else:
            self.__height = height


def main():
    plant1 = Plant("Rose", -15, 10)
    print("=== Garden Security System ===")
    print(f"Plant created: {plant1.get_name()}, {plant1.set_height(-15)}")

main()