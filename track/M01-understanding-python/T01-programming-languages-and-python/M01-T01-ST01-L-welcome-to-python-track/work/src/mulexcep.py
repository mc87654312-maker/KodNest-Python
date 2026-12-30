#multiple exception
# stu = {
#     "name": "Ram"
# }

# num = [1, 2, 3, 4]
# try:
#     print(stu["salary"])
#     print(num[2])
#     age = int(input("Enter age:"))
#     print(age)
#     print(10 + "10")
# except IndexError:
#     print("Index out of range")
# except TypeError as e:
#     print("Type doesnot match", e)
# except ValueError:
#     print("Invalid Input")
# # general Except block
# except Exception as e:
#     print("Exception raised:", e)           

print("-------------------------------------------------------")

print("Program started")
try:
    age = int(input("Enter age:")) # Exception / no
except Exception as e:
    print(e)
else:
    print(age)
finally:
    print("Program terminated")        

