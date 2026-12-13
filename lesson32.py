class Car:
    def __init__(self, brand):
        self.brand = brand
        self.fuel = 50
        self.mileage = 0

    def drive(self, km):
        need = km / 10
        if self.fuel >= need:
            self.mileage += km
            self.fuel -= need
        else:
            print("Недостаточно топлива!")

    def refuel(self, liters):
        self.fuel += liters

c = Car("BMW")
c.drive(100)
print(c.mileage, c.fuel)
c.refuel(10)
print(c.fuel)
