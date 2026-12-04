class Student:

    # Class attribute
    institute = "KodNest"

    # Constructor
    def __init__(self, name, marks):
        # Instance attributes
        self.name = name
        self.marks = marks

    # Instance method
    def display(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Institute: {self.institute}")

    # Instance method
    def study(self, course):
        print(f"{self.name} the student studies {course}")

    # Static method
    @staticmethod
    def trip(student):
        print(f"{student.name} go for a trip")

    # Class method
    @classmethod
    def change_institute(cls, new_institute):
        cls.institute = new_institute


# Creating objects
s1 = Student("Bhumika", 90)
s2 = Student("Sunitha", 88)

# Changing class attribute
Student.change_institute("KodNest-Technologies")

print(Student.institute)

# Calling instance methods
s1.display()
s2.display()

s1.study("Python")
s2.study("AI")

# Calling static method
Student.trip(s2)