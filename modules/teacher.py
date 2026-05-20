from modules.person import Person
from utils import LoggerMixin, NotificationMixin

class Teacher(Person, LoggerMixin, NotificationMixin):
    def __init__(self, name, email, subject, password="12345"):
        super().__init__(name, email, password)
        self.subject = subject

    def get_info(self):
        return f"Преподаватель: {self.name}, Email: {self.email}, Предмет: {self.subject}"