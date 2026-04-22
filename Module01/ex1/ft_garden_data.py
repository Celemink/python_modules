class Plant():
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print("=== Garden Plant Registry ===\n")
        print(f"{self.name}: {self.height}cm {self.age} days old")


def main():
    plant1 = Plant("Rose", 23, 30)
    plant1.show()


if __name__ == "__main__":
    main()
