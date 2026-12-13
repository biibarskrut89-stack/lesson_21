class Backpack:
    def __init__(self, max_items):
        self.max_items = max_items
        self.items = []

    def add_item(self, item):
        if len(self.items) >= self.max_items:
            print("Рюкзак переполнен!")
        else:
            self.items.append(item)
            print("В рюкзак добавлен:", item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print("Такой вещи нет")

    def has_item(self, item):
        if item in self.items:
            return True
        else:
            return False

b = Backpack(2)
b.add_item("Меч")
b.add_item("Зелье")
b.add_item("Щит")
print(b.has_item("Меч"))
b.remove_item("Зелье")
