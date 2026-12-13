class Phone:
    def __init__(self, model):
        self.model = model
        self.battery = 100
        self.is_on = True

    def use(self, minutes):
        if self.is_on == False:
            print("Телефон выключен")
        else:
            self.battery -= minutes / 5
            if self.battery <= 0:
                self.battery = 0
                self.is_on = False

    def change(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100

    def turn_on(self):
        if self.battery > 0:
            self.is_on = True

phone = Phone("iPhone")
phone.use(500)
phone.use(10)
phone.change(50)
phone.turn_on()
print(phone.battery, phone.is_on)
