#!/usr/bin/env python3

import argparse
import re


def read_lines(path):
    """
    читает файл построчно

    :param path: путь к файлу
    :return: список строк
    :raises SystemExit: если файл не найден
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"не удалось открыть файл: {path}")
        exit(1)


def search_lines(lines, word):
    """
    ищет строки со словом без учёта регистра

    :param lines: список строк
    :param word: искомое слово
    :return: список подходящих строк
    """
    result = []
    for line in lines:
        clean = line.rstrip("\n")
        if re.search(word, clean, re.IGNORECASE):
            result.append(clean)
    return result


def write_result(path, items):
    """
    записывает элементы в файл по одному на строку

    :param path: путь к выходному файлу
    :param items: список строк
    """
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(item + "\n")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="поиск строк с заданным словом")
    parser.add_argument("word", help="что искать")
    parser.add_argument("-o", "--output", help="куда записать результат")
    parser.add_argument("-i", "--input", required=True, help="откуда читать")
    args = parser.parse_args()

    lines = read_lines(args.input)
    found = search_lines(lines, args.word)

    if args.output:
        write_result(args.output, found)
    else:
        for line in found:
            print(line)

    print(f"найдено строк: {len(found)}")
    
