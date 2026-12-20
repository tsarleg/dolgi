import random
from time import perf_counter

random.seed(42)
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random": BASE,
    "B_sorted": sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly": None,
    "E_dups": [random.randint(0, 49) for _ in range(5000)]
}

D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]
DATA["D_nearly"] = D





# 1 пузырьковая сортировка
def bubble_sort(a):
    a = a.copy()
    n = len(a)
    cmp_count = 0
    swap_count = 0

    for i in range(n - 1):
        for j in range(n - 1 - i):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1

    return a, cmp_count, swap_count


# 2.1 флаг раннего выхода
def bubble_sort_flag(a):
    a = a.copy()
    n = len(a)
    cmp_count = 0
    swap_count = 0

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                swapped = True

        if swapped == False:
            break

    return a, cmp_count, swap_count


# 2.2 граница последнего обмена
def bubble_sort_last(a):
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    end = len(a) - 1

    while end > 0:
        last = 0

        for j in range(end):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                last = j

        end = last

    return a, cmp_count, swap_count


# проверка

def main():
    n = len(BASE)
    ex = n * (n - 1) // 2
    base = {}

    print("пузырьковая сортировка")
    print("Ожидаемое число сравнений:", ex)
    print("Набор | Сравнения | Обмены | Время, с | Проверка | Совпало с формулой")

    for name in DATA:
        a = DATA[name]

        start = perf_counter()
        result, cmp_count, swap_count = bubble_sort(a)
        elapsed = perf_counter() - start

        base[name] = (cmp_count, swap_count, elapsed)
        print(name, cmp_count, swap_count, round(elapsed, 6),
              result == sorted(a), cmp_count == ex, sep=" | ")

    print("\n флаг раннего выхода")
    print("Набор | Сравн. баз. | Сравн. мод. | Обм. баз. | Обм. мод. | Время баз. | Время мод. | Проверка")

    for name in DATA:
        a = DATA[name]

        start = perf_counter()
        result, cmp_count, swap_count = bubble_sort_flag(a)
        elapsed = perf_counter() - start

        base_cmp, base_swap, base_time = base[name]
        print(name, base_cmp, cmp_count, base_swap, swap_count,
              round(base_time, 6), round(elapsed, 6), result == sorted(a), sep=" | ")

    print("\n граница последнего обмена")
    print("Набор | Сравн. баз. | Сравн. мод. | Обм. баз. | Обм. мод. | Время баз. | Время мод. | Проверка")

    for name in DATA:
        a = DATA[name]

        start = perf_counter()
        result, cmp_count, swap_count = bubble_sort_last(a)
        elapsed = perf_counter() - start

        base_cmp, base_swap, base_time = base[name]
        print(name, base_cmp, cmp_count, base_swap, swap_count,
              round(base_time, 6), round(elapsed, 6), result == sorted(a), sep=" | ")


main()
