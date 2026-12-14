#!/usr/bin/env python3
"""Отбор строк лог-файла за указанную дату.

Дата передается в формате YYYY-MM-DD. Найденные строки записываются
в выходной файл, а если он не указан, печатаются в терминал. В конце
выводится количество найденных строк.

Пример запуска:
    ./task03.py 2026-11-25 --vkhodnoi-fail server.log --vykhodnoi-fail den.log
"""

import argparse
import re
from datetime import date
from typing import Final

PATTERN_FORMATA_DATY: Final[re.Pattern[str]] = re.compile(r"\d{4}-\d{2}-\d{2}")
"""Формат даты YYYY-MM-DD: четыре цифры, дефис, две цифры, дефис, две цифры."""
KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_ZAPISI: Final[str] = "w"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Отбирает из лог-файла строки за указанную дату."
EPILOG_SPRAVKI: Final[str] = (
    "Дата строго в формате YYYY-MM-DD: машина времени понимает только его."
)
STROKA_HODA_RABOTY: Final[str] = "Листаю лог назад во времени, держитесь крепче..."


def proverit_datu(tekst_daty: str) -> str:
    """Проверяет, что дата записана как YYYY-MM-DD и существует в календаре.

    Args:
        tekst_daty: Дата из командной строки.

    Returns:
        Та же дата строкой, если обе проверки пройдены.

    Raises:
        argparse.ArgumentTypeError: Если формат неверный или такого дня нет.
    """
    if PATTERN_FORMATA_DATY.fullmatch(tekst_daty) is None:
        raise argparse.ArgumentTypeError(
            "дата должна быть в формате YYYY-MM-DD, "
            f"а вы ввели: {tekst_daty}, "
            "по такому календарю программа жить отказывается"
        )
    try:
        date.fromisoformat(tekst_daty)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"даты {tekst_daty} не бывает в календаре, "
            "формат правильный, а вот день выдуманный"
        ) from None
    return tekst_daty


def otobrat_stroki_za_datu(tekst_loga: str, nuzhnaya_data: str) -> list[str]:
    """Возвращает строки лога, в которых встречается указанная дата.

    Args:
        tekst_loga: Текст лог-файла, разбиваемый на строки.
        nuzhnaya_data: Дата в формате YYYY-MM-DD.

    Returns:
        Список строк лога с этой датой в исходном порядке.
    """
    pattern_daty = re.compile(rf"(?<!\d){re.escape(nuzhnaya_data)}(?!\d)")
    return [
        stroka
        for stroka in tekst_loga.splitlines()
        if pattern_daty.search(stroka)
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
        "data",
        type=proverit_datu,
        metavar="YYYY-MM-DD",
        help="дата, строки за которую нужно найти",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        required=True,
        help="лог-файл, в котором ищутся строки",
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
            f"лог-файл не найден: {argumenty.vkhodnoi_fail}, "
            "у этой истории даже нет летописи"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_stroki = otobrat_stroki_za_datu(
        soderzhimoe,
        argumenty.data,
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
                "архив для найденных строк еще не построили"
            )
        print(f"Строки записаны в файл {argumenty.vykhodnoi_fail}.")
    print(f"Найдено строк за {argumenty.data}: {len(naidennye_stroki)}")
