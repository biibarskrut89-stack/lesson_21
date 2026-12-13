class Post:
    def __init__(self,author,text):
        self.author = author
        self.text = text
        self.likes = 0
        self.comments = []
    def like(self):
        self.likes +=1
    def unlike(self):
        if self.likes > 0:
            self.likes -=1
    def add_comment(self,comment_text):
        self.comments.append(comment_text)
    def show_info(self):
        print(f"Автор: {self.author}")
        print(f"Текст поста: {self.text}")
        print(f"Лайков: {self.likes}")
        print("Комментарии:")
        for c in self.comments:
            print(f"- {c}")

post = Post("Ali","Всем привет")
post.like()
post.add_comment("топ")
post.add_comment("имба")
post.show_info()
