class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def _get_avg_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self._get_avg_grade()
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        finished_courses_str = ", ".join(self.finished_courses)

        res = (f'Имя: {self.name}\n'
               f'Фамилия: {self.surname}\n'
               f'Средняя оценка за домашние задания: {avg_grade:.1f}\n'
               f'Курсы в процессе изучения: {courses_in_progress_str}\n'
               f'Завершенные курсы: {finished_courses_str}')
        return res

    def __lt__(self, other):
        if not isinstance(other, Student):
            print('Ошибка: Сравнивать можно только студентов со студентами')
            return
        return self._get_avg_grade() < other._get_avg_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        # Задание №2: У лекторов есть оценки (grades)
        self.grades = {}

    def _get_avg_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self._get_avg_grade()
        res = (f'Имя: {self.name}\n'
               f'Фамилия: {self.surname}\n'
               f'Средняя оценка за лекции: {avg_grade:.1f}')
        return res

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            print('Ошибка: Сравнивать можно только лекторов с лекторами')
            return
        return self._get_avg_grade() < other._get_avg_grade()

class Reviewer(Mentor):
    # Задание №2: Ревьюеры выставляют оценки студентам
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        res = (f'Имя: {self.name}\n'
               f'Фамилия: {self.surname}')
        return res

def avg_grade_students_by_course(students, course_name):
    total_sum = 0
    count = 0
    for student in students:
        if isinstance(student, Student) and course_name in student.grades:
            total_sum += sum(student.grades[course_name])
            count += len(student.grades[course_name])

    if count == 0:
        return 0
    return total_sum / count


def avg_grade_lecturers_by_course(lecturers, course_name):
    total_sum = 0
    count = 0
    for lecturer in lecturers:
        if isinstance(lecturer, Lecturer) and course_name in lecturer.grades:
            total_sum += sum(lecturer.grades[course_name])
            count += len(lecturer.grades[course_name])

    if count == 0:
        return 0
    return total_sum / count

if __name__ == '__main__':
    student_1 = Student('Ruoy', 'Eman', 'm')
    student_1.courses_in_progress += ['Python', 'Git']
    student_1.finished_courses += ['Введение в программирование']

    student_2 = Student('Anna', 'Smith', 'f')
    student_2.courses_in_progress += ['Python']

    reviewer_1 = Reviewer('Some', 'Buddy')
    reviewer_1.courses_attached += ['Python']

    reviewer_2 = Reviewer('Steve', 'Jobs')
    reviewer_2.courses_attached += ['Git']

    lecturer_1 = Lecturer('Bill', 'Gates')
    lecturer_1.courses_attached += ['Python']

    lecturer_2 = Lecturer('Elon', 'Musk')
    lecturer_2.courses_attached += ['Git']

    reviewer_1.rate_hw(student_1, 'Python', 10)
    reviewer_1.rate_hw(student_1, 'Python', 9)
    reviewer_1.rate_hw(student_2, 'Python', 8)

    reviewer_2.rate_hw(student_1, 'Git', 10)

    student_1.rate_lecture(lecturer_1, 'Python', 9)
    student_1.rate_lecture(lecturer_1, 'Python', 10)
    student_2.rate_lecture(lecturer_1, 'Python', 8)

    student_1.rate_lecture(lecturer_2, 'Git', 7)

    print("--- Информация о Ревьюере ---")
    print(reviewer_1)
    print()

    print("--- Информация о Лекторе ---")
    print(lecturer_1)
    print()

    print("--- Информация о Студенте ---")
    print(student_1)
    print()

    print("--- Сравнение ---")
    print(f'Студент 1 учится лучше Студента 2? {student_1 > student_2}')
    print(f'Лектор 1 лучше Лектора 2? {lecturer_1 > lecturer_2}')
    print()

    print("--- Средние оценки по курсам ---")
    avg_s = avg_grade_students_by_course([student_1, student_2], 'Python')
    print(f"Средняя оценка студентов по Python: {avg_s:.1f}")

    avg_l = avg_grade_lecturers_by_course([lecturer_1, lecturer_2], 'Python')
    print(f"Средняя оценка лекторов по Python: {avg_l:.1f}")