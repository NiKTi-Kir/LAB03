#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import string

VOWELS = ("а", "е", "ё", "и", "о", "у", "ы", "э", "ю", "я",
          "a", "e", "i", "o", "u", "y")

PUNCTUATION = tuple(string.punctuation + "—–«»…")
PROMPT_TEXT = "Введите строку слов, разделённых пробелами: "
OUTPUT_TUPLE = "\nКортеж слов: {words}"
OUTPUT_UNIQUE = "Количество уникальных слов: {count}"
OUTPUT_VOWELS = "Гласных: {count}"
OUTPUT_CONSONANTS = "Согласных: {count}"
OUTPUT_PUNCTS = "Знаков препинания: {count}"


def count_chars(text):
    """Подсчитывает гласные, согласные и знаки препинания в тексте.

    Args:
        text (str): Исходный текст.

    Returns:
        tuple[int, int, int]: Кортеж (гласные, согласные, знаки препинания).
    """
    vowels = 0
    consonants = 0
    puncts = 0

    for ch in text:
        lower = ch.lower()
        if lower in VOWELS:
            vowels += 1
        elif lower in PUNCTUATION:
            puncts += 1
        elif lower.isalpha():
            consonants += 1

    return vowels, consonants, puncts


if __name__ == "__main__":

    text = input(PROMPT_TEXT)

    words = tuple(text.split())
    print(OUTPUT_TUPLE.format(words=words))
    print(OUTPUT_UNIQUE.format(count=len(set(words))))

    vowels, consonants, puncts = count_chars(text)

    print(OUTPUT_VOWELS.format(count=vowels))
    print(OUTPUT_CONSONANTS.format(count=consonants))
    print(OUTPUT_PUNCTS.format(count=puncts))
          
