class Phone:
    def __init__(self,battery):
        self.battery = battery
    def check_battery(self):
        if self.battery < 20:
            print(f"Внимание Низкий заряд: {self.battery}")
phone = Phone(15)
phone.check_battery()
