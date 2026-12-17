class Student:
    def __add__(self, marks):
        self.marks = marks

s1 = Student(40)
s2 = Student(70)        

print(s1)

print(s2)