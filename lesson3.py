# Открываем файл для записи
f = open("todo.txt", "w")

task = input('Добавь задачу (или "стоп" для выхода): ')

while task != "стоп":
    f.write(task + "\n")
    task = input("Добавь задачу: ")

f.close()

print()
print("Ваш список дел:")

# Открываем файл для чтения
f = open("todo.txt", "r")

for line in f:
    # убираем перенос строки в конце, чтобы не было пустых строк
    line = line.replace("\n", "")
    print(line)

f.close()
