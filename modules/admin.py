from modules.person import Person

class Admin(Person):
    is_admin = True

    def get_info(self):
        return f"Администратор: {self.name}, Email: {self.email}"
    
    def login(self, password):
        if password == self._Person__password:
            print(f"{self.name} успешно вошел в систему.")
            return True
        else:
            print("Неверный пароль.")
            return False
        
       