#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from functools import wraps

REPEAT_COUNT = 3
SQUARE_BASE = 5
MSG_LAUNCH = "Запуск {i} из {n}"
HEADER_RESULT = "Результаты: {result}"


def repeat(n):
    """
    Декоратор: вызывает функцию n раз и возвращает список результатов.

    Args:
        n (int): Количество вызовов функции.

    Returns:
        function: Декоратор, оборачивающий функцию.
    """
    def decorator(func):
        """
        Оборачивает функцию для многократного вызова.

        Args:
            func (function): Декорируемая функция.

        Returns:
            function: Обёрнутая функция.
        """
        @wraps(func)
        def wrapper(*args, **kwargs):
            """
            Вызывает func n раз, печатая номер запуска.

            Args:
                *args: Позиционные аргументы для func.
                **kwargs: Именованные аргументы для func.

            Returns:
                list: Список результатов всех n вызовов.
            """
            results = []
            for i in range(1, n + 1):
                print(MSG_LAUNCH.format(i=i, n=n))
                results.append(func(*args, **kwargs))
            return results
        return wrapper
    return decorator


@repeat(REPEAT_COUNT)
def square(x):
    """
    Возводит число в квадрат.
    Args:
        x (int): Число.

    Returns:
        int: Квадрат числа.
    """
    return x * x


if __name__ == "__main__":

    result = square(SQUARE_BASE)
    print(HEADER_RESULT.format(result=result))
    
