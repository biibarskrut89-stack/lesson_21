expected = set(input("Ожидались: ").split())
came = set(input("Пришли: ").split())

not_came = expected - came
print("Не пришли:", not_came)
