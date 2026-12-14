#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import re


def find_word_lines(file_path: str, word: str) -> tuple:
    """Находит строки с указанным словом без учета регистра. Возвращает кортеж строк."""
    pattern = re.compile(r'\b' + re.escape(word) + r'\b', re.IGNORECASE)
    with open(file_path, 'r', encoding='utf-8') as f:
        return tuple(line for line in f if pattern.search(line))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск строк по слову.")
    parser.add_argument("word", help="Искомое слово")
    parser.add_argument("input_file", nargs="?", default="input.txt", help="Входной файл")
    parser.add_argument("output_file", nargs="?", help="Выходной файл")
    args = parser.parse_args()

    try:
        lines = find_word_lines(args.input_file, args.word)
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
    
