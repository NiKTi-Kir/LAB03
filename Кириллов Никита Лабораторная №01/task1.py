#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re

DELIMITER = r'[,\s;]+'
PROMPT = "Введите последовательность чисел (через ',' или ';'):\n"


def parse_numbers(text):
    """
    Args:
        text (str): Строка с числами, разделёнными запятыми, точками с запятой
            или пробелами.

    Returns:
        list[float]: Список чисел.

    Raises:
        ValueError: Если строка пуста или содержит нечисловые элементы.
    """
    if not text or not text.strip():
        raise ValueError("Ввод не может быть пустым")

    parts = re.split(DELIMITER, text.strip())
    parts = [p for p in parts if p]

    if len(parts) == 0:
        raise ValueError("Не найдено ни одного числа")

    numbers = []
    for part in parts:
        try:
            numbers.append(float(part))
        except ValueError:
            raise ValueError(f"'{part}' не является числом")
    return numbers


def all_unique(numbers):
    """
    Args:
        numbers (list[float]): Список чисел.

    Returns:
        bool: True, если все числа различны; False, если есть повторы.
    """
    return len(set(numbers)) == len(numbers)


if __name__ == "__main__":

    try:
        text = input(PROMPT)
        numbers = parse_numbers(text)
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
    else:
        if all_unique(numbers):
            print("Последовательность чисел не содержит повторов")
        else:
            print("Последовательность чисел содержит повторы"
                  
