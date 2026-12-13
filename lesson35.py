# Задача №5
class Groupchat:
    def __init__(self, members):
        self.members = members

    def __contains__(self, user):
        return user in self.members


chat = Groupchat(["Дастан", "Алиса", "Бек"])
print("Дастан" in chat)


# Задача №6
class Wallet:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("Нельзя складывать разные валюты")
        return Wallet(self.amount + other.amount, self.currency)

    def __str__(self):
        return f"{self.amount} {self.currency}"


w1 = Wallet(500, "KGS")
w2 = Wallet(300, "KGS")
print(w1 + w2)


# Задача №7
class Gradebook:
    def __init__(self):
        self.grades = {}

    def __setitem__(self, subject, grade):
        self.grades[subject] = grade

    def __getitem__(self, subject):
        return self.grades[subject]


grades = Gradebook()
grades["Math"] = 5
print(grades["Math"])


# Задача №8
class Car:
    def __init__(self, model, max_speed):
        self.model = model
        self.max_speed = max_speed

    def __eq__(self, other):
        return self.max_speed == other.max_speed

    def __gt__(self, other):
        return self.max_speed > other.max_speed


c1 = Car("Toyota", 200)
c2 = Car("BMW", 250)
print(c1 == c2)
print(c2 > c1)


# Задача №9
class Battery:
    def __init__(self, level):
        self.level = level

    def __sub__(self, value):
        new_level = self.level - value
        if new_level < 0:
            new_level = 0
        return Battery(new_level)

    def __str__(self):
        return str(self.level)


b = Battery(80)
print(b - 30)


# Задача №10
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __mul__(self, n):
        if n > 0:
            return Rectangle(self.width * n, self.height * n)

    def __str__(self):
        return f"Прямоугольник {self.width}x{self.height}"


rect = Rectangle(4, 5)
big_rect = rect * 3
print(big_rect)
