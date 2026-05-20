from modules.person import Person

class Student(Person):
    def __init__(self, name, email, course="", password="12345"):
        super().__init__(name, email, password)
        self.course = course

    def get_info(self):
        return f"Студент: {self.name}, Email: {self.email}, Направление: {self.course}"
    
    @classmethod
    def from_string(cls, data):
        name, email, course = [part.strip() for part in data.split(",", maxsplit=2)]
        return cls(name, email, course)