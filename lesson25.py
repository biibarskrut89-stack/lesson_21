class Transport:
    def __init__(self, mileage=0):
        self._mileage = mileage

    def get_mileage(self):
        return self._mileage

class Car(Transport):
    def drive(self, km):
        self._mileage += km
        print(f"машина проехала {km} км. Текущий пробег: {self._mileage}")

class Bike(Transport):
    def ride(self, km):
        self._mileage += km
        print(f"Велосипед проехалл {km} км. Текуший пробег: {self._mileage}")

car = Car()
car.drive(100)
