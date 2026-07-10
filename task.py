class Task:
    def __init__(self, title, done=False):
        self.title = title
        self.done = done

    def mark_done(self):
        self.done = True

    def to_dict(self):
        return {
            "title": self.title,
            "done": self.done
        }

    @staticmethod
    def from_dict(data):
        return Task(data["title"], data["done"])

    def __str__(self):
        status = "已完成" if self.done else "未完成"
        return f"[{status}] {self.title}"