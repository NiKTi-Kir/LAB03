#!/usr/bin/env python3
"""Поиск в файле всех совпадений с регулярным выражением пользователя.

Совпадения записываются в выходной файл по одному в строке, а если он
не указан, печатаются в терминал. В конце выводится их количество.

Пример запуска:
    ./task04.py '[0-9]+' --vkhodnoi-fail tekst.txt --vykhodnoi-fail chisla.txt
"""

import argparse
import re
from typing import Final

KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_ZAPISI: Final[str] = "w"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Ищет в файле все совпадения с регулярным выражением."
EPILOG_SPRAVKI: Final[str] = (
    "Паттерн лучше брать в кавычки, иначе терминал съест половину скобок."
)
STROKA_HODA_RABOTY: Final[str] = "Запускаю регулярку, надеюсь, она не жадная..."


def skompilirovat_pattern(tekst_patterna: str) -> re.Pattern[str]:
    """Компилирует регулярное выражение, сообщая об ошибке в нем.

    Args:
        tekst_patterna: Текст регулярного выражения.

    Returns:
        Скомпилированный шаблон, готовый к поиску.

    Raises:
        argparse.ArgumentTypeError: Если в регулярном выражении есть ошибка.
    """
    try:
        return re.compile(tekst_patterna)
    except re.error as oshibka_patterna:
        raise argparse.ArgumentTypeError(
            f"регулярное выражение '{tekst_patterna}' сломано: "
            f"{oshibka_patterna}, даже регулярка не понимает, что вы имели "
            "в виду"
        ) from None


def naiti_sovpadeniya(
    tekst_faila: str, regulyarnoe_vyrazhenie: re.Pattern[str]
) -> list[str]:
    """Возвращает все непустые совпадения с выражением целиком.

    Args:
        tekst_faila: Текст, в котором ищутся совпадения.
        regulyarnoe_vyrazhenie: Скомпилированный шаблон поиска.

    Returns:
        Список совпадений целиком в порядке появления, без пустых.
    """
    return [
        sovpadenie.group()
        for sovpadenie in regulyarnoe_vyrazhenie.finditer(tekst_faila)
        if sovpadenie.group()
    ]


def zapisat_sovpadeniya(put_vyvoda: str, spisok_sovpadenii: list[str]) -> None:
    """Записывает совпадения в файл по одному в строке.

    Args:
        put_vyvoda: Путь к выходному файлу.
        spisok_sovpadenii: Совпадения, которые нужно записать.

    Raises:
        FileNotFoundError: Если папки для выходного файла не существует.
    """
    tekst_zapisi = "".join(
        f"{zapis}{KONETS_STROKI}" for zapis in spisok_sovpadenii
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
        "pattern",
        type=skompilirovat_pattern,
        metavar="PATTERN",
        help="регулярное выражение для поиска",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        required=True,
        help="файл, в котором ищутся совпадения",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        help="файл для найденных совпадений, без него вывод идет в терминал",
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
            "регулярка без текста как сыщик без улик"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_sovpadeniya = naiti_sovpadeniya(
        soderzhimoe,
        argumenty.pattern,
    )
    if argumenty.vykhodnoi_fail is None:
        for sovpadenie_vyvoda in naidennye_sovpadeniya:
            print(sovpadenie_vyvoda)
    else:
        try:
            zapisat_sovpadeniya(
                argumenty.vykhodnoi_fail, naidennye_sovpadeniya
            )
        except FileNotFoundError:
            parser.error(
                f"папки для файла {argumenty.vykhodnoi_fail} не существует, "
                "совпадениям негде переночевать"
            )
        print(f"Совпадения записаны в файл {argumenty.vykhodnoi_fail}.")
    print(f"Найдено совпадений: {len(naidennye_sovpadeniya)}")
