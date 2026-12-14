#!/usr/bin/env python3
"""Поиск в файле чисел, телефонов, доменных имен и ссылок.

Режимы поиска digits, phones, domains и urls можно указывать в любом
сочетании. Найденное оформляется блоками по режимам и записывается
в выходной файл, а если он не указан, печатается в терминал. В конце
выводится количество найденных значений каждого типа.

Пример запуска:
    ./task05.py phones urls --vkhodnoi-fail tekst.txt --vykhodnoi-fail o.txt
"""

import argparse
import re
from typing import Final

REZHIM_CHISEL: Final[str] = "digits"
REZHIM_TELEFONOV: Final[str] = "phones"
REZHIM_DOMENOV: Final[str] = "domains"
REZHIM_SSYLOK: Final[str] = "urls"
PATTERNY_REZHIMOV: Final[dict[str, re.Pattern[str]]] = {
    REZHIM_CHISEL: re.compile(r"(?<![\w.)])-?\d+(?:\.\d+)?(?!\w)"),
    REZHIM_TELEFONOV: re.compile(
        r"(?<![\w+-])"
        r"(?:\+7\d{10}"
        r"|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}"
        r"|\d{2}-\d{2}-\d{2}"
        r"|\d{6})"
        r"(?![\w-])"
    ),
    REZHIM_DOMENOV: re.compile(
        r"(?<![\w.-])(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}(?![\w@-])"
    ),
    REZHIM_SSYLOK: re.compile(r"https?://[^\s<>\"']*[^\s<>\"'.,;:!?)\]]"),
}
"""Регулярные выражения для каждого режима поиска.

digits: целые и дробные числа, в том числе отрицательные.
phones: номера +7XXXXXXXXXX, +7-(XXX)-XXX-XX-XX, XX-XX-XX и XXXXXX.
domains: доменные имена из латиницы, кроме части email-адреса до собачки.
urls: ссылки с http:// или https://, без знака препинания в конце.
"""
NAZVANIYA_REZHIMOV: Final[dict[str, str]] = {
    REZHIM_CHISEL: "Числа",
    REZHIM_TELEFONOV: "Телефонные номера",
    REZHIM_DOMENOV: "Доменные имена",
    REZHIM_SSYLOK: "Ссылки",
}
KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_ZAPISI: Final[str] = "w"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Находит в файле числа, телефоны, домены и ссылки."
EPILOG_SPRAVKI: Final[str] = (
    "Режимы можно перечислить через пробел, программа справится со всеми, "
    "но кофе ей никто не предложил."
)
STROKA_HODA_RABOTY: Final[str] = "Раскладываю находки по полочкам, как в аптеке..."


def proverit_rezhim(tekst_rezhima: str) -> str:
    """Проверяет, что режим один из: digits, phones, domains, urls.

    Args:
        tekst_rezhima: Режим поиска из командной строки.

    Returns:
        Тот же режим без изменений, если он допустимый.

    Raises:
        argparse.ArgumentTypeError: Если такого режима нет.
    """
    if tekst_rezhima not in PATTERNY_REZHIMOV:
        raise argparse.ArgumentTypeError(
            f"режима '{tekst_rezhima}' не существует, выберите из: "
            f"{', '.join(PATTERNY_REZHIMOV)}, искать единорогов программа "
            "пока не обучена"
        )
    return tekst_rezhima


def naiti_po_rezhimam(
    tekst_faila: str, vybrannye_rezhimy: list[str]
) -> dict[str, list[str]]:
    """Возвращает найденные значения по каждому режиму без повторов.

    Args:
        tekst_faila: Текст, в котором ведется поиск.
        vybrannye_rezhimy: Режимы поиска, повторы учитываются один раз.

    Returns:
        Словарь, где ключ это режим, а значение это список найденного
        в порядке появления. Порядок ключей совпадает с порядком режимов.
    """
    return {
        rezhim: PATTERNY_REZHIMOV[rezhim].findall(tekst_faila)
        for rezhim in dict.fromkeys(vybrannye_rezhimy)
    }


def oformit_naidennoe(naidennoe_po_rezhimam: dict[str, list[str]]) -> str:
    """Собирает текст отчета: заголовок каждого режима и значения под ним.

    Args:
        naidennoe_po_rezhimam: Словарь режимов и найденных для них значений.

    Returns:
        Текст отчета, где у каждого режима есть заголовок с количеством,
        под ним значения по одному в строке, а блоки разделены пустой строкой.
    """
    bloki_otcheta = [
        KONETS_STROKI.join(
            (
                (
                    f"=== {NAZVANIYA_REZHIMOV[nazvanie_rezhima]} "
                    f"({len(znacheniya)}) ==="
                ),
                *znacheniya,
            )
        )
        for nazvanie_rezhima, znacheniya in naidennoe_po_rezhimam.items()
    ]
    return f"{(KONETS_STROKI * 2).join(bloki_otcheta)}{KONETS_STROKI}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument(
        "rezhimy",
        nargs="+",
        type=proverit_rezhim,
        metavar="{digits,phones,domains,urls}",
        help="что искать: digits, phones, domains и/или urls",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        required=True,
        help="файл, в котором ищутся значения",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        help="файл для найденных значений, без него вывод идет в терминал",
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
            "раскладывать по полочкам нечего"
        )
    except (OSError, UnicodeDecodeError) as oshibka_chteniya:
        parser.error(
            f"не удалось прочитать файл {argumenty.vkhodnoi_fail}: "
            f"{oshibka_chteniya}, файл явно что-то скрывает"
        )
    print(STROKA_HODA_RABOTY)
    naidennoe = naiti_po_rezhimam(soderzhimoe, argumenty.rezhimy)
    otchet = oformit_naidennoe(naidennoe)
    if argumenty.vykhodnoi_fail is None:
        print(otchet, end="")
    else:
        try:
            with open(
                argumenty.vykhodnoi_fail,
                REZHIM_ZAPISI,
                encoding=KODIROVKA_FAILOV,
            ) as potok_zapisi:
                potok_zapisi.write(otchet)
        except OSError as oshibka_zapisi:
            parser.error(
                f"не удалось записать файл {argumenty.vykhodnoi_fail}: "
                f"{oshibka_zapisi}, бумага кончилась"
            )
        print(f"Находки записаны в файл {argumenty.vykhodnoi_fail}.")
    for rezhim_itoga, znacheniya_itoga in naidennoe.items():
        print(
            f"{NAZVANIYA_REZHIMOV[rezhim_itoga]}: "
            f"найдено {len(znacheniya_itoga)}"
        )
