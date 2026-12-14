#!/usr/bin/env python3

ZERO = 0
EVEN_DIVISOR = 2

if __name__ == '__main__':
    classify_number = lambda x: (
        "Это строка, а не число!" if not isinstance(x, float))
        else "Нужно целое число" if isinstance(x, float) and not x.is_integer()
        else ("positive even" if x % EVEN_DIVISOR == 0 else "positive odd") if x > ZERO
        else ("negative" if x < ZERO else "zero")
    )

    text = input("Введите числа через пробел:\n").strip()
    parts = text.replace(',', ' ').split()

    print("\nРезультаты:")
    for p in parts:
        try:
            num_f = float(p)
            if num_f.is_integer():
                num = int(num_f)
            else:
                num = num_f
            print(f"{num} -> {classify_number(num)}")
        except ValueError:
            print(f"'{p}' -> {classify_number(p)}")
