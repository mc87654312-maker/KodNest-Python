from calculator import *
add(10, 20)
mul(10, 20)

import math as m
print("Square root is", m.sqrt(16))
print("factorial of 5 is",m.factorial(5))
print("the pi value is", m.pi)

import sys

print(sys.version)

import random as r
print(r.randint(1, 5))

import calendar as c
print(c.calendar(2027))

import datetime as dt
print(dt.datetime.today())

import os
print(os.getcwd())

import statistics
numbers = [10, 20, 30, 40, 50]
print(statistics.mean(numbers))
print(statistics.median(numbers))

import string

print(string.ascii_letters)
print(string.digits)
print(string.punctuation)
