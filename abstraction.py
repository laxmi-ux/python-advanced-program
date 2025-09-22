from abc import ABC, abstractmethod

#abstract base class
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


#class circle and inherit the abstract class shape inside it 
class Circle(Shape):
    
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return math.pi*self.radius*self.radius

    def perimeter(self):
        return 2*math.pi*self.radius


#class Rectangle and inherits the abstraction 

class Rectangle(Shape):

    def __init__(self,length,width):
        self.length=length
        self.width=width
    
    def area(self):
        return self.length*self.width

    def perimeter(self):
        return 2*self.length*self.width


class Square(Rectangle):

    def __init__(self,side):
        super().__init__(side, side)



circle=Circle(5)
rec=Rectangle(5,5)
sq=Square(10)

print(f"Cricle  Area is{circle.area()} & perimeter is {circle.perimeter()}")
print(f"Rectangle area is {rec.area()} & perimeter is {rec.perimeter()}")
print(f"Square area is {sq.area()} & perimeter is {sq.perimeter()}")