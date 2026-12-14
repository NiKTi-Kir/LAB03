"""Отбирает строки журнала по календарной дате."""

import re
from datetime import date

if __package__:
    from .text_io import make_parser, read_text, write_lines
else:
    from text_io import make_parser, read_text, write_lines


def find_dated_lines(text: str, day: str) -> list[str]:
    """Ищет дату в журнале.

    :param text: Исходные строки журнала
    :param day: Проверенная дата в формате YYYY-MM-DD
    :return: Строки, в которых встретилась дата
    """
    pattern = re.compile(r"(?<![0-9])" + re.escape(day) + r"(?![0-9])")
    return [line for line in text.splitlines() if pattern.search(line)]


if __name__ == "__main__":
    parser = make_parser("Найти записи журнала по дате.")
    parser.add_argument("--date", required=True, help="дата в формате YYYY-MM-DD")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", args.date):
        parser.error("Введите дату в формате YYYY-MM-DD")
    try:
        date.fromisoformat(args.date)
    except ValueError:
        parser.error("Такой календарной даты нет")
    lines = find_dated_lines(read_text(args.input), args.date)
    write_lines(lines, args.output)
    print(f"Найдено строк: {len(lines)}")
