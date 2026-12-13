import random

# главный класс игрока
class Player:
    def __init__(self, nickname, hp):
        self.nickname = nickname
        self.__hp = hp  # прячем здоровье 

    def get_hp(self):
        return self.__hp

    def change_hp(self, amount):
        self.__hp += amount
        if self.__hp < 0:
            self.__hp = 0
        if self.__hp > 100:
            self.__hp = 100

    def info(self):
        print(f"Игрок: {self.nickname} | Здоровье: {self.__hp}")


# настледование от Player
class Sniper(Player):
    def __init__(self, nickname, hp, ammo):
        super().__init__(nickname, hp)
        self.ammo = ammo

    def shoot(self, enemy):
        if self.ammo > 0:
            self.ammo -= 1
            damage = 25
            
            # фишка: шанс на хедшот
            if random.randint(1, 2) == 1:
                damage = 50
                print(f"хедшот! {self.nickname} попал в голову {enemy.nickname}!")
            else:
                print(f"{self.nickname} выстрелил в {enemy.nickname}.")
            
            enemy.change_hp(-damage)
            print(f"У {enemy.nickname} осталось {enemy.get_hp()} HP.")
        else:
            print(f"У {self.nickname} кончилис патроны!")

# наследование от player
class Medic(Player):
    def __init__(self, nickname, hp, medkits):
        super().__init__(nickname, hp)
        self.medkits = medkits

    def heal(self, teammate):
        if self.medkits > 0:
            self.medkits -= 1
            teammate.change_hp(30)
            print(f"{self.nickname} кинул аптечку для {teammate.nickname}! Здоровье +30.")
            print(f"Теперь у {teammate.nickname} {teammate.get_hp()} HP.")
        else:
            print(f"У {self.nickname} больше нет аптечек.")

print("МАТЧ НАЧАЛСЯ")
sniper1 = Sniper("Донк", 100, 3)
medic1 = Medic("медик", 80, 2)
enemy1 = Sniper("спецназ", 100, 3)

sniper1.info()
medic1.info()
enemy1.info()
print("-" * 25)

enemy1.shoot(sniper1)
print("-" * 25)
medic1.heal(sniper1)
print("-" * 25)
sniper1.shoot(enemy1)
print("-" * 25)

print("ИТОГИ РАУНДА")
sniper1.info()
enemy1.info()
