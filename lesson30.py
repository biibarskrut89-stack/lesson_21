class Post:
    def __init__(self, author, text):
        self.author = author
        self.text = text
        self.likes = 0
        self.comments = []

    def like(self):
        self.likes += 1

    def unlike(self):
        if self.likes > 0:
            self.likes -= 1

    def add_comment(self, comment_text):
        self.comments.append(comment_text)

    def show_info(self):
        print("Автор:", self.author)
        print("Текст поста:", self.text)
        print("Лайков:", self.likes)
        print("Комментарии:")
        for c in self.comments:
            print("-" + c)

p = Post("Алиса", "Всем привет!")
p.like()
p.add_comment("Круто")
p.add_comment("Супер")
p.show_info()
