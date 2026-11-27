# Дан целочисленный список размера N. Найти количество различных элементов в
# данном списке.

import random

def get_int(text, low):
    while True:
        try:
            x = int(input(text))
            if x >= low:
                return x
            print("Ошибка: неверное значение.")
        except ValueError:
            print("Ошибка: введите целое число.")

def count_unique(lst):
    return len(set(lst))

n = get_int("Введите N (> 0): ", 1)
lst = [random.randint(0, 10) for _ in range(n)]

print("Список:", lst)
print("Различных элементов:", count_unique(lst))