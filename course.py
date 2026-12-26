class Course:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def info(self):
        return f"{self.code} ({self.title})"
