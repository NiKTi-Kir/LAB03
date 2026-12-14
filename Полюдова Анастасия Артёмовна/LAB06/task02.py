#!/usr/bin/env python3

import argparse
import re


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Нахождение слова в файле')
    parser.add_argument('-i', '--input', type=str, required=True, help='Входной файл')
    parser.add_argument('-o', '--output', type=str, help='Выходной файл')
    parser.add_argument('word', type=str, help='Указанное слово')
    args = parser.parse_args()

    pattern = rf'{args.word.casefold()}'
    found_lines = []
    try:
        with open(args.input, 'r') as file:
            for line in file.readlines():
                if re.search(pattern, line.casefold()):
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
