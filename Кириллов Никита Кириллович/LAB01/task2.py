#!/usr/bin/env python3
# -*- coding: utf-8 -*-

COURSES = (
    "Математический анализ",
    "Программирование",
    "Дискретная математика",
    "Линейная алгебра",
    "Физика",
)
MIN_GRADE = 3
MAX_GRADE = 5
MIN_STUDENTS = 1
PROMPT_STUDENTS = "Введите количество студентов: "
PROMPT_NAME = "Введите имя студента №{num}: "
PROMPT_GRADE = "  {course}: "
RESULT_SEPARATOR = "\n===== Результаты ====="


def get_valid_grade(prompt):
    """Запрашивает оценку и проверяет, что это целое число от MIN_GRADE до MAX_GRADE.

    Args:
        prompt (str): Текст приглашения ввода.

    Returns:
        int: Валидная оценка в диапазоне [MIN_GRADE; MAX_GRADE].
    """
    while True:
        raw = input(prompt).strip()
        try:
            grade = int(raw)
        except ValueError:
            print(f"Ошибка: введите целое число от {MIN_GRADE} до {MAX_GRADE}.")
            continue
        if MIN_GRADE <= grade <= MAX_GRADE:
            return grade
        print(f"Ошибка: оценка должна быть в диапазоне от {MIN_GRADE} до {MAX_GRADE} включительно.")


if __name__ == "__main__":

    students_count = 0
    while True:
        raw = input(PROMPT_STUDENTS).strip()
        try:
            students_count = int(raw)
            if students_count >= MIN_STUDENTS:
                break
        except ValueError:
            pass
        print("Ошибка: введите положительное целое число.")

    all_grades = []

    for i in range(students_count):
        name = input(PROMPT_NAME.format(num=i + 1)).strip()
        print(f"Оценки студента {name} по курсам:")
        for course in COURSES:
            grade = get_valid_grade(PROMPT_GRADE.format(course=course))
            all_grades.append(grade)

    average = sum(all_grades) / len(all_grades)

    print(RESULT_SEPARATOR)
    print(f"Количество оценок: {len(all_grades)}")
    print(f"Средний балл по всем студентам: {average:.2f}")
    print(f"Минимальная оценка: {min(all_grades)}")
    print(f"Максимальная оценка: {max(all_grades)}")
    
