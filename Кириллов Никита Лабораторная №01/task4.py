#!/usr/bin/env python3
# -*- coding: utf-8 -*-

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
CHAR_TO_NUM = {ch: i + 1 for i, ch in enumerate(ALPHABET)}
NUM_TO_CHAR = {i + 1: ch for i, ch in enumerate(ALPHABET)}
NUM_TO_CHAR[0] = " "

CODE_SEPARATOR = "-"
SPACE_CODE = "0"
MODE_ENCODE = "1"
MODE_DECODE = "2"

PROMPT_MODE = "Выберите режим:\n1 — зашифровать текст в числа\n2 — расшифровать числа в текст\nВаш выбор (1/2): "
PROMPT_TEXT = "Введите текст: "
PROMPT_CODES = "Введите числовую последовательность (через дефис): "
OUTPUT_RESULT = "Результат: {result}"
OUTPUT_ERROR = "Ошибка: {error}"
OUTPUT_INVALID_CHOICE = "Неверный выбор."
MSG_INVALID_CHAR = "Недопустимый символ: {char!r}"
MSG_INVALID_CODE = "Некорректный код: {code!r}"
MSG_NO_CHAR = "Нет буквы с кодом {num}"


def encode(text):
    """
    Шифрует текст в числовую последовательность.

    Args:
        text (str): Исходный текст (только русские буквы и пробелы).

    Returns:
        str: Строка кодов, разделённых дефисом.

    Raises:
        ValueError: Если текст содержит недопустимые символы.
    """
    codes = []
    for ch in text.lower():
        if ch == " ":
            codes.append(SPACE_CODE)
        elif ch in CHAR_TO_NUM:
            codes.append(str(CHAR_TO_NUM[ch]))
        else:
            raise ValueError(MSG_INVALID_CHAR.format(char=ch))
    return CODE_SEPARATOR.join(codes)


def decode(codes):
    """
    Расшифровывает числовую последовательность в текст.

    Args:
        codes (str): Строка кодов, разделённых дефисом.

    Returns:
        str: Расшифрованный текст.

    Raises:
        ValueError: Если последовательность содержит некорректные коды.
    """
    result = []
    for part in codes.split(CODE_SEPARATOR):
        part = part.strip()
        if not part:
            continue
        if not part.isdigit():
            raise ValueError(MSG_INVALID_CODE.format(code=part))
        num = int(part)
        if num not in NUM_TO_CHAR:
            raise ValueError(MSG_NO_CHAR.format(num=num))
        result.append(NUM_TO_CHAR[num])
    return "".join(result)


if __name__ == "__main__":

    choice = input(PROMPT_MODE).strip()

    if choice == MODE_ENCODE:
        text = input(PROMPT_TEXT)
        try:
            print(OUTPUT_RESULT.format(result=encode(text)))
        except ValueError as e:
            print(OUTPUT_ERROR.format(error=e))
    elif choice == MODE_DECODE:
        codes = input(PROMPT_CODES)
        try:
            print(OUTPUT_RESULT.format(result=decode(codes)))
        except ValueError as e:
            print(OUTPUT_ERROR.format(error=e))
    else:
        print(OUTPUT_INVALID_CHOICE)
        
