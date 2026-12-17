# class Student:
#     def __add__(self, marks):
#         self.marks = marks

# s1 = Student(40)
# s2 = Student(70)        

# print(s1)

# print(s2)

# opoverloading

class Addition:
    def __init__(self, a):
        self.a = a

    def __add__(self, other):
        return self.a + other.a

obj1 = Addition(10)
obj2 = Addition(20)

print(obj1 + obj2)