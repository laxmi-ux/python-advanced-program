class Human:
    def __init__(self,name):
        self.name=name

    def introduce(self):
        print(f"Hello,my name is {self.name}.")

    def perfrom_activity(self):
        pass

class Teacher(Human):
    def perfrom_activity(self):
        print(f"{self.name} is teaching.")

class Student(Human):
    def perfrom_activity(self):
        print(f"{self.name} is learning.")


#create instances of different humans
john = Teacher("John")
alice= Student("Alice")

#ploymorphism in action
people = [john, alice]

for person in people:
    person.introduce()
    person.perfrom_activity()