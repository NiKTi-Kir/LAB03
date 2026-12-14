#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import re

MODE_PATTERNS = {
    'digits': r'\b\d+\b',
    'phones': r'(?:\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|\b\d{2}-\d{2}-\d{2}\b|\b\d{6}\b)',
    'domains': r'\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b',
    'urls': r'https?://[^\s<>"]+|www\.[^\s<>"]+'
}


def extract_by_modes(file_path: str, modes: tuple) -> tuple:
    """Извлекает данные по указанным режимам. Возвращает кортеж (результаты, статистика)."""
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    results = []
    stats = []
    for mode in modes:
        matches = tuple(dict.fromkeys(re.findall(MODE_PATTERNS[mode], text)))
        results.append((mode, matches))
        stats.append((mode, len(matches)))

    return tuple(results), tuple(stats)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Извлечение структурированных данных.")
    parser.add_argument("input_file", help="Входной файл")
    parser.add_argument("mode", choices=['digits', 'phones', 'domains', 'urls'], nargs='+', help="Режимы поиска")
    parser.add_argument("output_file", nargs="?", help="Выходной файл")
    args = parser.parse_args()

    try:
        results_tuple, stats_tuple = extract_by_modes(args.input_file, tuple(args.mode))
        results = dict(results_tuple)
        stats = dict(stats_tuple)
    except FileNotFoundError:
        raise SystemExit(f"Ошибка: Файл '{args.input_file}' не найден.")
    except Exception as e:
        raise SystemExit(f"Ошибка: {e}")

    output_lines = []
    for mode in args.mode:
        output_lines.append(f"=== {mode.upper()} ===")
        output_lines.extend(results[mode] if results[mode] else ("Не найдено",))
        output_lines.append("")

    text = '\n'.join(output_lines).strip() + '\n'

    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Сохранено в '{args.output_file}'")
    else:
        print(text, end='')

    print("\n--- Статистика ---")
    for mode in args.mode:

        print(f"Найдено {mode}: {stats[mode]}")
        
