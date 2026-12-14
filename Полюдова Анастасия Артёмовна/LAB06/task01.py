#!/usr/bin/env python3

import argparse
import re


PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Нахождение email-адресов в файле')
    parser.add_argument('-i', '--input', type=str, required=True, help='Входной файл')
    parser.add_argument('-o', '--output', type=str, help='Выходной файл')
    args = parser.parse_args()

    emails = []
    try:
        with open(args.input, 'r') as file:
            for line in file.readlines():
                found = re.findall(PATTERN, line)
                emails.extend(found)

    except FileNotFoundError:
        print('Не существует входного файла')

    else:
        if args.output:
            with open(args.output, 'w') as file:
                for email in emails:
                    file.write(email + '\n')
        else:
            for email in emails:
                print(email)

        print(f'Количество найденных email-адресов: {len(emails)}')
