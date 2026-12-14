#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import re
from datetime import datetime


def find_date_lines(file_path: str, date_str: str) -> tuple:
    """Находит строки с указанной датой. Возвращает кортеж строк."""
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', date_str):
        raise ValueError("Неверный формат даты. Используйте ГГГГ-ММ-ДД.")
    datetime.strptime(date_str, '%Y-%m-%d')

    pattern = re.compile(re.escape(date_str))
    with open(file_path, 'r', encoding='utf-8') as f:
        return tuple(line for line in f if pattern.search(line))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск строк по дате.")
    parser.add_argument("input_file", help="Входной файл")
    parser.add_argument("date", help="Дата (ГГГГ-ММ-ДД)")
    parser.add_argument("output_file", nargs="?", help="Выходной файл")
    args = parser.parse_args()

    try:
        lines = find_date_lines(args.input_file, args.date)
    except ValueError as e:
        raise SystemExit(f"Ошибка: {e}")
    except FileNotFoundError:
        raise SystemExit(f"Ошибка: Файл '{args.input_file}' не найден.")
    except Exception as e:
        raise SystemExit(f"Ошибка: {e}")

    text = ''.join(lines)
    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Сохранено в '{args.output_file}'")
    else:
        print(text, end='')


    print(f"Всего найдено строк: {len(lines)}")
    
