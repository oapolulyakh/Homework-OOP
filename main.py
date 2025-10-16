from itertools import chain
class Student:
    def __init__(self, name, surname, gender):
        self.avg_grades = None
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        is_valid = (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 0 <= grade <= 10
        )
        if not is_valid:
            return "Ошибка"
        lecturer.grades.setdefault(course, []).append(grade)
        lecturer.avg_grades = None
        return None

    def avg(self):
        if self.avg_grades is not None:
            return self.avg_grades
        total = count = 0
        for grades in self.grades. values():
            total += sum(grades)
            count += len(grades)
        self.avg_grades = total/count if count else 0.0
        return self.avg_grades

    def __str__(self):
        return (f"Имя: {self.name}"
                f"\nФамилия: {self.surname}"
                f"\nСредняя оценка за домашние задания: {self.avg():.2f}"
                f"\nКурсы в процессе изучения: {', '.join(self.courses_in_progress)}"
                f"\nЗавершенные курсы:{', '.join(self.finished_courses)}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg() < other.avg()
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg()<= other.avg()
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg() == other.avg()
    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg() != other.avg()
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg() > other.avg()
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.avg() >= other.avg()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return (f"Имя: {self.name}"
                f"\nФамилия: {self.surname}")


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.avg_grades = None
        self.grades = {}

    def avg(self):
        if self.avg_grades is not None:
            return self.avg_grades
        total = count = 0
        for grades in self.grades. values():
            total += sum(grades)
            count += len(grades)
        self.avg_grades = total/count if count else 0.0
        return self.avg_grades

    def __str__(self):
        return (f"Имя: {self.name}"
                f"\nФамилия: {self.surname}"
                f"\nСредняя оценка за лекции: {self.avg():.2f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg() < other.avg()
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg() <= other.avg()
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg()== other.avg()
    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg() != other.avg()
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg() > other.avg()
    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.avg() >= other.avg()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress
                and 0 <= grade <= 10):
            student.grades.setdefault(course, []).append(grade)
            student.avg_grades = None
            return None
        else:
            return 'Ошибка'

def avg_grade_course_student(students, course):
    total = count = 0
    for student in students:
        grades = student.grades.get(course, [])
        total += sum(grades)
        count += len(grades)
    return round(total/count, 2) if count else 0.0

def avg_grade_course_lecturer(lecturers, course):
    total = count = 0
    for lecturer in lecturers:
        grades = lecturer.grades.get(course, [])
        total += sum(grades)
        count += len(grades)
    return round(total/count, 2) if count else 0.0

lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Петр', 'Иванов')
reviewer_1 = Reviewer('Пётр', 'Петров')
reviewer_2 = Reviewer('Василий', 'Петров')
student_1 = Student('Алёхина', 'Ольга', 'Ж')
student_2 = Student('Ольга', 'Алёхина', 'Ж')
student_1.courses_in_progress += ['Python', 'Java', 'Git']
student_2.courses_in_progress += ['Python', 'Java', 'Go']
lecturer_1.courses_attached += ['Python', 'C++']
lecturer_2.courses_attached += ['Python', 'C++', 'Git']
reviewer_1.courses_attached += ['Python', 'C++']
reviewer_2.courses_attached += ['Python', 'C++', 'Go', 'Git']

reviewer_1.rate_hw(student_1, 'Python',9)
reviewer_1.rate_hw(student_1, 'Python',8)
reviewer_1.rate_hw(student_1, 'Python',10)
reviewer_1.rate_hw(student_1, 'Python',7)
reviewer_1.rate_hw(student_1, 'Python',9)

reviewer_2.rate_hw(student_1, 'Python',7)
reviewer_2.rate_hw(student_1, 'Python',10)
reviewer_2.rate_hw(student_1, 'Python',10)
reviewer_2.rate_hw(student_1, 'Python',7)
reviewer_2.rate_hw(student_1, 'Python',9)

reviewer_2.rate_hw(student_2, 'Python',7)
reviewer_2.rate_hw(student_2, 'Python',10)
reviewer_2.rate_hw(student_1, 'Git',10)
reviewer_2.rate_hw(student_2, 'Python',7)
reviewer_2.rate_hw(student_1, 'Git',9)

student_1.rate_lecture(lecturer_1, 'Python', 5)
student_2.rate_lecture(lecturer_1, 'Python', 8)
student_1.rate_lecture(lecturer_2, 'Python', 9)
student_2.rate_lecture(lecturer_2, 'Git', 9)
student_1.rate_lecture(lecturer_2, 'Python', 7)

print(student_1, '\n')
print(student_2, '\n')
print(lecturer_1, '\n')
print(lecturer_2, '\n')
print(reviewer_1, '\n')
print(reviewer_2, '\n')

print(f"{student_1.avg()=} > {student_2.avg()=}, {student_1 > student_2}")
print(f"{student_1.avg()=} < {student_2.avg()=}, {student_1 < student_2}")
print(f"{lecturer_1.avg()=} > {lecturer_2.avg()=}, {lecturer_1>lecturer_2}")
print(f"{lecturer_1.avg()=} <= {lecturer_2.avg()=}, {lecturer_1<=lecturer_2}")


list_student = [student_1, student_2]
list_lecturer = [lecturer_1, lecturer_2]
course_name = 'Python'

print(f"Средняя оценка домашних работ за курс {course_name} - {avg_grade_course_student(list_student, course_name)}")
print(f"Средняя оценка лекций на курсе {course_name} - {avg_grade_course_lecturer(list_lecturer, course_name)}")



