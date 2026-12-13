class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

m1 = Movie("Интерстеллар", 2014, 9.5)
m2 = Movie("Джентльмены", 2019, 8.6)

print(m1.title, "(" + str(m1.year) + ")", "- рейтинг", m1.rating)
print(m2.title, "(" + str(m2.year) + ")", "- рейтинг", m2.rating)
