from decorators.admin_required import admin_required
from decorators.log_action import log_action
from modules.person import Person
from modules.student import Student


class StudentService:
    def __init__(self, database, current_user=None):
        self.database = database
        self.current_user = current_user

    @log_action
    def add_student(self, student):
        if not Person.validate_email(student.email):
            raise ValueError("Некорректный email студента.")

        cursor = self.database.execute(
            "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
            (student.name, student.email, student.course),
        )
        return cursor.lastrowid

    def get_students(self):
        rows = self.database.fetchall("SELECT id, name, email, course FROM students ORDER BY id")
        return rows

    def get_student_objects(self):
        rows = self.database.fetchall("SELECT name, email, course FROM students ORDER BY name")
        return [Student(row["name"], row["email"], row["course"] or "") for row in rows]

    @admin_required
    @log_action
    def delete_student(self, student_id):
        self.database.execute("DELETE FROM enrollments WHERE student_id = ?", (student_id,))
        self.database.execute("DELETE FROM students WHERE id = ?", (student_id,))