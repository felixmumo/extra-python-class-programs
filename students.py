class Students:
    def __init__(self, name):
        self.name = name
    def greet(self):
        return f"Hello, my name is {self.name}!"
# Example usage
student_name = input("Enter the student's name: ")
student = Students(student_name)
print(student.greet())
