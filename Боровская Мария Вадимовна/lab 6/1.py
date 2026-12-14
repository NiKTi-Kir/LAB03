#!/usr/bin/env python3

import argparse
import re

EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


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


def extract_emails(text):
    """
    находит все email-адреса в тексте

    :param text: текст для поиска
    :return: список найденных адресов
    """
    return re.findall(EMAIL_PATTERN, text)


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
    parser = argparse.ArgumentParser(description="поиск email-адресов в тексте")
    parser.add_argument("-o", "--output", help="куда записать результат")
    parser.add_argument("-i", "--input", required=True, help="откуда читать")
    args = parser.parse_args()

    text = read_text(args.input)
    emails = extract_emails(text)

    if args.output:
        write_result(args.output, emails)
    else:
        for email in emails:
            print(email)

    print(f"найдено: {len(emails)}")
    
