class Parent:
    def __init__(self, name):
        self.name = name
        print("Parent Class")

    def display_name(self):
        print("Displaying Parent Details")


class Child(Parent):
    def __init__(self, name, roll_number):
        super().__init__(name)
        self.roll_number = roll_number
        print("Child Class")

    def display_name(self):
        super().display_name()
        print(f"Name: {self.name}, Roll Number: {self.roll_number}")


obj1 = Child("Madhab", 123)
obj1.display_name()

