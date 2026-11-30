# # Recursion method

# def display(n):
#     if n > 5:
#         return
#     print(n)
#     display(n + 1)
# display(1)    

# # Recursion
# def count(n):
#     if n == 0:
#         return
#     print(n)
#     count(n-1)
# count(3)     
# #####
# def factorial(n):
#     if n == 0 or n ==1:
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))        

# ###
# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1) + fib(n-2) 
# for i in range(11):
#     print(fib(i))      
 
# # WAP to find squares of list

# list = [1,2,3,4]

# result =[x**2 for x in list]
# print(result)

# # WAP to find even numbers from list = [1,2,3,4,5,6]

# list = [1,2,3,4,5,6]

# result = [x for x in list if x % 2 == 0 ]

# print(result)

# # WAP to find total of list = [1,2,3,4,5]
# list = [1,2,3,4,5]

# result = sum(list)

# print(result)

# ## another process
# list = [1,2,3,4,5]
# total = 0

# for x in list:
#     total = total + x
# print(total)    

# #Reduce()

# from functools import reduce
# def add(a, b):
#     return a + b
# numbers = [1,2,3,4,5]
# total = reduce(add, numbers)
# print(total)    

# #----------------------------------------------------------
# numbers = [1,2,3,4,5]
# squares = []
# for x in numbers:
#     squares.append(x * 2)
#     print(squares)
# #-----------------------------------------------------------
# def square(x):
#     return x * 2
# numbers = [1,2,3,4,5] 
# squares = list(map(square, numbers))
# print(squares)
#------------------------------------------------------------
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * 2, numbers))

print(squares)

#--------------------------------------------------------------
numbers = [1,2,3,4,5,6]
evens = []
for x in numbers:
    if x % 2 == 0:
        evens.append(x)
print(evens)
#---------------------------------------------------------------
def is_even(x):
    return x % 2 == 0
numbers = [1,2,3,4,5,6]
evens = list(filter(is_even, numbers))
print(evens)            

#----------------------------------------------------------------
numbers = [1,2,3,4,5,6]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)
#------------------------------------------------------------------

# ---------------- MAP FUNCTION ----------------

# 1. Using for loop
numbers = [1, 2, 3, 4, 5]
squares = []

for x in numbers:
    squares.append(x * 2)

print(squares)


# 2. Using map() with normal function
def square(x):
    return x * 2

numbers = [1, 2, 3, 4, 5]
squares = list(map(square, numbers))
print(squares)


# 3. Using map() with lambda
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * 2, numbers))
print(squares)


# ---------------- FILTER FUNCTION ----------------

# 4. Using for loop
numbers = [1, 2, 3, 4, 5, 6]
evens = []

for x in numbers:
    if x % 2 == 0:
        evens.append(x)

print(evens)


# 5. Using filter() with normal function
def is_even(x):
    return x % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(is_even, numbers))
print(evens)


# 6. Using filter() with lambda
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)


# ---------------- REDUCE FUNCTION ----------------

# 7. Using for loop
numbers = [1, 2, 3, 4, 5]
total = 0

for x in numbers:
    total = total + x

print(total)


# 8. Using reduce() with normal function
from functools import reduce

def add(a, b):
    return a + b

numbers = [1, 2, 3, 4, 5]
total = reduce(add, numbers)
print(total)


# 9. Using reduce() with lambda
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, numbers)
print(total)

#
from functools import reduce

def double(x):
    return x ** 2

def is_even(x):
    return x % 2 == 0

def add(x, y):
    return x + y

numbers = [2, 3, 4, 5, 6]

# Double each number → Keep only evens → Add them
result = reduce(
    add,
    filter(
        is_even,
        map(double, numbers)
    )
)

print(result)


# Using Lambda Functions (Map + Filter + Reduce)


print("------lambda------")

from functools import reduce

numbers = [1, 2, 3, 4, 5]

# No function name, no def, no return
# x is auto-assigned for map
# a, b are auto-assigned for reduce

result = reduce(
    lambda a, b: a + b,
    map(
        lambda x: x ** 2,
        filter(lambda x: x % 2 == 0, numbers)
    )
)

print(result)