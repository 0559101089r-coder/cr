from abc import ABC, abstractmethod

class User(ABC):
    @abstractmethod
    def login(self, password):
        pass


class Person(User):
    def __init__(self, name, email, password="12345"):
        self.name = name
        self.email = email
        self._balance = 0
        self.__password = password

    def login(self, password):
        if password == self.__password:
            print(f"{self.name} успешно вошел в систему.")
            return True
        else:
            print("Неверный пароль.")
            return False
        
    def get_info(self):
        return f"Имя: {self.name}, Email: {self.email}, Баланс: {self._balance}"
    
    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        return False
    
    @classmethod
    def from_string(cls, data):
        name, email = [part.strip() for part in data.split(",", maxsplit=1)]
        return cls(name, email)

    def __str__(self):
        return self.get_info()

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, email={self.email!r})"

    def __eq__(self, other):
        return isinstance(other, Person) and self.email == other.email
