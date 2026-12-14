"""Выводит полные совпадения с заданным регулярным выражением."""

import re

if __package__:
    from .text_io import make_parser, read_text, write_lines
else:
    from text_io import make_parser, read_text, write_lines

if __name__ == "__main__":
    parser = make_parser("Найти совпадения с регулярным выражением.")
    parser.add_argument("--pattern", required=True, help="регулярное выражение Python")
    args = parser.parse_args()
    try:
        pattern = re.compile(args.pattern)
    except (re.error, OverflowError, RecursionError) as error:
        parser.error(f"Ошибка в регулярном выражении: {error}")
    text = read_text(args.input)
    matches = [match.group() for match in pattern.finditer(text)]
    # Даже совпадение с переносом должно занять одну строку в результате.
    lines = [value.replace("\n", r"\n") for value in matches]
    write_lines(lines, args.output)
    print(f"Найдено совпадений: {len(matches)}")
