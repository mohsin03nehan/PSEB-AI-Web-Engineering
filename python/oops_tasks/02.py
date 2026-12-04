# Rectangle Calculator

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def is_square(self):
        return self.length == self.width

area1 = Rectangle(10,4)
perimeter1 = Rectangle(10,4)
is_square1 = Rectangle(10,4)

area2 = Rectangle(5,5)
perimeter2 = Rectangle(5,5)
is_square2 = Rectangle(5,5)

print("Area of rectangle 1:", area1.area())
print("Perimeter of rectangle 1:", perimeter1.perimeter())
print("Is rectangle 1 a square?", is_square1.is_square())

print("Area of rectangle 2:", area2.area())
print("Perimeter of rectangle 2:", perimeter2.perimeter())
print("Is rectangle 2 a square?", is_square2.is_square())
    
    
    
