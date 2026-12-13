class Hero:
    def __init__(self, name):
        self.name = name
        self.hp = 100

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} получил {damage} урона. Осталось HP: {self.hp}")

h = Hero("Рыцарь")
h.take_damage(30)
h.take_damage(80)
