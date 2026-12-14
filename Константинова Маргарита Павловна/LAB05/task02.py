#!/usr/bin/env python3

import argparse
from collections.abc import Callable
from typing import Final

SLOZHENIE: Final[str] = "add"
VYCHITANIE: Final[str] = "sub"
UMNOZHENIE: Final[str] = "mul"
DELENIE: Final[str] = "div"
OPERATSII: Final[dict[str, Callable[[float, float], float]]] = {
    SLOZHENIE: lambda slagaemoe1, slagaemoe2: slagaemoe1 + slagaemoe2,
    VYCHITANIE: lambda umenshaemoe, vychitaemoe: umenshaemoe - vychitaemoe,
    UMNOZHENIE: lambda mnozhimoe, mnozhitel: mnozhimoe * mnozhitel,
    DELENIE: lambda delimoe, delitel: delimoe / delitel,
}
SIMVOLY_OPERATSII: Final[dict[str, str]] = {
    SLOZHENIE: "+",
    VYCHITANIE: "-",
    UMNOZHENIE: "*",
    DELENIE: "/",
}
MINIMALNAYA_TOCHNOST: Final[int] = 0
TOCHNOST_PO_UMOLCHANIYU: Final[int] = 2
KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_DOZAPISI: Final[str] = "a"
KONETS_STROKI: Final[str] = "\n"
RAZDELITEL_SPISKA: Final[str] = ", "
OPISANIE_PROGRAMMY: Final[str] = "Выполняет арифметическую операцию над двумя числами."
EPILOG_SPRAVKI: Final[str] = "Делить на ноль нельзя: математика против, программа тоже."
SOOBSHCHENIE_DELENIE_NA_NOL: Final[str] = \
    "делить на ноль нельзя, математики такого не прощают, " \
    "а программа тем более: укажите y не равным нулю"
SOOBSHCHENIE_FAIL_BEZ_OPERATSII: Final[str] = \
    "сохранять в файл нечего, потому что операция не указана, " \
    "добавьте --operatsiya, и результат обязательно найдется"
STROKA_HODA_RABOTY: Final[str] = "Считаю, не отвлекайте, у меня тут арифметика..."


def proverit_tochnost(tekst_tochnosti: str) -> int:
    """Преобразует текст из командной строки в количество знаков после запятой.

    Args:
        tekst_tochnosti: Значение аргумента --tochnost в виде строки.

    Returns:
        Целое число знаков после запятой, не меньшее MINIMALNAYA_TOCHNOST.

    Raises:
        argparse.ArgumentTypeError: Если строка не является целым числом
            или число меньше допустимого минимума.
    """
    try:
        chislo_znakov = int(tekst_tochnosti)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "точность должна быть целым числом, "
            f"а вы ввели: {tekst_tochnosti}, дробных знаков у знаков не бывает"
        ) from None
    if chislo_znakov < MINIMALNAYA_TOCHNOST:
        raise argparse.ArgumentTypeError(
            "точность не может быть отрицательной, "
            f"а вы ввели: {chislo_znakov}, знаков меньше нуля не бывает"
        )
    return chislo_znakov


def proverit_operatsiyu(tekst_operatsii: str) -> str:
    """Проверяет, что операция допустимая, и сообщает об ошибке понятным текстом.

    Args:
        tekst_operatsii: Значение аргумента --operatsiya в виде строки.

    Returns:
        Та же строка, если она есть среди ключей словаря OPERATSII.

    Raises:
        argparse.ArgumentTypeError: Если такой операции не существует.
    """
    if tekst_operatsii not in OPERATSII:
        spisok_operatsii = RAZDELITEL_SPISKA.join(OPERATSII)
        raise argparse.ArgumentTypeError(
            f"операции '{tekst_operatsii}' не существует, "
            f"выберите одну из: {spisok_operatsii}, "
            "фантазия в арифметике не приветствуется"
        )
    return tekst_operatsii


def vypolnit_operatsiyu(
    nazvanie_operatsii: str,
    pervoe_chislo: float,
    vtoroe_chislo: float,
    znakov_posle_zapyatoi: int,
) -> str:
    """Выполняет арифметическую операцию и оформляет ее в виде строки.

    Args:
        nazvanie_operatsii: Ключ операции из словаря OPERATSII: add, sub, mul или div.
        pervoe_chislo: Первый операнд.
        vtoroe_chislo: Второй операнд.
        znakov_posle_zapyatoi: Сколько знаков после запятой оставить в результате.

    Returns:
        Строка вида "2.0 + 3.0 = 5.00" с выражением и результатом.

    Raises:
        ZeroDivisionError: Если выполняется деление и второй операнд равен нулю.
    """
    rezultat = OPERATSII[nazvanie_operatsii](pervoe_chislo, vtoroe_chislo)
    simvol = SIMVOLY_OPERATSII[nazvanie_operatsii]
    return f"{pervoe_chislo} {simvol} {vtoroe_chislo} = " \
        f"{rezultat:.{znakov_posle_zapyatoi}f}"


def dopisat_v_istoriyu(put_k_istorii: str, stroka_zapisi: str) -> None:
    """Дописывает строку в конец файла истории, не трогая прежние записи.

    Args:
        put_k_istorii: Путь к файлу истории. Если файла нет, он будет создан.
        stroka_zapisi: Строка, которую нужно дописать, без символа конца строки.
    """
    with open(
        put_k_istorii, REZHIM_DOZAPISI, encoding=KODIROVKA_FAILOV
    ) as potok_istorii:
        potok_istorii.write(f"{stroka_zapisi}{KONETS_STROKI}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument("x", type=float, help="первое число")
    parser.add_argument("y", type=float, help="второе число")
    parser.add_argument(
        "--operatsiya",
        type=proverit_operatsiyu,
        metavar="{add,sub,mul,div}",
        help="операция: add, sub, mul или div",
    )
    parser.add_argument(
        "--tochnost",
        type=proverit_tochnost,
        default=TOCHNOST_PO_UMOLCHANIYU,
        help="количество знаков после запятой в результате",
    )
    parser.add_argument(
        "--fail",
        help="файл, в конец которого дописывается результат операции",
    )
    argumenty = parser.parse_args()
    if argumenty.operatsiya is None and argumenty.fail is not None:
        parser.error(SOOBSHCHENIE_FAIL_BEZ_OPERATSII)
    if argumenty.operatsiya is None:
        print(argumenty.x, argumenty.y)
    else:
        try:
            stroka_rezultata = vypolnit_operatsiyu(
                argumenty.operatsiya,
                argumenty.x,
                argumenty.y,
                argumenty.tochnost,
            )
        except ZeroDivisionError:
            parser.error(SOOBSHCHENIE_DELENIE_NA_NOL)
        print(STROKA_HODA_RABOTY)
        print(stroka_rezultata)
        if argumenty.fail is not None:
            dopisat_v_istoriyu(argumenty.fail, stroka_rezultata)
            print(
                f"Результат дописан в файл {argumenty.fail}, "
                "прежняя история цела и никуда не делась."
            )
