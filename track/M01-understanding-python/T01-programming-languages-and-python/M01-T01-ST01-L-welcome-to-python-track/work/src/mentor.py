class Mentor:

    def teach(self):
        print(f"{self.name} is teaching {self.skills}")

m1 = Mentor()
m1.name = "Ayush"
m1.age = 25
m1.skills = "java"
print(m1.name, m1.age, m1.skills)
m1.teach()

m2 = Mentor()
m2.name = "shankar"
m2.age = 25
m2.skills = "python"
print(m2.name, m2.age, m2.skills)
m2.teach()

