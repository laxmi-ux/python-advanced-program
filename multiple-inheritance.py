class Father:
    def __int__(self,name):
        self.name=name

    def provide(self):
        return f"{self.name} provide for the family..."
        print("Constructor - Father")


#parent class-2
class Mother:
    def __int__(self,name):
        self.name=name

    def nurture(self):
        return f"{self.name} nurture the children"
        print("Constructor - Mother")

#child class inherits from both father and mother class and achives the multiple inheritance
class Child(Father,Mother):
    def __int__(self,name):
       # super().__int__(name)
        Father.__int__(self.name)
        Mother.__int__(self.name)
        print("Constructor - children")


    def play(self):
        return f"{self.name} plays with friends"


#create the object for the child

ark=Child("ARK")

print(ark.provide())
print(ark.nurture())
print(ark.play())