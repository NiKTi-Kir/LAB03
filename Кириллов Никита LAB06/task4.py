#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import re


def find_regex_matches(file_path: str, pattern_str: str) -> tuple:
    """Ищет совпадения по регулярному выражению. Возвращает кортеж строк."""
    pattern = re.compile(pattern_str)
    with open(file_path, 'r', encoding='utf-8') as f:
        matches = pattern.findall(f.read())

    if matches and isinstance(matches[0], tuple):
        return tuple(' '.join(str(m) for m in match if m) for match in matches)
    return tuple(str(m) for m in matches)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск по регулярному выражению.")
    parser.add_argument("input_file", help="Входной файл")
    parser.add_argument("pattern", help="Шаблон регулярного выражения")
    parser.add_argument("output_file", nargs="?", help="Выходной файл")
    args = parser.parse_args()

    try:
        matches = find_regex_matches(args.input_file, args.pattern)
    except FileNotFoundError:
        raise SystemExit(f"Ошибка: Файл '{args.input_file}' не найден.")
    except re.error as e:
        raise SystemExit(f"Ошибка в регулярном выражении: {e}")
    except Exception as e:
        raise SystemExit(f"Ошибка: {e}")

    text = '\n'.join(matches) + '\n' if matches else ''
    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Сохранено в '{args.output_file}'")
    else:
        print(text, end='')


    print(f"Всего найдено совпадений: {len(matches)}")
    
