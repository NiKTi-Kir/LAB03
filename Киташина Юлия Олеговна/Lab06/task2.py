"""Находит строки с заданным словом независимо от регистра букв."""

import re

if __package__:
    from .text_io import make_parser, read_text, write_lines
else:
    from text_io import make_parser, read_text, write_lines


def find_lines(text: str, word: str) -> list[str]:
    """Ищет отдельное слово в строках исходного текста.

    :param text: Текст, разделённый на строки
    :param word: Слово для поиска
    :return: Строки, в которых встретилось слово
    """
    pattern = re.compile(r"(?<!\w)" + re.escape(word) + r"(?!\w)", re.IGNORECASE)
    return [line for line in text.splitlines() if pattern.search(line)]


if __name__ == "__main__":
    parser = make_parser("Найти строки со словом.", input_required=False)
    parser.add_argument("word", help="искомое слово")
    args = parser.parse_args()
    if not args.word.strip():
        parser.error("Укажите непустое слово")
    lines = find_lines(read_text(args.input), args.word)
    write_lines(lines, args.output)
    print(f"Найдено строк: {len(lines)}")
