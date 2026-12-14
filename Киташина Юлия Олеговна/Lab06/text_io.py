"""Общие аргументы и работа с текстовыми файлами для заданий ЛР6."""

import argparse


def make_parser(
    description: str, *, input_required: bool = True
) -> argparse.ArgumentParser:
    """Создаёт парсер с общими аргументами для работы с файлами.

    :param description: Описание задания для справки
    :param input_required: Требовать ли путь к входному файлу
    :return: Парсер, к которому можно добавить аргументы задания
    """
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--input", required=input_required, help="входной файл UTF-8")
    parser.add_argument("--output", help="файл для результатов (по умолчанию терминал)")
    return parser


def read_text(filename: str | None) -> str:
    """Читает исходный текст.

    :param filename: Путь к файлу или None для стандартного ввода
    :return: Текст целиком
    """
    try:
        if filename is None:
            with open(0, encoding="utf-8", closefd=False) as source:
                return source.read()
        with open(filename, encoding="utf-8") as source:
            return source.read()
    except FileNotFoundError:
        raise SystemExit(f"Входной файл не найден: {filename}")
    except (OSError, UnicodeError) as error:
        raise SystemExit(f"Не удалось прочитать текст: {error}")


def write_lines(lines: list[str], filename: str | None) -> None:
    """Выводит по одной строке в файл или в терминал.

    :param lines: Строки результата в порядке вывода
    :param filename: Путь к файлу или None для вывода в терминал
    :return: None
    """
    try:
        if filename is None:
            for line in lines:
                print(line)
        else:
            with open(filename, "w", encoding="utf-8") as result:
                for line in lines:
                    print(line, file=result)
    except (OSError, UnicodeError) as error:
        raise SystemExit(f"Не удалось записать результат: {error}")


if __name__ == "__main__":
    pass
