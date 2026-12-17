# # Function overloading
# def add(a, b):
#     print(a + b)

# def add(a, b, c):
#     print(a + b + c)

# # add(10, 20) # 30
# add(10, 20, 30) # 60


# # Default argument
# def add(a=0, b=0, c=0, d=0):
#     print(a + b + c + d)
# print(add(10, 20, 30, 40)) # 100
# print(add()) # 0
# print(add(10, 20)) # 30


# # *args - variable length argument
# def add(*number): # 0... n => list
#     print(sum(number))
# print(add(10, 20, 30, 40)) # 100
# print(add()) # 0
# print(add(10, 20)) # 30


# # **kwargs - variable length keyword argument
# def add(**number): # 0... n => dict
#     print(sum(number.values()))
# print(add(a=10, b=20, c=30, d=40)) # 100
# print(add()) # 0
# print(add(a=10, b=20)) # 30


# # Method Overriding
# class Payment:
#     def payment_method(self):
#         print("Payment method is any method")
# class Cash(Payment):
#     def payment_method(self):
#         print("Payment method is cash")
# class Cheque(Payment):
#     def payment_method(self):
#         print("Payment method is cheque")
# class Card(Payment):
#     def payment_method(self):
#         print("Payment method is card")

# cash = Cash()
# cheque = Cheque()
# card = Card()
# cash.payment_method()
# cheque.payment_method()
# card.payment_method()

# password = ""

# while password != "1234":
#     password = input("Enter password: ")

# print("Login successful")


# Duck Typing ex1

# class Parrot:
#     def fly(self):
#         print("Parrot is flying high in the sky!")

# class Airplane:
#     def fly(self):
#         print("Airplane is taking off!")  

# def make_it_fly(thing):
#     thing.fly()

# parrot = Parrot()
# airplane = Airplane()

# make_it_fly(parrot)
# make_it_fly(airplane)

# Duck typing EX2

class Cash:
    def payment(self):
        print("payment by Cash")
class Upi:
    def payment(self):
        print("payment by Upi")     
class Credit:
    def payment(self):
        print("payment by creditcard")

def make_it_payment(transaction):
    transaction.payment()

cash = Cash()

upi = Upi()

credit = Credit()

make_it_payment(cash)

make_it_payment(upi)

make_it_payment(credit)

# Duck typing ex3

class SMS():
    def message(self):
        print("communication by Sms")

class Email():
    def message(self):
        print("communication by Email")

class Whatsup():
    def message(self):
        print("communication by Whatsup")

def make_it_message(communication):
    communication.message()

sms = SMS()

email = Email()

whatsup = Whatsup()

make_it_message(sms)

make_it_message(email)

make_it_message(whatsup)







