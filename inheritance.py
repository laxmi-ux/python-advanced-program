#Single level inheritance

class Parent:
    family_name="shettys"


    def property(self):
        print("parent property")

    def bussiness(self):
        print("parent bussiness")



class Child(Parent):

    child_name="Chandan"

    def childproperty(self):
        print("Child property")

    def childbusiness(self):
        print("child business")

obj=Child()
obj.property()
obj.bussiness()
obj.childproperty()
obj.childbusiness()
print(obj.family_name)
print(obj.child_name)


obj2=Parent()
obj2.bussiness()
obj2.property()

obj2.childproperty()