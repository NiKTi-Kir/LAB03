#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random

COUNT_NUMBERS = 20
LOW_BOUND = -100
HIGH_BOUND = 100
DIVISOR_3 = 3
DIVISOR_9 = 9
ABS_THRESHOLD = 20
HEADER_SOURCE = "Исходный список ({count} чисел, [{low}; {high}]):\n  {numbers}\n"
HEADER_DIVISIBLE = "Делятся на 3, но не на 9"
HEADER_ABS = "|x| > 20"
HEADER_BOTH = "Оба условия одновременно"
OUTPUT_FORMAT = "{title}: {items}\n  длина: {length}"


def generate_numbers(count=COUNT_NUMBERS, low=LOW_BOUND, high=HIGH_BOUND):
    """
    Генерирует список случайных целых чисел.

    Args:
        count (int): Количество чисел для генерации.
        low (int): Нижняя граница диапазона (включительно).
        high (int): Верхняя граница диапазона (включительно).

    Returns:
        list[int]: Список случайных целых чисел.
    """
    return [random.randint(low, high) for _ in range(count)]


def filter_divisible_by_3_not_9(numbers):
    """
    Фильтрует числа, делящиеся на 3, но не делящиеся на 9.

    Args:
        numbers (list[int]): Исходный список целых чисел.

    Returns:
        list[int]: Отфильтрованный список чисел.
    """
    return [x for x in numbers if x % DIVISOR_3 == 0 and x % DIVISOR_9 != 0]


def filter_abs_greater_than_20(numbers):
    """
    Фильтрует числа с абсолютным значением больше ABS_THRESHOLD.

    Args:
        numbers (list[int]): Исходный список целых чисел.

    Returns:
        list[int]: Отфильтрованный список чисел.
    """
    return [x for x in numbers if abs(x) > ABS_THRESHOLD]


def filter_both_conditions(numbers):
    """
    Фильтрует числа, удовлетворяющие обоим условиям одновременно.

    Условия: делится на 3, но не на 9, и |x| > ABS_THRESHOLD.

    Args:
        numbers (list[int]): Исходный список целых чисел.

    Returns:
        list[int]: Отфильтрованный список чисел.
    """
    return [
        x for x in numbers
        if x % DIVISOR_3 == 0 and x % DIVISOR_9 != 0 and abs(x) > ABS_THRESHOLD
    ]


def print_result(title, items):
    """
    Выводит заголовок, список и его длину.

    Args:
        title (str): Заголовок для вывода.
        items (list[int]): Список для вывода.
    """
    print(OUTPUT_FORMAT.format(title=title, items=items, length=len(items)))


if __name__ == "__main__":

    numbers = generate_numbers()
    print(HEADER_SOURCE.format(count=COUNT_NUMBERS, low=LOW_BOUND, high=HIGH_BOUND, numbers=numbers))

    by_3_not_9 = filter_divisible_by_3_not_9(numbers)
    abs_gt_20 = filter_abs_greater_than_20(numbers)
    both = filter_both_conditions(numbers)

    print_result(HEADER_DIVISIBLE, by_3_not_9)
    print_result(HEADER_ABS, abs_gt_20)
    print_result(HEADER_BOTH, both)
    
