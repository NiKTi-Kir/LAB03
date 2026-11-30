#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from functools import reduce

MIN_WORD_LENGTH = 7
PROMPT_WORDS = "Введите слова через пробел: "
HEADER_SOURCE = "Исходный список: {words}"
HEADER_FILTERED = "После filter: {words}"
HEADER_PAIRS = "После map: {pairs}"
HEADER_LONGEST = "Самое длинное: {word!r} ({length})"
HEADER_TOTAL = "Суммарно букв: {count}"
MSG_NO_LONGEST = "Самое длинное: нет"


def read_words():
    """
    Запрашивает у пользователя список слов.

    Returns:
        list[str]: Список введённых слов.
    """
    return input(PROMPT_WORDS).split()


def filter_long(words, n=MIN_WORD_LENGTH):
    """
    Оставляет слова длиной не менее n символов.

    Args:
        words (list[str]): Исходный список слов.
        n (int): Минимальная длина слова.

    Returns:
        list[str]: Отфильтрованный список слов.
    """
    return [w for w in words if len(w) >= n]


def to_pairs(words):
    """
    Преобразует слова в пары (слово, длина).

    Args:
        words (list[str]): Список слов.

    Returns:
        list[tuple[str, int]]: Список пар (слово, длина).
    """
    return [(w, len(w)) for w in words]


def longest(pairs):
    """
    Находит пару с максимальной длиной через reduce.

    Args:
        pairs (list[tuple[str, int]]): Список пар (слово, длина).

    Returns:
        tuple[str, int] | None: Пара с максимальной длиной или None.
    """
    return reduce(lambda a, b: a if a[1] >= b[1] else b, pairs) if pairs else None


def total_letters(words):
    """
    Считает суммарное количество букв.

    Args:
        words (list[str]): Список слов.

    Returns:
        int: Суммарное количество букв.
    """
    return reduce(lambda acc, w: acc + len(w), words, 0)


if __name__ == "__main__":

    words = read_words()
    long_words = filter_long(words)
    pairs = to_pairs(long_words)
    best = longest(pairs)

    print(HEADER_SOURCE.format(words=words))
    print(HEADER_FILTERED.format(words=long_words))
    print(HEADER_PAIRS.format(pairs=pairs))

    if best is not None:
        print(HEADER_LONGEST.format(word=best[0], length=best[1]))
    else:
        print(MSG_NO_LONGEST)

    print(HEADER_TOTAL.format(count=total_letters(long_words)))
    
