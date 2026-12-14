#!/usr/bin/env python3

import argparse
import re


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск совпадений с регулярным выражением')
    parser.add_argument('-i', '--input', type=str, required=True, help='Входной файл')
    parser.add_argument('-o', '--output', type=str, help='Выходной файл')
    parser.add_argument('-p', '--pattern', type=str, required=True, help='Регулярное выражение')
    args = parser.parse_args()

    try:
        with open(args.input, 'r') as file:
            text = file.read()
            found = [match.group(0) for match in re.finditer(args.pattern, text)]

    except FileNotFoundError:
        print('Не существует входного файла')

    except re.error:
        print('Неверное регулярное выражение')

    else:
        if args.output:
            with open(args.output, 'w') as file:
                for item in found:
                    file.write(item + '\n')
        else:
            for item in found:
                print(item)

        print(f'Количество найденных совпадений: {len(found)}')
