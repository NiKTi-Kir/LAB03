#!/usr/bin/env python3

MIN_WORD_LENGTH = 7


def my_reduce(func, iterable, initializer=None):
    """
    Функция берет список и "сворачивает" его в одно значение с помощью переданной функции.

    :param func: Правило, по которому объединяем элементы (например, ищем максимум).
    :param iterable: Список слов, который мы обрабатываем.
    :param initializer: С чего начинаем (например, с нуля, если считаем сумму).
    :return: Одно итоговое значение.
    :raises TypeError: Если список пустой, а стартовое значение не передали.
    """
    it = iter(iterable)
    if not initializer:
        try:
            value = next(it)
        except StopIteration:
            raise TypeError("Пустая последовательность без начального значения")
    else:
        value = initializer

    for element in it:
        value = func(value, element)
    return value


if __name__ == '__main__':
    text = input("Введите строки через пробел:\n").strip()
    words = text.split()

    filtered_words = list(filter(lambda w: len(w) >= MIN_WORD_LENGTH, words))
    print(f"1. Отфильтрованные слова: {filtered_words}")

    word_pairs = list(map(lambda w: (w, len(w)), filtered_words))
    print(f"2. Пары (слово, длина): {word_pairs}")

    if word_pairs:
        longest_word = my_reduce(lambda a, b: a if a[1] > b[1] else b, word_pairs)
        print(f"3. Самое длинное слово: {longest_word[0]} (длина {longest_word[1]})")

        total_letters = my_reduce(lambda acc, w: acc + len(w), filtered_words, 0)
        print(f"4. Суммарное количество букв: {total_letters}")
    else:
        print("Нет слов, удовлетворяющих условию.")
