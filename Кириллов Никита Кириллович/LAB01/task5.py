#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

MODE_HYPOTENUSE = "1"
MODE_LEG = "2"
MIN_VALUE = 0
DECIMAL_PLACES = 4
COMMA = ","
DOT = "."

PROMPT_MODE = "Что известно?\n1 — два катета (найти гипотенузу)\n2 — катет и гипотенуза (найти второй катет)\nВаш выбор (1/2): "
PROMPT_LEG_1 = "Введите первый катет: "
PROMPT_LEG_2 = "Введите второй катет: "
PROMPT_LEG_KNOWN = "Введите известный катет: "
PROMPT_HYPOTENUSE = "Введите гипотенузу: "
OUTPUT_HYPOTENUSE = "Гипотенуза = {value:.{precision}f}"
OUTPUT_LEG = "Второй катет = {value:.{precision}f}"
OUTPUT_INVALID_CHOICE = "Неверный выбор."
ERROR_NOT_POSITIVE = "Ошибка: введите положительное число."
ERROR_HYPOTENUSE_TOO_SMALL = "Ошибка: гипотенуза должна быть больше катета."


def read_positive(prompt):
    """
    Запрашивает у пользователя положительное число.

    Args:
        prompt (str): Текст приглашения ввода.

    Returns:
        float: Положительное число.
    """
    while True:
        raw = input(prompt).strip().replace(COMMA, DOT)
        try:
            value = float(raw)
            if value > MIN_VALUE:
                return value
        except ValueError:
            pass
        print(ERROR_NOT_POSITIVE)


def calculate_hypotenuse(a, b):
    """
    Вычисляет гипотенузу по двум катетам.
    Формула: c = √(a² + b²).

    Args:
        a (float): Первый катет (положительное число).
        b (float): Второй катет (положительное число).

    Returns:
        float: Длина гипотенузы.
    """
    return math.sqrt(a * a + b * b)


def calculate_leg(a, c):
    """
    Вычисляет второй катет по известному катету и гипотенузе.
    Формула: b = √(c² − a²).

    Args:
        a (float): Известный катет (положительное число).
        c (float): Гипотенуза (должна быть больше a).

    Returns:
        float: Длина второго катета.

    Raises:
        ValueError: Если гипотенуза не больше катета.
    """
    if c <= a:
        raise ValueError(ERROR_HYPOTENUSE_TOO_SMALL)
    return math.sqrt(c * c - a * a)


if __name__ == "__main__":

    choice = input(PROMPT_MODE).strip()

    if choice == MODE_HYPOTENUSE:
        a = read_positive(PROMPT_LEG_1)
        b = read_positive(PROMPT_LEG_2)
        c = calculate_hypotenuse(a, b)
        print(OUTPUT_HYPOTENUSE.format(value=c, precision=DECIMAL_PLACES))
    elif choice == MODE_LEG:
        a = read_positive(PROMPT_LEG_KNOWN)
        c = read_positive(PROMPT_HYPOTENUSE)
        try:
            b = calculate_leg(a, c)
            print(OUTPUT_LEG.format(value=b, precision=DECIMAL_PLACES))
        except ValueError as e:
            print(e)
    else:
        print(OUTPUT_INVALID_CHOICE)
        
