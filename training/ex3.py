from student import Student
from course_group import CourseGroup

main_student = Student("Иван", "Иванов", 20, "Python-разработчик")
classmates = [
    Student("Мария", "Петрова", 21, "Python-разработчик"),
    Student("Алексей", "Сидоров", 19, "Python-разработчик"),
]

group = CourseGroup(main_student, classmates)

classmates_str = ", ".join(
    f"{s.first_name} {s.last_name}" for s in group.classmates
)
print(
    f"{group.student.first_name} {group.student.last_name}, "
    f"{group.student.age} лет, учится на курсе {group.student.course} "
    f"вместе с: {classmates_str}"
)
