favorite = set(input("Любимые: ").split())
in_school = set(input("В школе: ").split())

common = favorite & in_school
print("Совпадают:", common)