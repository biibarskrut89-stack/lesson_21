class Animal:
    def __init__(self, vid, name, age):
        self.vid = vid
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.vid} {self.name}, {self.age} года"

cat = Animal("кот", "черемша", 4)
print(cat)
