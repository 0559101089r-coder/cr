from databasa.db import Database
from modules.course import Course
from modules.student import Student
from modules.teacher import Teacher
from services.admin_services import AdminService
from services.course_services import CourseService
from services.student_services import StudentService
from services.teacher_services import TeacherService
from utils import print_menu


def main():
    database = Database("school.db")
    database.create_table()

    admin_service = AdminService()
    current_admin = admin_service.get_current_admin_info()

    student_service = StudentService(database, current_admin)
    teacher_service = TeacherService(database)
    course_service = CourseService(database)

    print("Вход администратора:", "успешно" if admin_service.login("admin") else "ошибка")

    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()

        try:
            if choice == "1":
                student = Student(
                    input("Имя студента: "),
                    input("Email: "),
                    input("Направление: "),
                )
                student_id = student_service.add_student(student)
                print(f"Студент добавлен с ID {student_id}")

            elif choice == "2":
                teacher = Teacher(
                    input("Имя преподавателя: "),
                    input("Email: "),
                    input("Предмет: "),
                )
                teacher_id = teacher_service.add_teacher(teacher)
                print(f"Преподаватель добавлен с ID {teacher_id}")

            elif choice == "3":
                course = Course(input("Название курса: "))
                teacher_id_text = input("ID преподавателя или пусто: ").strip()
                teacher_id = int(teacher_id_text) if teacher_id_text else None
                course_id = course_service.create_course(course, teacher_id)
                print(f"Курс создан с ID {course_id}")

            elif choice == "4":
                student_id = int(input("ID студента: "))
                course_id = int(input("ID курса: "))
                course_service.enroll_student(student_id, course_id)
                print("Студент записан на курс.")

            elif choice == "5":
                for row in student_service.get_students():
                    print(f'{row["id"]}. {row["name"]}, {row["email"]}, {row["course"]}')

            elif choice == "6":
                for row in teacher_service.get_teachers():
                    print(f'{row["id"]}. {row["name"]}, {row["email"]}, {row["subject"]}')

            elif choice == "7":
                for row in course_service.get_courses():
                    teacher = row["teacher_name"] or "не назначен"
                    print(f'{row["id"]}. {row["title"]} - {teacher}')

            elif choice == "8":
                student_service.delete_student(int(input("ID студента: ")))
                print("Студент удален.")

            elif choice == "0":
                database.close()
                print("До свидания!")
                break

            else:
                print("Неизвестная команда.")

        except Exception as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()