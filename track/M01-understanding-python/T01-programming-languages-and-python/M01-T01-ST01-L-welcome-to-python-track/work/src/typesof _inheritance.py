1.# single inheritance
# one child class inherits from  one parent class

# Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

# Subclass
class Car(Vehicle):
    def honk(self):
        print("The car is honking. Beep beep!")

# Creating Instance
car1 = Car()
car1.start()  # Output: The vehicle is starting.
car1.honk()   # Output: The car is honking. Beep beep!

2.# Multiple inheritance - MRO
# one child inherits   from multiple parent
# Base Class 1
class Electric:
    def charge(self):
        print("The vehicle is charging.")

# Base Class 2
class Engine:
    def fuel(self):
        print("The vehicle is refueling.")

# Subclass inheriting from both
class HybridCar(Electric, Engine):
    def drive(self):
        print("The hybrid car is driving.")

# Creating Instance
hybrid_car = HybridCar()
hybrid_car.charge()  # Output: The vehicle is charging.
hybrid_car.fuel()    # Output: The vehicle is refueling.
hybrid_car.drive()   # Output: The hybrid car is driving.

3.# Multilevel inheritance
# A chain of inheritance.

# Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

# Intermediate Class
class Car(Vehicle):
    def honk(self):
        print("The car is honking. Beep beep!")

# Subclass
class ElectricCar(Car):
    def charge(self):
        print("The electric car is charging.")

# Creating Instance
electric_car = ElectricCar()
electric_car.start()  # Output: The vehicle is starting.
electric_car.honk()   # Output: The car is honking. Beep beep!
electric_car.charge() # Output: The electric car is charging.

# 4.Hierarchical Inheritance
# Multiple child classes inherit from on

# Base Class
class Appliance:
    def plug_in(self):
        print("The appliance is plugged in.")

# Subclass 1
class WashingMachine(Appliance):
    def wash_clothes(self):
        print("The washing machine is washing clothes.")

# Subclass 2
class Refrigerator(Appliance):
    def cool_food(self):
        print("The refrigerator is cooling food.")

# Creating Instances
washer = WashingMachine()
fridge = Refrigerator()

washer.plug_in()       # Output: The appliance is plugged in.
washer.wash_clothes()  # Output: The washing machine is washing clothes.

fridge.plug_in()       # Output: The appliance is plugged in.
fridge.cool_food()     # Output: The refrigerator is cooling food.

5.# Hybrid Inheritance
# Combination of multiple types 

# Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

# Subclass 1
class Car(Vehicle):
    def honk(self):
        print("The car is honking. Beep beep!")

# Subclass 2
class Electric:
    def charge(self):
        print("The vehicle is charging.")

# Subclass 3 inheriting from Car and Electric (Hybrid Inheritance)
class ElectricCar(Car, Electric):
    def drive(self):
        print("The electric car is driving silently.")

# Creating Instance
electric_car = ElectricCar()
electric_car.start()    # Output: The vehicle is starting.
electric_car.honk()     # Output: The car is honking. Beep beep!
electric_car.charge()   # Output: The vehicle is charging.
electric_car.drive()    # Output: The electric car is driving silently.

