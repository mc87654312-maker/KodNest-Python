# Parent Class
class Employee:

    def __init__(self, empname, empage, empsalary, emprole):
        self.empname = empname
        self.empage = empage
        self.empsalary = empsalary
        self.emprole = emprole

    # Inherited method
    def displayinfo(self):
        print(f"Employee Name: {self.empname}")
        print(f"Employee Age: {self.empage}")
        print(f"Employee Salary: {self.empsalary}")
        print(f"Employee Role: {self.emprole}")

    # Parent method
    def work(self):
        print("Employee is working")


# Child Class - Developer
class Developer(Employee):

    # Overridden method
    def work(self):
        print("Development Work")

    # Specialized method
    def salary(self, amt):
        print(f"Developer is developing project: {amt}")


# Child Class - Tester
class Tester(Employee):

    # Overridden method
    def work(self):
        print("Testing Work")

    # Specialized method
    def salary(self, amt):
        print(f"Tester is testing project: {amt}")


# Object creation
dev = Developer("Alice", 25, 50000, "Developer")
test = Tester("Bob", 27, 45000, "Tester")


print("------ Developer ------")
dev.displayinfo()       # Inherited
dev.work()              # Overridden
dev.salary(50000)       # Specialized

print("\n------ Tester ------")
test.displayinfo()      # Inherited
test.work()             # Overridden
test.salary(45000)      # Specialized


