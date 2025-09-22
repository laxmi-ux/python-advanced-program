class Animals:
    def speak(self):
        print("Animal doesn't speaks")

class Dog(Animals):
    def speak(self):
        print("Doge Barks")

class Cat(Animals):
   # def speak(self):
       # print("Cats meows")
       pass



obj=Cat()
obj.speak()