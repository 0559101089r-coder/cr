class Course:
    def __init__(self, title, teacher=None):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
            print(f"Студент {student.name} добавлен в курс {self.title}.")
        else:
            print(f"Студент {student.name} уже записан на курс {self.title}.")

    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)
            print(f"Студент {student.name} удален из курса {self.title}.")
        else:
            print(f"Студент {student.name} не найден в курсе {self.title}.")

    def __len__(self):
        return len(self.students)

    def __str__(self):
        teacher_name = self.teacher.name if self.teacher else "не назначен"
        student_names = [student.name for student in self.students]
        return f"Курс: {self.title}, Преподаватель: {teacher_name}, Студенты: {student_names}"

    def __repr__(self):
        return f"Course(title={self.title!r}, teacher={self.teacher!r}, students={self.students!r})"

    def __eq__(self, other):
        return (
            isinstance(other, Course)
            and self.title == other.title
            and self.teacher == other.teacher
            and self.students == other.students
        )
