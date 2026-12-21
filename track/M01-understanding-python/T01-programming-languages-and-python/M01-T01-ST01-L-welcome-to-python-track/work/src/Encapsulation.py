# class Person:
#     def __init__(self, name, age):
#         self.name = name          # Public attribute
#         self.__age = age          # Private attribute

#     # Public method to get age
#     def get_age(self):
#         return self.__age

#     # Public method to set age (with some validation)
#     def set_age(self, age):
#         if age > 0:
#             self.__age = age
#         else:
#             print("Invalid age. Age must be positive.")


# # Creating an instance of Person
# person1 = Person("Alice", 30)

# # Accessing public and private members
# print(person1.name)          # Output: Alice
# print(person1.get_age())     # Output: 30

# person1.set_age(35)          # Updating age
# print(person1.get_age())     # Output: 35

# person1.set_age(-5)          # Output: Invalid age. Age must be positive.


####

class Bank:
    def __init__(self):
        self.__balance = 30000  # Private variable

    # Getter method
    def get_balance(self):
        return self.__balance

    # Deposit method
    def deposit(self, amt):
        if amt > 0:
            self.__balance += amt
            print("Amount deposited:", amt)
        else:
            print("Invalid deposit amount")

    # Withdraw method
    def withdraw(self, amt):
        if amt > 0 and amt <= self.__balance:
            self.__balance -= amt
            print("Amount withdrawn:", amt)
        else:
            print("Insufficient balance or invalid amount")


# Object creation
class StudentProfile:
    def __init__(
        self,
        student_id,
        name,
        score
    ):
        self.__student_id = student_id
        self.name = name
        self.__score = score

    @property
    def student_id(self):
        return self.__student_id

    @property
    def score(self):
        return self.__score

    @property
    def result(self):
        if self.__score >= 60:
            return "Passed"
        return "Needs Practice"


student = StudentProfile(
    101,
    "Asha",
    85
)

print(f"Student ID: {student.student_id}")
print(f"Name: {student.name}")
print(f"Score: {student.score}")
print(f"Result: {student.result}")