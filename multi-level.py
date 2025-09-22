'''
class Grandfather:

    def grands(self):
        print("grand father")

class Father(Grandfather):

    def father(self):
        print("father")

class Son(Father):
    def son(self):
        print("son")



s1=Son()
s1.son()
s1.father()
s1.grands()


f1=Father()
f1.father()
f1.grands()

'''


class A:
    name="Class A"
    def ADetails(self):
      print("I am the A details")


class B(A):
    name="Class B"
    def BDetails(self):
      print("I am the B details")


class C(B):
    name="Class C"
    def CDetails(self):
     print("I am the C details")

class D(C):
    name="Class D"
    def DDetails(self):
     print("I am the D details")



d=D()
d.ADetails()
d.BDetails()
d.CDetails()
d.DDetails()
print(d.name)