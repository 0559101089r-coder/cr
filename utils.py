from datetime import datetime


def validate_email(email):
    return "@" in email and "." in email.split("@")[-1]


class NotificationMixin:
    def send_notification(self, message):
        return f"Уведомление для {self.name}: {message}"


class LoggerMixin:
    def log(self, action):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"[{time}] {self.name}: {action}"


def print_menu():
    print("\nAcademy Management System")
    print("1. Добавить студента")
    print("2. Добавить преподавателя")
    print("3. Создать курс")
    print("4. Записать студента на курс")
    print("5. Показать студентов")
    print("6. Показать преподавателей")
    print("7. Показать курсы")
    print("8. Удалить студента (только admin)")
    print("0. Выход")