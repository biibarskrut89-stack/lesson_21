# Версия из test-branch
class PhoneBook:
    def __init__(self):
        self.kontakty = {}

    def dobavit(self):
        imya = input("имя: ")
        nomer = input("номер телефона: ")
        self.kontakty[imya] = nomer
        print(f"Контакт '{imya}' добавлен.")

    def pokazat_vse(self):
        if len(self.kontakty) == 0:
            print("список пока пустой")
        else:
            print("Список контактов:")
            for k in self.kontakty:
                print(f"{k}: {self.kontakty[k]}")

    def naiti(self):
        imya = input("Имя для поиска: ")
        if imya in self.kontakty:
            print(f"Контакт '{imya}': {self.kontakty[imya]}")
        else:
            print(f"Контакт '{imya}' не найден")

    def izmenit(self):
        imya = input("Имя контакта для изменения: ")
        if imya in self.kontakty:
            noviy_nomer = input("Новый номер телефона: ")
            self.kontakty[imya] = noviy_nomer
            print(f"Контакт '{imya}' изменен на номер {noviy_nomer}")
        else:
            print(f"Контакт '{imya}' не найден")

    def udalit(self):
        imya = input("имя для удалени: ")
        if imya in self.kontakty:
            del self.kontakty[imya]
            print(f"Контакт '{imya}' удален")
        else:
            print(f"Контакт '{imya}' не найден")


kniga = PhoneBook()

while True:
    print("\n1 - добавить контакт")
    print("2 - посмотреть все")
    print("3 - найти контакт")
    print("4 - изменить номер")
    print("5 - удалить")
    print("6 - выход")

    vibor = input("выбери действие: ")

    if vibor == "1":
        kniga.dobavit()
    elif vibor == "2":
        kniga.pokazat_vse()
    elif vibor == "3":
        kniga.naiti()
    elif vibor == "4":
        kniga.izmenit()
    elif vibor == "5":
        kniga.udalit()
    elif vibor == "6":
        print("пока")
        break
    else:
        print("не понял введи цифруу от 1 до 6")
print("Тестовая ветка")