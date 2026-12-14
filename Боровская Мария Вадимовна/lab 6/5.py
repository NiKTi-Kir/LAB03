#!/usr/bin/env python3

import argparse
import re

PATTERNS = {'digits': r'\b\d+\b',
            'phones': r'(\+7\d{10}|\+7\(\d{3}\)-\d{3}-\d{2}-\d{2}|\b\d{2}-\d{2}-\d{2}\b|\b\d{6}\b)',
            'domains': r'\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b',
            'urls': r'https?://\S+'}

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
        print(f"не открылся файл: {path}")
        exit(1)


def process_data(text, modes):
    """
    ищет данные для каждого выбранного режима

    :param text: текст для поиска
    :param modes: список режимов
    :return: словарь режим -> список найденных значений
    """
    result = {}
    for mode in modes:
        result[mode] = re.findall(PATTERNS[mode], text)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="поиск данных по режимам")
    parser.add_argument("modes", nargs="+",
                        choices=('digits', 'phones', 'domains', 'urls'),
                        help="режимы поиска")
    parser.add_argument("-o", "--output", help="куда записать результат")
    parser.add_argument("-i", "--input", required=True, help="откуда читать")
    args = parser.parse_args()

    text = read_text(args.input)
    data = process_data(text, args.modes)

    lines = []
    for mode in args.modes:
        lines.append(f"{mode.upper()}:")
        if data[mode]:
            lines.extend(data[mode])
        else:
            lines.append("ничего не нашло блин((")
        lines.append("")
    result_text = "\n".join(lines)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result_text)
    else:
        print(result_text)

    print("вот итог:")
    for mode in args.modes:
        print(f"  {mode}: {len(data[mode])}")
        
