class Student:
    name = "vikash"
    cgpa = 7.13
    age = 22
    def study(self):
        print(self.name, "studies")
    def project(self):   
        print(self.name, "does project")
sv = Student()
print(sv.name)
print(sv.cgpa)
print(sv.age)
sv.study()
sv.project()        


# By using mentor
class Mentor:
    name = "chandra"
    age = 22
    skill = "python"
    def teach(self):
        print(self.name, "python")
    def grooms(self):
        print(self.name, "IT")  
    def project(self):
        (self.name, "project")

mn = Mentor()
print(mn.name)
print(mn.age)
print(mn.skill)  
mn.teach()
mn.grooms()
mn.project()      



