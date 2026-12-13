# Задача 1
class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print("Это животное:", self.name)


class Cat(Animal):
    def info(self):
        print("Это кот по кличке", self.name)

    def meow(self):
        print(self.name, "говорит: Мяу!")


class Dog(Animal):
    def info(self):
        print("Это собака по кличке", self.name)

    def bark(self):
        print(self.name, "говорит: Гав!")


cat = Cat("Том")
cat.info()
cat.meow()

dog = Dog("Бобик")
dog.info()
dog.bark()

print("---")


# Задача 2
class Transport:
    def __init__(self):
        self.__mileage = 0

    def add_mileage(self, km):
        self.__mileage += km

    def get_mileage(self):
        return self.__mileage


class Car(Transport):
    def drive(self, km):
        self.add_mileage(km)
        print("Машина проехала", km, "км. Текущий пробег:", self.get_mileage())


class Bike(Transport):
    def ride(self, km):
        self.add_mileage(km)
        print("Велосипед проехал", km, "км. Текущий пробег:", self.get_mileage())


car = Car()
car.drive(100)

bike = Bike()
bike.ride(15)

print("---")


# Задача 3
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Пополнение на", amount, ". Новый баланс:", self.__balance)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Снятие", amount, ". Новый баланс:", self.__balance)
        else:
            print("Недостаточно денег")

    def get_balance(self):
        return self.__balance


acc = BankAccount(2000)
acc.deposit(2000)
# print(acc.__balance)  # Если убрать решетку, будет ошибка AttributeError, напрямую нельзя

print("---")


# Задача 4
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class DiscountedProduct(Product):
    def __init__(self, name, price, discount):
        super().__init__(name, price)
        self.discount = discount

    def show_discount(self):
        print(f"Товар: {self.name}, Цена: {self.price}, Скидка: {self.discount}")


item = DiscountedProduct("Наушники", 2000, 400)
item.show_discount()

print("---")


# Задача 5
class Player:
    def __init__(self, hp=100):
        self._hp = hp

    def change_hp(self, value):
        self._hp += value
        if self._hp < 0:
            self._hp = 0

    def get_hp(self):
        return self._hp


class Mage(Player):
    def cast_spell(self):
        print("Маг использует заклинание!")
        self.change_hp(-10)
        print("Текущее HP:", self.get_hp())


class Warrior(Player):
    def slash(self):
        print("Воин наносит удар мечом!")
        self.change_hp(-5)
        print("Текущее HP:", self.get_hp())


mage = Mage()
mage.cast_spell()

warrior = Warrior()
warrior.slash()
