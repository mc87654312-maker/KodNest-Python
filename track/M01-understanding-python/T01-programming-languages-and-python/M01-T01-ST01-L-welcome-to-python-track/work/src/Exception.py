# # DEH
# print("styart")
# a = 10 / 0
# print(a)
# print("stop")

# # UDEH
# print("start")
# try:
#     a = 10 / 0
#     print(a)
# except ZeroDivisionError:
#     print("Cannot divide by zero!")
# print("stop")

# NAME ERROR
# name = "Chandra"
# print("age")
# a = b / 10
# print(a)

# UDEH
# name = "Chandra"
# print("age")

# try:
#     a = b / 10
#     print(a)
# except NameError:
#     print("Variable 'b' is not defined")

# Value Error

# age = int(input("Enter age:"))
# print(age)

# # UDEH
# try:
#     age = int(input("Enter age:"))
#     print("age")
# except:
#     print("Error occured")    

# # type Error
# a = 10
# b = "20"
# print(a+b) 

# UDEH
# a = 10
# b = "20"

# try:
#     print(a + b)
# except TypeError:
#     print("Cannot add int and str directly")
   
# # index error
# names = ["madha", "Raju"]
# print(names[3])

# # UDEH
# names = ["madha", "Raju"]

# try:
#     print(names[3])
# except IndexError:
#     print("Index out of range")

# key error(its worked)

# stu_info = {
#     "name": "madha",
#     "age": 23,
# }
# print(stu_info["age"])

# key Error(Actual)
# stu_info = {
#     "name": "Ram",
#     "age": 23,
# }
# print(stu_info["salary"])

# stu_info = {
#     "name": "Ram",
#     "age": 23,
# }

# try:
#     print(stu_info["salary"])
# except KeyError:
#     print("Key 'salary' not found in stu_info")
# Attributr Error

# name = "Gamana"
# name.append("R")
# print(name)

#UDEH
# name = "Gamana"

# try:
#     name.append("R")
#     print(name)
# except AttributeError:
#     print("'str' object has no attribute 'append'")

#import Error
# from math import addition

# #UDEH
# try:
#     from math import addition
# except ImportError as e:
#     print(f"Import failed: {e}") 
