#class to calculate area of a trapezium
class Trapezium:
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h

    def area(self):
        return 0.5 * (self.a + self.b) * self.h
# Example usage
a=float(input("Enter the length of the first parallel side (a): "))
b=float(input("Enter the length of the second parallel side (b): "))
h=float(input("Enter the height (h): "))
trapezium = Trapezium(a, b, h)
print("The area of the trapezium is:", trapezium.area())
