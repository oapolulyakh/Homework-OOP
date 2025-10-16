class Student:
    def __init__(self, name, surname, gender):
        self.avg_grades = None
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.all_grades = []

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
                return None
            else:
                lecturer.grades[course] = [grade]
                return None
        else:
            return "Ошибка"

    def avg(self):
        self.all_grades = sum(self.grades.values(),[])
        self.avg_grades = sum(self.all_grades)/len(self.all_grades)
        return self.avg_grades

    def __str__(self):
        return (f"Имя: {self.name}"
                f"\nФамилия: {self.surname}"
                f"\nСредняя оценка за домашние задания: {self.avg()}"
                f"\nКурсы в процессе изучения: {', '.join(self.courses_in_progress)}"
                f"\nЗавершенные курсы:{', '.join(self.finished_courses)}")
    def __lt__(self, other):
        return self.avg() < other.avg()
    def __le__(self, other):
        return self.avg() <= other.avg()
    def __eq__(self, other):
        return self.avg() == other.avg()
    def __ne__(self, other):
        return self.avg() != other.avg()
    def __gt__(self, other):
        return self.avg() > other.avg()
    def __ge__(self, other):
        return self.avg() >= other.avg()


class Mentor:
    def __init__(self, name, surname):
        self.all_grades = None
        self.avg_grades = None
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __lt__(self, other):
        return self.avg() < other.avg()
    def __le__(self, other):
        return self.avg() <= other.avg()
    def __eq__(self, other):
        return self.avg() == other.avg()
    def __ne__(self, other):
        return self.avg() != other.avg()
    def __gt__(self, other):
        return self.avg() > other.avg()
    def __ge__(self, other):
        return self.avg() >= other.avg()

    def __str__(self):
        return (f"Имя: {self.name}"
                f"\nФамилия: {self.surname}")

    def avg(self):
        pass


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.all_grades = None
        self.avg_grades = None
        self.grades = {}
    def avg(self):
        self.all_grades = sum(self.grades.values(),[])
        return sum(self.all_grades)/len(self.all_grades)

    def __str__(self):
        return (f"Имя: {self.name}"
                f"\nФамилия: {self.surname}"
                f"\nСредняя оценка за лекции: {self.avg()}")


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
                return None
            else:
                student.grades[course] = [grade]
                return None
        else:
            return 'Ошибка'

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

def avg_grade_course_student(lst_student, course):
    list_grade = []
    list_grade = sum([student.grades[course] for student in lst_student], [])
    return round(sum(list_grade)/len(list_grade),1)

def avg_grade_course_lecturer(lst_lecturer, course):
    list_grade = []
    list_grade = sum([lecturer.grades[course] for lecturer in lst_lecturer], [])
    return round(sum(list_grade)/len(list_grade),1)

list_student = [student_1, student_2]
list_lecturer = [lecturer_1, lecturer_2]
course_name = 'Python'

print(f"Средняя оценка домашних работ за курс {course_name} - {avg_grade_course_student(list_student, course_name)}")
print(f"Средняя оценка лекциц на курсе {course_name} - {avg_grade_course_lecturer(list_lecturer, course_name)}")



