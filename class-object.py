class Human:
    #creating a data member of the class
    human_name="human name"
    age=21
    category=['male','female']

    # method of the clas
    def humandetails(self):
        print(f"Human name is{self.human_name}\nHuman age is {self.age}\n human categroy is{categroy}")

    def greeting():



obj1=Human()
print(type(obj1))
print(obj1.human_name)
print(obj1.age)
print(obj1.category)

obj1.humandetails()
obj1.greeting()