# class Bags:
#     name = "madhab"

#     def hello(self):
#         print("This is my company who creates Bag")

# reebok = Bags()
# campus = Bags()
# print(reebok.name)
# print(campus.name)
# reebok.hello()

# class student:
#     name = "chandra"
#     age = 22
#     def data(self):
#         print(f"{self.name} is a good student")

# s1 = student()
# print(s1.name, s1.age)
# s1.data()

# constructor in python

# class bags:
#     def __init__(self, material, zip, pockets):
#         self.material = material
#         self.zip = zip
#         self.pockets = pockets

# reebok = bags("leather", 2, 4)
# campus = bags("polyster", 4, 3)
# print(reebok.material, reebok.zip, reebok.pockets)
# print(campus.material, campus.zip, campus.pockets)

class Animal:
    def __init__(self, name):
        self.name = name
class Human(Animal):
    pass

    def details(self):
        print(f"the name of student {self.name}")

obj1 = Animal("Lion")
obj2 = Human("Ram")

print(obj1.name)
print(obj2.name)

print(obj2.details())
