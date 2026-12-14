#!/usr/bin/env python3

import argparse
import re

DIGITS = 'digits'
PHONES = 'phones'
DOMAINS  = 'domains'
URLS  = 'urls'

DIGITS_PATTERN = r'\d+'
PHONES_PATTERN = r'\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|(?<!\d)(?:\d{2}-\d{2}-\d{2}|\d{6})(?!\d)'
DOMAINS_PATTERN = r'(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}'
URLS_PATTERN = r'https?://[^\s<>"\']+'

DEFAULT_PATTERNS = {
    DIGITS: DIGITS_PATTERN,
    PHONES: PHONES_PATTERN,
    DOMAINS: DOMAINS_PATTERN,
    URLS: URLS_PATTERN,
}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск данных в файле')
    parser.add_argument('-i', '--input', type=str, required=True, help='Входной файл')
    parser.add_argument('-o', '--output', type=str, help='Выходной файл')
    parser.add_argument('-m', '--modes', type=str, nargs='+',
                        choices=(DIGITS, PHONES, DOMAINS, URLS), required=True, help='Режимы поиска')
    args = parser.parse_args()

    results = {}

    try:
        with open(args.input, 'r') as file:
            text = file.read()

        for mode in args.modes:
            results[mode] = re.findall(DEFAULT_PATTERNS[mode], text)

        if args.output:
            with open(args.output, 'w') as file:
                for mode, found in results.items():
                    file.write(mode.upper() + '\n')

                    for item in found:
                        file.write(item + '\n')

        else:
            for mode, found in results.items():
                print(mode.upper())

                for item in found:
                    print(item)

                print()

    except FileNotFoundError:
        print('Файл или указанный путь не существует')

    else:
        for mode, found in results.items():
            print(f'Количество {mode}: {len(found)}')
