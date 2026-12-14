#!/usr/bin/env python3

MIN_RANDOM = -100
MAX_RANDOM = 100
DIVISOR_1 = 3
DIVISOR_2 = 9
ABS_THRESHOLD = 20
NUMBERS_COUNT = 20

if __name__ == '__main__':
    print(f"Введите {NUMBERS_COUNT} чисел через пробел (в диапазоне от {MIN_RANDOM} до {MAX_RANDOM}):")

    text = input().strip()
    parts = text.split()

    numbers = []
    for p in parts:
        try:
            num = int(p)
            if MIN_RANDOM <= num <= MAX_RANDOM:
                numbers.append(num)
            else:
                print(f"Ошибка: Число {num} вне диапазона от {MIN_RANDOM} до {MAX_RANDOM}. Пропущено.")
        except ValueError:
            print(f"Ошибка: '{p}' не является целым числом. Пропущено.")

    if len(numbers) < NUMBERS_COUNT:
        print(
            f"\nВнимание: вы ввели только {len(numbers)} корректных чисел из {NUMBERS_COUNT}. Расчет будет произведен для них.")

    print(f"\nИсходный список: {numbers}\n")

    div_3_not_9 = list(filter(lambda x: x % DIVISOR_1 == 0 and x % DIVISOR_2 != 0, numbers))
    print(f"Делятся на 3, но не на 9: {div_3_not_9} (Длина: {len(div_3_not_9)})")

    abs_gt_20 = list(filter(lambda x: abs(x) > ABS_THRESHOLD, numbers))
    print(f"Модуль больше 20: {abs_gt_20} (Длина: {len(abs_gt_20)})")

    both_conditions = list(
        filter(lambda x: (x % DIVISOR_1 == 0 and x % DIVISOR_2 != 0) and abs(x) > ABS_THRESHOLD, numbers))
    print(f"Оба условия: {both_conditions} (Длина: {len(both_conditions)})")
