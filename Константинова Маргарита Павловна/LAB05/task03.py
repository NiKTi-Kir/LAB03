#!/usr/bin/env python3

import argparse
from typing import Final

PORYADOK_PO_VOZRASTANIYU: Final[str] = "asc"
PORYADOK_PO_UBYVANIYU: Final[str] = "desc"
PORYADOK_BEZ_SORTIROVKI: Final[str] = "none"
DOPUSTIMYE_PORYADKI: Final[tuple[str, str, str]] = (
    PORYADOK_PO_VOZRASTANIYU,
    PORYADOK_PO_UBYVANIYU,
    PORYADOK_BEZ_SORTIROVKI,
)
MINIMALNAYA_DOPUSTIMAYA_DLINA: Final[int] = 0
MINIMALNAYA_DLINA_PO_UMOLCHANIYU: Final[int] = 0
RAZDELITEL_SPISKA: Final[str] = ", "
OPISANIE_PROGRAMMY: Final[str] = "Выводит переданные строки с фильтрами и сортировкой."
EPILOG_SPRAVKI: Final[str] = "Пустой ввод считается неуважением к программе."
SOOBSHCHENIE_PUSTOGO_SPISKA: Final[str] = \
    "вы не передали ни одной строки, а придумывать их за вас " \
    "программа не умеет, напишите их после названия скрипта, " \
    "например: task03.py яблоко груша"


def proverit_minimalnuyu_dlinu(tekst_dliny: str) -> int:
    """Преобразует текст из командной строки в минимальную длину строки.

    Args:
        tekst_dliny: Значение аргумента --min-dlina в виде строки.

    Returns:
        Целое число, не меньшее MINIMALNAYA_DOPUSTIMAYA_DLINA.

    Raises:
        argparse.ArgumentTypeError: Если строка не является целым числом
            или число отрицательное.
    """
    try:
        dlina_filtra = int(tekst_dliny)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"длина должна быть целым числом, а вы ввели: {tekst_dliny}, "
            "буквы мерить дробями пока не научились"
        ) from None
    if dlina_filtra < MINIMALNAYA_DOPUSTIMAYA_DLINA:
        raise argparse.ArgumentTypeError(
            f"длина не может быть отрицательной, а вы ввели: {tekst_dliny}, "
            "строки с минус одной буквой в природе не встречаются"
        )
    return dlina_filtra


def proverit_poryadok(tekst_poryadka: str) -> str:
    """Проверяет порядок сортировки и сообщает об ошибке понятным текстом.

    Args:
        tekst_poryadka: Значение аргумента --sort в виде строки.

    Returns:
        Та же строка, если она входит в DOPUSTIMYE_PORYADKI.

    Raises:
        argparse.ArgumentTypeError: Если порядок сортировки не из допустимых.
    """
    if tekst_poryadka not in DOPUSTIMYE_PORYADKI:
        spisok_poryadkov = RAZDELITEL_SPISKA.join(DOPUSTIMYE_PORYADKI)
        raise argparse.ArgumentTypeError(
            f"порядок сортировки '{tekst_poryadka}' не существует, "
            f"выберите один из: {spisok_poryadkov}, "
            "творческий подход к сортировке тут не оценят"
        )
    return tekst_poryadka


def otobrat_stroki(
    ishodnye_stroki: list[str],
    tolko_unikalnye: bool,
    minimalnaya_dlina: int,
    poryadok_sortirovki: str,
) -> list[str]:
    """Применяет фильтры по уникальности и длине, затем сортирует строки.

    Args:
        ishodnye_stroki: Строки, переданные пользователем.
        tolko_unikalnye: Оставить только первое вхождение каждой строки.
        minimalnaya_dlina: Оставить строки длиной не меньше этого значения.
        poryadok_sortirovki: Одно из значений DOPUSTIMYE_PORYADKI.

    Returns:
        Новый список строк после фильтрации и сортировки.
    """
    if tolko_unikalnye:
        uporyadochennye_klyuchi = dict.fromkeys(ishodnye_stroki)
        otobrannye = list(uporyadochennye_klyuchi)
    else:
        otobrannye = ishodnye_stroki
    otobrannye = [
        element for element in otobrannye if len(element) >= minimalnaya_dlina
    ]
    if poryadok_sortirovki == PORYADOK_BEZ_SORTIROVKI:
        return otobrannye
    po_ubyvaniyu = poryadok_sortirovki == PORYADOK_PO_UBYVANIYU
    return sorted(otobrannye, reverse=po_ubyvaniyu)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument("stroki", nargs="*", help="строки для обработки")
    parser.add_argument(
        "--kolichestvo",
        action="store_true",
        help="вывести только количество строк после применения фильтров",
    )
    parser.add_argument(
        "--unikalnye",
        action="store_true",
        help="оставить только уникальные строки",
    )
    parser.add_argument(
        "--min-dlina",
        type=proverit_minimalnuyu_dlinu,
        default=MINIMALNAYA_DLINA_PO_UMOLCHANIYU,
        help="оставить строки длиной не меньше указанного значения",
    )
    parser.add_argument(
        "--sort",
        type=proverit_poryadok,
        default=PORYADOK_BEZ_SORTIROVKI,
        metavar="{asc,desc,none}",
        help="порядок сортировки: asc, desc или none",
    )
    argumenty = parser.parse_args()
    if not argumenty.stroki:
        parser.error(SOOBSHCHENIE_PUSTOGO_SPISKA)
    otobrannye_stroki = otobrat_stroki(
        argumenty.stroki,
        argumenty.unikalnye,
        argumenty.min_dlina,
        argumenty.sort,
    )
    if argumenty.kolichestvo:
        kolichestvo_strok = len(otobrannye_stroki)
        print(kolichestvo_strok)
    else:
        for stroka_vyvoda in otobrannye_stroki:
            print(stroka_vyvoda)
