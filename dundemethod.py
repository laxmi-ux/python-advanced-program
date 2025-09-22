class Employee:
    no_of_leaves=14
    def __init__(self,name,salary,role,phone):
        self.name=name
        self.salary=salary
        self.role=role
        self.phone=phone


 
    @classmethod
    def change_of_leaves(cls,n):
        cls.no_of_leaves=n

    
    @staticmethod
    def Company():
        print("I am Guvi")


    def __str__(self):
        return f"Employee name is {self.name}\n Employee salary is {self.salary}\n Employee role is {self.role}\n Employee phone number is {self.phone}\n No Of Leaves {self.no_of_leaves}"


    def __repr__(self):
         return f"Employee name is {self.name}\n Employee salary is {self.salary}\n Employee role is {self.role}\n Employee phone number is {self.phone}\n No Of Leaves {self.no_of_leaves}"


    def __add__(emp1,emp2):
        return emp1.salary+emp2.salary


    def __mul__(emp1,emp2):
        return emp1.salary*emp2.salary

    def __div__(emp1,emp2):
        return emp1.salary//emp2.salary

     
e1=Employee("Laxmi",500000,"Full stack Deveploer",2345678543)
e2=Employee("Neha",569997,"Web deveploer",34567765240)

print(e1+e2)
print(e1*e2)
print(e1//e2)