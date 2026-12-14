#!/usr/bin/env python3

import argparse
from typing import Final

MINIMALNYI_VOZRAST: Final[int] = 0
MAKSIMALNYI_VOZRAST: Final[int] = 120
PRIVETSTVIE: Final[str] = "Уважаемый(ая)"
PODPIS_VOZRASTA: Final[str] = ", возраст: "
PROBEL: Final[str] = " "
OPISANIE_PROGRAMMY: Final[str] = "Выводит имя пользователя, при желании с возрастом."
EPILOG_SPRAVKI: Final[str] = \
    f"Возраст от {MINIMALNYI_VOZRAST} до {MAKSIMALNYI_VOZRAST}: " \
    "дальше программа вам не поверит."


def proverit_vozrast(tekst_vozrasta: str) -> int:
    """Преобразует текст из командной строки в возраст и проверяет его диапазон.

    Args:
        tekst_vozrasta: Значение аргумента --vozrast в виде строки.

    Returns:
        Возраст в виде целого числа от MINIMALNYI_VOZRAST до MAKSIMALNYI_VOZRAST.

    Raises:
        argparse.ArgumentTypeError: Если строка не является целым числом
            или число выходит за допустимый диапазон. argparse сам превращает
            это исключение в сообщение об ошибке и завершает программу с кодом 2.
    """
    try:
        vozrast_chislo = int(tekst_vozrasta)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"возраст должен быть целым числом, а вы ввели: {tekst_vozrasta}, "
            "программа такого возраста не знает"
        ) from None
    if not MINIMALNYI_VOZRAST <= vozrast_chislo <= MAKSIMALNYI_VOZRAST:
        raise argparse.ArgumentTypeError(
            f"возраст должен быть от {MINIMALNYI_VOZRAST} "
            f"до {MAKSIMALNYI_VOZRAST}, а вы ввели: {vozrast_chislo}, "
            "программа в такое долголетие (или младенчество) не верит"
        )
    return vozrast_chislo


def sobrat_soobshchenie(
    imya_gostya: str,
    vozrast_gostya: int | None,
    nuzhno_privetstvie: bool,
) -> str:
    """Собирает строку с именем, возрастом при наличии и приветствием.

    Args:
        imya_gostya: Имя пользователя.
        vozrast_gostya: Возраст пользователя или None, если он не указан.
        nuzhno_privetstvie: Нужно ли начинать строку со слов PRIVETSTVIE.

    Returns:
        Готовая строка для вывода на экран.
    """
    soobshchenie = imya_gostya
    if vozrast_gostya is not None:
        soobshchenie = f"{soobshchenie}{PODPIS_VOZRASTA}{vozrast_gostya}"
    if nuzhno_privetstvie:
        soobshchenie = f"{PRIVETSTVIE}{PROBEL}{soobshchenie}"
    return soobshchenie


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument("imya", help="имя пользователя")
    parser.add_argument(
        "--vozrast",
        type=proverit_vozrast,
        help=f"возраст, целое число от {MINIMALNYI_VOZRAST} до {MAKSIMALNYI_VOZRAST}",
    )
    parser.add_argument(
        "--privetstvie",
        action="store_true",
        help="начать вывод со слов «Уважаемый(ая)»",
    )
    argumenty = parser.parse_args()
    itogovoe_soobshchenie = sobrat_soobshchenie(
        argumenty.imya, argumenty.vozrast, argumenty.privetstvie
    )
    print(itogovoe_soobshchenie)
