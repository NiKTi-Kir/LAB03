#!/usr/bin/env python3

DISCOUNT_MULTIPLIER = 100

if __name__ == '__main__':
    products = [
        {"name": "Laptop", "price": 89990, "discount": 10},
        {"name": "Mouse", "price": 2490, "discount": 15},
        {"name": "Keyboard", "price": 5490, "discount": 0},
        {"name": "Monitor", "price": 27990, "discount": 25},
    ]

    print("Базовый список товаров загружен.")
    print("Добавьте свой товар (или нажмите Enter, чтобы пропустить и перейти к расчету).")

    while True:
        name = input("\nНазвание товара: ").strip()
        if not name:
            break

        try:
            price = float(input("Цена: ").strip())
            discount = float(input("Скидка (%): ").strip())

            products.append({
                "name": name,
                "price": price,
                "discount": discount
            })
            print(f"Товар '{name}' успешно добавлен.")

        except ValueError:
            print("Ошибка: Цена и скидка должны быть числами. Попробуйте еще раз.")

    print("\nИтоговый список (с учетом скидки):")

    final_prices_lambda = lambda p: {
        **p,
        "final_price": p["price"] * (1 - p["discount"] / DISCOUNT_MULTIPLIER)
    }

    updated_products = list(map(final_prices_lambda, products))
    sorted_products = sorted(updated_products, key=lambda p: p["final_price"])

    for p in sorted_products:
        print(f"{p['name']}: {p['final_price']:.2f} руб. (Скидка: {p['discount']}%)")
