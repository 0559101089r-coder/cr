from decorators.log_action import log_action
from modules.person import Person
from modules.teacher import Teacher


class TeacherService:
    def __init__(self, database):
        self.database = database

    @log_action
    def add_teacher(self, teacher):
        if not Person.validate_email(teacher.email):
            raise ValueError("Некорректный email преподавателя.")

        cursor = self.database.execute(
            "INSERT INTO teachers (name, email, subject) VALUES (?, ?, ?)",
            (teacher.name, teacher.email, teacher.subject),
        )
        return cursor.lastrowid

    def get_teachers(self):
        rows = self.database.fetchall("SELECT id, name, email, subject FROM teachers ORDER BY id")
        return rows

    def get_teacher_objects(self):
        rows = self.database.fetchall("SELECT name, email, subject FROM teachers ORDER BY name")
        return [Teacher(row["name"], row["email"], row["subject"] or "") for row in rows]