#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import re


def extract_emails(file_path: str) -> tuple:
    """Извлекает уникальные email-адреса из файла. Возвращает кортеж."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return tuple(dict.fromkeys(re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b', f.read())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Извлечение email-адресов.")
    parser.add_argument("input_file", help="Входной файл")
    parser.add_argument("output_file", nargs="?", help="Выходной файл")
    args = parser.parse_args()

    try:
        emails = extract_emails(args.input_file)
    except FileNotFoundError:
        raise SystemExit(f"Ошибка: Файл '{args.input_file}' не найден.")
    except Exception as e:
        raise SystemExit(f"Ошибка: {e}")

    text = '\n'.join(emails) + '\n' if emails else ''
    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Сохранено в '{args.output_file}'")
    else:
        print(text, end='')

    print(f"Всего найдено: {len(emails)}")
    
