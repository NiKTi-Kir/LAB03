"""Извлекает email-адреса из текста и подсчитывает их вхождения."""

import re

if __package__:
    from .text_io import make_parser, read_text, write_lines
else:
    from text_io import make_parser, read_text, write_lines


def find_emails(text: str) -> list[str]:
    """Ищет email-адреса в тексте.

    :param text: Исходный текст файла
    :return: Адреса в порядке появления, включая повторы
    """
    signs = re.escape("!#$%&'*+-/=?^`{|}~")
    pattern = rf"[\w.{signs}@]+@[\w.@-]+"
    domain_pattern = r"(?:\b[a-z0-9-]+\b\.)+[a-z]{2,63}"
    emails = []
    for address in re.findall(pattern, text):
        address = address.rstrip(".")
        name, domain = address.split("@", 1)
        if not name.isascii() or not all(name.split(".")):
            continue
        if re.fullmatch(domain_pattern, domain, re.IGNORECASE | re.ASCII):
            emails.append(address)
    return emails


if __name__ == "__main__":
    parser = make_parser("Найти email-адреса в тексте.")
    args = parser.parse_args()
    emails = find_emails(read_text(args.input))
    write_lines(emails, args.output)
    print(f"Найдено адресов: {len(emails)}")
