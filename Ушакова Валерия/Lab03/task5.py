#!/usr/bin/env python3
COUNT=3


def repeat(n: int):
    """
    Это декоратор.
    Когда мы применяем его к функции, он заставляет её выполняться n раз подряд.

    :param n: Сколько раз нужно повторить вызов функции.
    :return: Обернутую функцию, которая умеет делать несколько вызовов.
    """

    def decorator(func):
        def wrapper(*args, **kwargs):
            """
            Внутренняя часть обертки: запускает исходную функцию n раз
            и складывает все ответы в один список.
            """
            results = []
            for i in range(n):
                print(f"Запуск {i + 1} из {n}...")
                res = func(*args, **kwargs)
                results.append(res)
            return results

        return wrapper

    return decorator


@repeat(COUNT)
def say_hello(name: str) -> str:
    """
    Простая функция, которая просто здоровается с человеком.

    :param name: Имя того, кого мы приветствуем.
    :return: Текст приветствия.
    """
    return f"Привет, {name}!"


if __name__ == '__main__':
    results = say_hello("Валерия")
    print(f"\nРезультаты всех вызовов: {results}")
