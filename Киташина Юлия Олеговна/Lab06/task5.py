"""Извлекает из текста значения выбранных типов и считает их по группам."""

import re

if __package__:
    from .text_io import make_parser, read_text, write_lines
else:
    from text_io import make_parser, read_text, write_lines

DOMAIN_LABEL = r"\b[a-zа-яё0-9-]{1,63}\b"
DOMAIN_ZONE = r"(?:[a-zа-яё]{2,63}|xn--[a-z0-9-]+\b)"
PATTERNS = {
    "digits": r"(?:(?<!\w)[+-])?[0-9]+(?:[.,][0-9]+)?",
    "phones": (
        r"(?<![\w+-])(?:"
        r"\+7[0-9]{10}|"
        r"\+7-\([0-9]{3}\)-[0-9]{3}-[0-9]{2}-[0-9]{2}|"
        r"[0-9]{2}-[0-9]{2}-[0-9]{2}|"
        r"[0-9]{6})(?![\w-])"
    ),
    "domains": rf"(?<![\w.-])(?:{DOMAIN_LABEL}\.)+{DOMAIN_ZONE}(?![\w-]|\.[\w-])",
    "urls": (
        r"\bhttps?://(?:[\w-][\w.-]*|\[[0-9a-f:]+\])"
        r"(?::[0-9]+)?"
        r"""(?:[/?#][^\s<>"'«»]*)?"""
    ),
}


def trim_url(url: str) -> str:
    """Убирает знаки конца предложения и внешние закрывающие скобки.

    :param url: Ссылка, найденная в тексте
    :return: Ссылка без знаков препинания окружающего предложения
    """
    pairs = {")": "(", "]": "["}
    while url:
        url = url.rstrip(".,;:!?")
        closing = url[-1:]
        if closing not in pairs or url.count(closing) <= url.count(pairs[closing]):
            break
        url = url[:-1]
    return url


if __name__ == "__main__":
    parser = make_parser("Найти числа, телефоны, домены и ссылки.")
    parser.add_argument(
        "--mode",
        action="extend",
        nargs="+",
        required=True,
        choices=PATTERNS,
        help="один или несколько типов значений",
    )
    args = parser.parse_args()
    text = read_text(args.input)
    lines = []
    counts = {}
    for mode in dict.fromkeys(args.mode):
        # В адресе почты домен начинается после @.
        source = (
            re.sub(r"[\w.!#$%&'*+/=?^_`{|}~-]+@", "@", text)
            if mode == "domains"
            else text
        )
        values = re.findall(PATTERNS[mode], source, re.IGNORECASE)
        if mode == "urls":
            values = [trim_url(value) for value in values]
        lines.append(f"[{mode}]")
        lines.extend(values)
        counts[mode] = len(values)
    write_lines(lines, args.output)
    for mode, count in counts.items():
        print(f"Найдено {mode}: {count}")
