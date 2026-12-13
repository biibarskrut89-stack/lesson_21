class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        print(f"Привет! Меня зовут {self.name}, мне {self.age} года.")
lion = Pet("гена", 5)
lion .greet()
