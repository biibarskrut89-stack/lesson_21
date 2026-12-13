class Player:
    def __init__(self,name):
        self.name = name
    def jump(self):
        print(f"Игрок {self.name} прыгает!")
player = Player("dragonx")
player.jump()
