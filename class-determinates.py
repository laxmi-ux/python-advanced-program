class person:
    name="person"
    age="age"

    def eat(self):
        print(f'{self.name} eats')

    def sleep(self):
        print(f'{self.name} sleep')

    def code(self):
        print(f'{self.name} code like a pro ')

    def persondetails(self):
        print(f'person name is {self.name} \n Person age is {self.age}')


p1=person()
p1.name="Laxmi"
p1.age=20
p1.eat()
p1.sleep()
p1.code()
p1.persondetails()

print("\n")
p2=person()
p2.name="rahi"
p2.age=25
p2.company="infosys"
p2.role="Full stack developer"
p2.sleep()
p2.persondetails()
print(p2.company)
print(p2.role)