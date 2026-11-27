# Дан список размера N и целые числа K и L (1 < K < L < N). Найти сумму элементов
# списка с номерами от K до L включительно.

import random

def get_int(text, low, high=1000):
    while True:
        try:
            x = int(input(text))
            if low <= x <= high:
                return x
            print("Ошибка: неверное значение.")
        except ValueError:
            print("Ошибка: введите целое число.")

def sum_range(lst, k, l):
    return sum(lst[k - 1 : l])

n = get_int("Введите N (>= 4): ", 4)
k = get_int("Введите K (1 < K < N - 1): ", 2, n - 2)
l = get_int("Введите L (K < L < N): ", k + 1, n - 1)

lst = [random.randint(1, 20) for _ in range(n)]
print("Список:", lst)
print("Сумма от K до L:", sum_range(lst, k, l))