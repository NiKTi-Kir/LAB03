#!/usr/bin/env python3
"""Поиск строк файла, в которых встречается заданное слово.

Слово ищется целиком и без учета регистра. Найденные строки записываются
в выходной файл, а если он не указан, печатаются в терминал. В конце
выводится количество найденных строк.

Пример запуска:
    ./task02.py кот --vkhodnoi-fail tekst.txt --vykhodnoi-fail koty.txt
"""

import argparse
import re
from typing import Final

PATTERN_ODNOGO_SLOVA: Final[re.Pattern[str]] = re.compile(r"\S+")
"""Одно слово: один или больше символов подряд без пробелов."""
KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_ZAPISI: Final[str] = "w"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Находит в файле строки, в которых встречается слово."
EPILOG_SPRAVKI: Final[str] = (
    "Регистр не важен: КОТ, кот и КоТ для программы одно и то же животное."
)
STROKA_HODA_RABOTY: Final[str] = (
    "Читаю файл с лупой в руке, слово от меня не спрячется..."
)


def proverit_slovo(tekst_slova: str) -> str:
    """Проверяет, что передано ровно одно слово без пробелов.

    Args:
        tekst_slova: Слово из командной строки.

    Returns:
        То же слово без изменений, если проверка пройдена.

    Raises:
        argparse.ArgumentTypeError: Если строка пустая или в ней есть пробелы.
    """
    if PATTERN_ODNOGO_SLOVA.fullmatch(tekst_slova) is None:
        raise argparse.ArgumentTypeError(
            "нужно ровно одно слово без пробелов, "
            f"а вы ввели: '{tekst_slova}', "
            "программа ищет слова, а не целые сочинения"
        )
    return tekst_slova


def otobrat_stroki_so_slovom(
    tekst_faila: str, iskomoe_slovo: str
) -> list[str]:
    """Возвращает строки, где слово стоит целиком, без учета регистра.

    Args:
        tekst_faila: Текст, разбиваемый на строки.
        iskomoe_slovo: Слово, которое нужно найти.

    Returns:
        Список строк текста, содержащих слово, в исходном порядке.
    """
    pattern_slova = re.compile(
        rf"(?<!\w){re.escape(iskomoe_slovo)}(?!\w)", re.IGNORECASE
    )
    return [
        stroka
        for stroka in tekst_faila.splitlines()
        if pattern_slova.search(stroka)
    ]


def zapisat_stroki(put_vyvoda: str, spisok_strok: list[str]) -> None:
    """Записывает строки в файл, каждую с новой строки.

    Args:
        put_vyvoda: Путь к выходному файлу.
        spisok_strok: Строки, которые нужно записать.

    Raises:
        FileNotFoundError: Если папки для выходного файла не существует.
    """
    tekst_zapisi = "".join(f"{zapis}{KONETS_STROKI}" for zapis in spisok_strok)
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
        "slovo",
        type=proverit_slovo,
        help="слово, которое ищется в файле",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        required=True,
        help="файл, в котором ищется слово",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        help="файл для найденных строк, без него вывод идет в терминал",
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
            "в пустоте слова не водятся"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_stroki = otobrat_stroki_so_slovom(
        soderzhimoe,
        argumenty.slovo,
    )
    if argumenty.vykhodnoi_fail is None:
        for stroka_vyvoda in naidennye_stroki:
            print(stroka_vyvoda)
    else:
        try:
            zapisat_stroki(argumenty.vykhodnoi_fail, naidennye_stroki)
        except FileNotFoundError:
            parser.error(
                f"папки для файла {argumenty.vykhodnoi_fail} не существует, "
                "найденные строки останутся бездомными"
            )
        print(f"Строки записаны в файл {argumenty.vykhodnoi_fail}.")
    print(
        f"Найдено строк со словом '{argumenty.slovo}': {len(naidennye_stroki)}"
    )
