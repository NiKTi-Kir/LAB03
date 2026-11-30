#!/usr/bin/env python3
# -*- coding: utf-8 -*-

PROMPT_NUMBERS = "Введите числа через пробел: "
MSG_SKIPPED = "Пропущено (не целое число): {item!r}"
OUTPUT_FORMAT = "{n:>6} — {result}"
OUTPUT_WIDTH = 6


def classify_number(n):
    """
    Классифицирует целое число.

    Args:
        n (int): Целое число для классификации.

    Returns:
        str: "positive even", "positive odd", "negative" или "zero".
    """
    if n == 0:
        return "zero"
    if n < 0:
        return "negative"
    if n % 2 == 0:
        return "positive even"
    return "positive odd"


def read_numbers():
    """
    Запрашивает у пользователя числа и возвращает список целых чисел.

    Нечисловые значения пропускаются с предупреждением.

    Returns:
        list[int]: Список целых чисел, введённых пользователем.
    """
    raw = input(PROMPT_NUMBERS).split()
    numbers = []
    for item in raw:
        try:
            numbers.append(int(item))
        except ValueError:
            print(MSG_SKIPPED.format(item=item))
    return numbers


if __name__ == "__main__":

    numbers = read_numbers()
    for n in numbers:
        print(OUTPUT_FORMAT.format(n=n, result=classify_number(n)))
        
