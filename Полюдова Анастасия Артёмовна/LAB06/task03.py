#!/usr/bin/env python3

import argparse
import re


PATTERN = r'\d{4}-\d{2}-\d{2}'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск строк по дате')
    parser.add_argument('-i', '--input', type=str, required=True, help='Входной файл')
    parser.add_argument('-o', '--output', type=str, help='Выходной файл')
    parser.add_argument('-d', '--date', type=str, required=True, help='Дата в формате YYYY-MM-DD')
    args = parser.parse_args()

    pattern = rf'{args.date}'
    found_lines = []
    if re.fullmatch(PATTERN, args.date):
        try:
            with open(args.input, 'r') as file:
                for line in file.readlines():
                    if re.search(pattern, line):
                        found_lines.append(line)

        except FileNotFoundError:
            print('Не существует входного файла')

        else:
            if args.output:
                with open(args.output, 'w') as file:
                    for line in found_lines:
                        file.write(line)
            else:
                for line in found_lines:
                    print(line)

            print(f'Количество найденных строк: {len(found_lines)}')

    else:
        print('Неверный формат даты')
