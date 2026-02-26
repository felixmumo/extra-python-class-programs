class Dog:
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed
    def bark(self):
        return "Woof!"
# Example usage
dog = Dog("Buddy", 3, "Golden Retriever")
print("Name:", dog.name)
print("Age:", dog.age)
print("Breed:", dog.breed)
print("Dog says:", dog.bark())
