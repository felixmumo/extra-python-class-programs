class Student:
    def __init__(self, name="Kasina", age=20):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Example usage of declared class
#object creation
student1 = Student()
student1.display_info()

