names = set(input("Введите имена: ").split())
name = input("Кого ищем? ")

if name in names:
    print(name, "есть в списке!")
else:
    print(name, "нет в списке.")