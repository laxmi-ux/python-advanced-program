#single level inheritance with constructor

class Company:          #Parent / Base class

    #intializing the constructor
    def __init__(self,name,location,dcbranch):
        #setting the value
        self.name=name
        self.location=location
        self.dcbranch=dcbranch
        print("I have set the value for the company")



    def companyDetails(self):
        return f"\n Company name is {self.name}\n Company located at {self.location}\n DC Branch {self.dcbranch}"

#archive the single level inheritance

class Employee(Company):
    
    #intializing the constructor
    def __init__(self,name,location,dcbranch,empid,empname,emprole):
        #setting the value
        self.name=name
        self.location=location
        self.dcbranch=dcbranch
        self.empid=empid
        self.empname=empname
        self.emprole=emprole
        print("I have set the value for class Employee")


         def employeeDetails(self):
        return f"\n Company name is {self.name}\n Company located at {self.location}\n DC Branch {self.dcbranch} \n Empolyee id {self.empid}\n Employee name is {self.empname}\n Employee Roles is {self.emprole}"



c1=Company("Guvi","Nashik","Maharashtra")               #objectname=classname with parameter
companydata=c1.companyDetails()
print(companydata)


emp1=Employee("Guvi","Nashik","Maharashtra","IIT madras","Guvi123","Laxmi","Full Stack deveploer")

CompanyDetails=emp1.companyDetails()
print(companyDetails)

Employeedetails=emp1.employeeDetails()
print(Employeedetails)