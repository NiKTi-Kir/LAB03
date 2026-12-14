#!/usr/bin/env python3

import argparse
import re


def read_text(path):
    """
    читает файл целиком

    :param path: путь к файлу
    :return: содержимое файла
    :raises SystemExit: если файл не найден
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"не удалось открыть файл: {path}")
        exit(1)


def search_pattern(text, pattern):
    """
    ищет все совпадения с регулярным выражением

    :param text: текст для поиска
    :param pattern: регулярное выражение
    :return: список найденных совпадений
    :raises SystemExit: если выражение некорректно
    """
    try:
        return re.findall(pattern, text)
    except re.error:
        print(f"некорректное регулярное выражение: {pattern}")
        exit(1)


def write_result(path, items):
    """
    записывает элементы в файл по одному на строку

    :param path: путь к выходному файлу
    :param items: список строк
    """
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(str(item) + "\n")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="поиск совпадений по regex")
    parser.add_argument("pattern", help="регулярное выражение")
    parser.add_argument("-o", "--output", help="куда записать результат")
    parser.add_argument("-i", "--input", required=True, help="откуда читать")
    args = parser.parse_args()

    text = read_text(args.input)
    matches = search_pattern(text, args.pattern)

    if args.output:
        write_result(args.output, matches)
    else:
        for match in matches:
            print(match)

    print(f"количество совпадений: {len(matches)}")
    
