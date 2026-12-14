#!/usr/bin/env python3

import argparse
from typing import Final

RAZDELITEL_ZAMENY: Final[str] = "="
KLYUCH_STAROE: Final[str] = "staroe"
KLYUCH_NOVOE: Final[str] = "novoe"
KLYUCH_SODERZHIMOE: Final[str] = "soderzhimoe"
KLYUCH_CHISLO_ZAMEN: Final[str] = "chislo_zamen"
NACHALNOE_CHISLO_ZAMEN: Final[int] = 0
KODIROVKA_FAILOV: Final[str] = "utf-8"
REZHIM_CHTENIYA: Final[str] = "r"
REZHIM_SOZDANIYA: Final[str] = "x"
REZHIM_PEREZAPISI: Final[str] = "w"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Копирует содержимое одного файла в другой."
EPILOG_SPRAVKI: Final[str] = "Входной файл должен существовать, " \
    "а выходной должен уметь сопротивляться перезаписи."
STROKA_ZAVERSHENIYA: Final[str] = \
    "Копирование завершено, все байты на месте, кроме замененных."


def razobrat_zamenu(tekst_zameny: str) -> dict[str, str]:
    """Разбивает текст формата OLD=NEW на заменяемую и новую строки.

    Args:
        tekst_zameny: Значение аргумента --replace, например "кот=пес".

    Returns:
        Словарь с двумя ключами: KLYUCH_STAROE хранит заменяемую строку,
        KLYUCH_NOVOE хранит строку, на которую нужно заменить.

    Raises:
        argparse.ArgumentTypeError: Если в тексте нет разделителя
            или заменяемая строка пустая.
    """
    staraya_stroka, razdelitel, novaya_stroka = tekst_zameny.partition(
        RAZDELITEL_ZAMENY
    )
    if not razdelitel or not staraya_stroka:
        raise argparse.ArgumentTypeError(
            "замена должна быть в формате OLD=NEW, "
            f"а вы ввели: {tekst_zameny}, мысли программа читать не умеет"
        )
    return {KLYUCH_STAROE: staraya_stroka, KLYUCH_NOVOE: novaya_stroka}


def prochitat_fail(vkhodnoi_put: str) -> str:
    """Читает весь текстовый файл целиком.

    Args:
        vkhodnoi_put: Путь к читаемому файлу.

    Returns:
        Содержимое файла в виде одной строки.

    Raises:
        FileNotFoundError: Если файла по указанному пути нет.
        IsADirectoryError: Если по указанному пути лежит папка, а не файл.
    """
    with open(
        vkhodnoi_put, REZHIM_CHTENIYA, encoding=KODIROVKA_FAILOV
    ) as potok_chteniya:
        return potok_chteniya.read()


def obrabotat_soderzhimoe(
    ishodnoe_soderzhimoe: str,
    para_zameny: dict[str, str] | None,
    tekst_podvala: str | None,
) -> dict[str, str | int]:
    """Заменяет подстроки и добавляет подвал в конец текста.

    Args:
        ishodnoe_soderzhimoe: Исходный текст файла.
        para_zameny: Словарь с ключами KLYUCH_STAROE и KLYUCH_NOVOE
            или None, если замена не нужна.
        tekst_podvala: Строка для добавления в конец текста или None.

    Returns:
        Словарь с двумя ключами: KLYUCH_SODERZHIMOE хранит итоговый текст,
        KLYUCH_CHISLO_ZAMEN хранит количество выполненных замен.
    """
    itogovoe_soderzhimoe = ishodnoe_soderzhimoe
    chislo_zamen = NACHALNOE_CHISLO_ZAMEN
    if para_zameny is not None:
        zamenyaemoe = para_zameny[KLYUCH_STAROE]
        zamenitel = para_zameny[KLYUCH_NOVOE]
        chislo_zamen = itogovoe_soderzhimoe.count(zamenyaemoe)
        itogovoe_soderzhimoe = itogovoe_soderzhimoe.replace(zamenyaemoe, zamenitel)
    if tekst_podvala is not None:
        if itogovoe_soderzhimoe and not itogovoe_soderzhimoe.endswith(KONETS_STROKI):
            itogovoe_soderzhimoe += KONETS_STROKI
        itogovoe_soderzhimoe += f"{tekst_podvala}{KONETS_STROKI}"
    return {
        KLYUCH_SODERZHIMOE: itogovoe_soderzhimoe,
        KLYUCH_CHISLO_ZAMEN: chislo_zamen,
    }


def zapisat_fail(
    vykhodnoi_put: str, tekst_dlya_zapisi: str, razreshena_perezapis: bool
) -> None:
    """Записывает текст в файл, не затирая существующий без разрешения.

    Args:
        vykhodnoi_put: Путь к выходному файлу.
        tekst_dlya_zapisi: Текст, который нужно записать.
        razreshena_perezapis: Если True, существующий файл перезаписывается,
            иначе файл создается заново и существующий не затрагивается.

    Raises:
        FileExistsError: Если файл уже есть, а перезапись не разрешена.
        FileNotFoundError: Если папки для выходного файла не существует.
    """
    rezhim_zapisi = REZHIM_PEREZAPISI if razreshena_perezapis else REZHIM_SOZDANIYA
    with open(vykhodnoi_put, rezhim_zapisi, encoding=KODIROVKA_FAILOV) as potok_zapisi:
        potok_zapisi.write(tekst_dlya_zapisi)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument(
        "--input",
        dest="vkhodnoi_fail",
        metavar="INPUT",
        required=True,
        help="входной файл",
    )
    parser.add_argument(
        "--output",
        dest="vykhodnoi_fail",
        metavar="OUTPUT",
        required=True,
        help="выходной файл",
    )
    parser.add_argument(
        "--replace",
        dest="zamena",
        type=razobrat_zamenu,
        metavar="OLD=NEW",
        help="заменить все вхождения строки OLD на строку NEW",
    )
    parser.add_argument(
        "--append-footer",
        dest="podval",
        metavar="FOOTER",
        help="строка, которая добавляется в конец выходного файла",
    )
    parser.add_argument(
        "--perezapis",
        action="store_true",
        help="разрешить перезапись существующего выходного файла",
    )
    argumenty = parser.parse_args()
    try:
        ishodnyi_tekst = prochitat_fail(argumenty.vkhodnoi_fail)
    except (FileNotFoundError, IsADirectoryError):
        parser.error(
            f"входной файл не найден: {argumenty.vkhodnoi_fail}, "
            "копировать воздух программа пока не научилась"
        )
    print(
        f"Копирую файл {argumenty.vkhodnoi_fail} "
        f"в файл {argumenty.vykhodnoi_fail}, байты строятся в колонну..."
    )
    rezultat_obrabotki = obrabotat_soderzhimoe(
        ishodnyi_tekst, argumenty.zamena, argumenty.podval
    )
    try:
        zapisat_fail(
            argumenty.vykhodnoi_fail,
            str(rezultat_obrabotki[KLYUCH_SODERZHIMOE]),
            argumenty.perezapis,
        )
    except FileNotFoundError:
        parser.error(
            f"папки для файла {argumenty.vykhodnoi_fail} не существует, "
            "программа умеет копировать файлы, но не строить для них дома"
        )
    except FileExistsError:
        parser.error(
            f"выходной файл {argumenty.vykhodnoi_fail} уже существует, "
            "чтобы перезаписать его, добавьте флаг --perezapis, "
            "без него программа не станет затирать чужие труды"
        )
    print(f"Выполнено замен: {rezultat_obrabotki[KLYUCH_CHISLO_ZAMEN]}")
    print(STROKA_ZAVERSHENIYA)
