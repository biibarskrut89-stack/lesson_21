class Fighter:
    def __init__(self,name,hp=100):
        self.name = name
        self.hp = hp
    def attack(self,target):
        target.hp -=10
        print(f"{self.name} атакует {target.name}! У {target.name} осталось {target.hp} HP.")
fighter1 = Fighter("Sam",100)
fighter2 = Fighter("Max",100)
fighter1.attack(fighter2)
