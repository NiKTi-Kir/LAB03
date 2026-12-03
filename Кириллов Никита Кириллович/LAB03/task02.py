#!/usr/bin/env python3
# -*- coding: utf-8 -*-

NAME_WIDTH = 10
PRICE_WIDTH = 7
DISCOUNT_WIDTH = 3
FINAL_PRICE_WIDTH = 9
FINAL_PRICE_DECIMALS = 2
ROUND_DIGITS = 2
HEADER_SORTED = "Итоговый список (отсортирован по final_price):"
HEADER_ORIGINAL = "\nИсходные products не изменены:"


def add_final_price(products):
    """
    Возвращает новый список товаров с добавленным полем "final_price".

    Формула: final_price = price × (1 − discount / 100).

    Args:
        products (list[dict]): Список словарей с ключами "name", "price", "discount".

    Returns:
        list[dict]: Новый список словарей с добавленным ключом "final_price".
    """
    return [
        {
            **p,
            "final_price": round(p["price"] * (1 - p["discount"] / 100), ROUND_DIGITS),
        }
        for p in products
    ]


def sort_by_final_price(products):
    """
    Сортирует товары по возрастанию final_price.

    Args:
        products (list[dict]): Список словарей, содержащих ключ "final_price".

    Returns:
        list[dict]: Новый отсортированный список словарей.
    """
    return sorted(products, key=lambda p: p["final_price"])


def print_products(products):
    """
    Выводит список товаров в табличном формате.

    Args:
        products (list[dict]): Список словарей с ключами "name", "price", "discount", "final_price".
    """
    for p in products:
        print(
            f'{p["name"]:<{NAME_WIDTH}} price={p["price"]:>{PRICE_WIDTH}}  '
            f'discount={p["discount"]:>{DISCOUNT_WIDTH}}%  '
            f'final_price={p["final_price"]:>{FINAL_PRICE_WIDTH}.{FINAL_PRICE_DECIMALS}f}'
        )


if __name__ == "__main__":

    products = [
        {"name": "Laptop", "price": 89990, "discount": 10},
        {"name": "Mouse", "price": 2490, "discount": 15},
        {"name": "Keyboard", "price": 5490, "discount": 0},
        {"name": "Monitor", "price": 27990, "discount": 25},
    ]

    with_final = add_final_price(products)
    sorted_products = sort_by_final_price(with_final)

    print(HEADER_SORTED)
    print_products(sorted_products)

    print(HEADER_ORIGINAL)
    for p in products:
        print(p)
        
