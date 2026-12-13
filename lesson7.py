numbers = input("Введите числа: ").split()
numbers = [int(x) for x in numbers]
unique_numbers = set(numbers)
print("Уникальные числа:", unique_numbers)