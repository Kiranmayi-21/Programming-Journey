from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius **2
circle = Circle(5)
print("Area of Circle:",circle.area())       

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
rectangle=Rectangle(2,3)
print("Area of Rectangle:",rectangle.area())     

from abc import ABC,abstractmethod
class Square(ABC):
    @abstractmethod
    def area(self):
        pass
class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        return side*side
square= Square(5)
print("Area of Square:",square.area())                                                                                                                                                                                                                                                            /