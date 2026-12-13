def create_hero(name, role, hp=100):
    return {"имя": name, "класс": role, "здоровье": hp}


print(create_hero("Леголас", "Лучник", 80))
print(create_hero("Гимли", "Воин"))