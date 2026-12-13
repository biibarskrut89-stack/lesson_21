# 6
raw_names = [" proGamer", "Alex", " MariA ", " kate "]
clean_names = []

for name in raw_names:
    clean_names.append(name.strip())
print(clean_names)

# 7
fps_log = [60, 144, 28, 120, 45, 90, 12, 60]
good_fps = []

for fps in fps_log:
    if fps >= 60:
        good_fps.append(fps)
print(good_fps)

#8
passwords = ["12345", "qwerty2026", "admin", "super_secret"]
result = []

for p in passwords:
    if len(p) >= 8:
        result.append("Надежный")
    else:
        result.append("Слабый")
print(result)
# Задача №9
catalog = {"Клавиатура": 4500, "Мышь": 1800, "Монитор": 22000, "Коврик": 600}
new_catalog = {}

for item in catalog:
    if catalog[item] > 1000:
        new_catalog[item] = catalog[item] * 0.8
print(new_catalog)
#   10
words = ["код", "переменная", "цикл", "функция", "баг"]
long_words = []

for w in words:
    if len(w) > 4:
        long_words.append(w.upper())
print(long_words)
