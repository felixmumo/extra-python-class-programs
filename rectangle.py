#rectangle area calculation class
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height 
# Example usage
rect = Rectangle(5, 3)
print("Area of the rectangle:", rect.area())
#capture user input for width and height
width = float(input("Enter the width of the rectangle: "))
height = float(input("Enter the height of the rectangle: "))
# Create a Rectangle object with user input
user_rect = Rectangle(width, height)
print("Area of the rectangle with user input:", user_rect.area())
print(f"The area of the rectangle with width {width} and height {height} is: {user_rect.area()}")

