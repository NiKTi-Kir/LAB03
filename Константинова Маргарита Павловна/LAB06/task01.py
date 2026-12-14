#!/usr/bin/env python3
"""Поиск всех email-адресов в текстовом файле.

Адреса записываются в выходной файл по одному в строке, а если выходной
файл не указан, печатаются в терминал. В конце выводится их количество.

Пример запуска:
    ./task01.py --vkhodnoi-fail tekst.txt --vykhodnoi-fail adresa.txt
"""

import argparse
import re
from typing import Final

PATTERN_EMAIL: Final[re.Pattern[str]] = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)
"""Email-адрес: имя ящика, собачка, сервер, точка и зона из 2+ букв."""
KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_ZAPISI: Final[str] = "w"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Находит в текстовом файле все email-адреса."
EPILOG_SPRAVKI: Final[str] = (
    "Спам-рассылкам программа найденные адреса не продает, честное слово."
)
STROKA_HODA_RABOTY: Final[str] = (
    "Ищу собачек @ в тексте, почтальоны уже выстраиваются в очередь..."
)


def naiti_adresa(tekst_faila: str) -> list[str]:
    """Возвращает все email-адреса из текста в порядке появления.

    Args:
        tekst_faila: Текст, в котором ищутся адреса.

    Returns:
        Список найденных адресов в порядке их появления в тексте.
    """
    return PATTERN_EMAIL.findall(tekst_faila)


def zapisat_adresa(put_vyvoda: str, spisok_adresov: list[str]) -> None:
    """Записывает адреса в файл по одному в строке.

    Args:
        put_vyvoda: Путь к выходному файлу.
        spisok_adresov: Адреса, которые нужно записать.

    Raises:
        FileNotFoundError: Если папки для выходного файла не существует.
    """
    tekst_zapisi = "".join(
        f"{adres}{KONETS_STROKI}" for adres in spisok_adresov
    )
    with open(
        put_vyvoda, REZHIM_ZAPISI, encoding=KODIROVKA_FAILOV
    ) as potok_zapisi:
        potok_zapisi.write(tekst_zapisi)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        required=True,
        help="текстовый файл, в котором ищутся email-адреса",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        help="файл для найденных адресов, без него вывод идет в терминал",
    )
    argumenty = parser.parse_args()
    try:
        with open(
            argumenty.vkhodnoi_fail, encoding=KODIROVKA_FAILOV
        ) as potok_chteniya:
            soderzhimoe = potok_chteniya.read()
    except (FileNotFoundError, IsADirectoryError):
        parser.error(
            f"входной файл не найден: {argumenty.vkhodnoi_fail}, "
            "искать почту в несуществующем файле все равно что ждать "
            "письмо от Деда Мороза"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_adresa = naiti_adresa(soderzhimoe)
    if argumenty.vykhodnoi_fail is None:
        for adres_vyvoda in naidennye_adresa:
            print(adres_vyvoda)
    else:
        try:
            zapisat_adresa(argumenty.vykhodnoi_fail, naidennye_adresa)
        except FileNotFoundError:
            parser.error(
                f"папки для файла {argumenty.vykhodnoi_fail} не существует, "
                "складывать адреса программе некуда"
            )
        print(f"Адреса записаны в файл {argumenty.vykhodnoi_fail}.")
    print(f"Найдено email-адресов: {len(naidennye_adresa)}")
