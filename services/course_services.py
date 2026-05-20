from decorators.log_action import log_action


class CourseService:
    def __init__(self, database):
        self.database = database

    @log_action
    def create_course(self, course, teacher_id=None):
        cursor = self.database.execute(
            "INSERT INTO courses (title, teacher_id) VALUES (?, ?)",
            (course.title, teacher_id),
        )
        return cursor.lastrowid

    @log_action
    def enroll_student(self, student_id, course_id):
        self.database.execute(
            "INSERT OR IGNORE INTO enrollments (student_id, course_id) VALUES (?, ?)",
            (student_id, course_id),
        )

    def get_courses(self):
        return self.database.fetchall(
            """
            SELECT courses.id, courses.title, teachers.name AS teacher_name
            FROM courses
            LEFT JOIN teachers ON teachers.id = courses.teacher_id
            ORDER BY courses.id
            """
        )