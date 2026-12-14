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


def search_by_date(lines, date_str):
    """
    ищет строки с указанной датой

    :param lines: список строк
    :param date_str: дата в формате YYYY-MM-DD
    :return: список подходящих строк
    """
    result = []
    for line in lines:
        clean = line.rstrip("\n")
        if re.search(date_str, clean):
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
    parser = argparse.ArgumentParser(description="поиск строк по дате в логе")
    parser.add_argument("date", help="дата в формате YYYY-MM-DD")
    parser.add_argument("-o", "--output", help="куда записать результат")
    parser.add_argument("-i", "--input", required=True, help="откуда читать")
    args = parser.parse_args()

    if not re.search(r'^\d{4}-\d{2}-\d{2}$', args.date):
        print("ой ой дата должна быть в формате YYYY-MM-DD")
        exit(1)

    lines = read_lines(args.input)
    found = search_by_date(lines, args.date)

    if args.output:
        write_result(args.output, found)
    else:
        for line in found:
            print(line)

    print(f"найдено строк: {len(found)}")
    
