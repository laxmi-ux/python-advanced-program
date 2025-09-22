# Multi level inheritance with constructor

class Company:          # Parent / Base class

    # initializing the constructor
    def __init__(self, name, location, dcbranch):
        # setting the value
        self.name = name
        self.location = location
        self.dcbranch = dcbranch
        print("I have set the value for the Company")

    def companyDetails(self):
        return f"\nCompany name is {self.name}\nCompany located at {self.location}\nDC Branch {self.dcbranch}"


# Single level inheritance
class Employee(Company):
    
    # initializing the constructor
    def __init__(self, name, location, dcbranch, empid, empname, emprole):
        # calling parent constructor
        super().__init__(name, location, dcbranch)
        self.empid = empid
        self.empname = empname
        self.emprole = emprole
        print("I have set the value for Employee")

    def employeeDetails(self):
        return f"""\nCompany name is {self.name}
Company located at {self.location}
DC Branch {self.dcbranch}
Employee id {self.empid}
Employee name is {self.empname}
Employee Role is {self.emprole}"""


# Multilevel inheritance
class Manager(Employee):
    def __init__(self, name, location, dcbranch, empid, empname, emprole, department, managername):
        # calling Employee constructor
        super().__init__(name, location, dcbranch, empid, empname, emprole)
        self.department = department
        self.managername = managername
        print("I have set the value for Manager")

    def employeeFullDetails(self):
        return f"""\nCompany name is {self.name}
Company located at {self.location}
DC Branch {self.dcbranch}
Employee id {self.empid}
Employee name is {self.empname}
Employee Role is {self.emprole}
Employee Department {self.department}
Employee Manager {self.managername}"""


# Creating object of Manager class
obj = Manager("Guvi", "Nashik", "IIT Madras", "Guvi@1234", "Laxmi", "Full Stack Developer", "Computer Application", "Rohan")


cdetails=obj.companyDetails()
edetails=employeeDetails()
mdetails=employeeFullDetails()
print(cdetails)
print(edetails)
print(mdetails)






c1=Company("Guvi","Nashik","Maharashtra")               #objectname=classname with parameter
companydata=c1.companyDetails()
print(companydata)


emp1=Employee("Guvi","Nashik","Maharashtra","IIT madras","Guvi123","Laxmi","Full Stack deveploer")

CompanyDetails=emp1.companyDetails()
print(companyDetails)

Employeedetails=emp1.employeeDetails()
print(Employeedetails)

'''