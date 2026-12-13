# Работа с файлами: задачи 1-4

# Подготовка: создаём файлы, которые нужны для чтения
with open('myfile.txt', 'w', encoding='utf-8') as file:
    file.write("Hello!\nЭто мой первый файл.\n")

with open('source.txt', 'w', encoding='utf-8') as file:
    file.write("Это исходный файл.\nЕго нужно скопировать.\n")


# Задача 1. Чтение файла
print("--- Задача 1 ---")
with open('myfile.txt', 'r', encoding='utf-8') as file:
    print(file.read())


# Задача 2. Запись в файл
print("--- Задача 2 ---")
line1 = input("Введите строку 1: ")
line2 = input("Введите строку 2: ")
line3 = input("Введите строку 3: ")

with open('output.txt', 'w', encoding='utf-8') as file:
    file.write(line1 + "\n")
    file.write(line2 + "\n")
    file.write(line3 + "\n")


# Задача 3. Список дел
print("--- Задача 3 ---")
with open('todo.txt', 'w', encoding='utf-8') as file:
    while True:
        task = input('Добавь задачу (или "стоп"): ')
        if task == "стоп":
            break
        file.write(task + "\n")

print("\nВаш список дел:")
with open('todo.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(line.strip())


# Задача 4. Копирование файла
print("--- Задача 4 ---")
with open('source.txt', 'r', encoding='utf-8') as source:
    content = source.read()

with open('copy.txt', 'w', encoding='utf-8') as copy:
    copy.write(content)

print("Файл скопирован в copy.txt")