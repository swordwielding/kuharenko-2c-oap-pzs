# Дан список размера N, все элементы которого, кроме последнего, упорядочены по
# возрастанию. Сделать список упорядоченным, переместив последний элемент на новую позицию.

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

def move_last(lst):
    i = len(lst) - 1
    while i > 0 and lst[i] < lst[i - 1]:
        lst[i], lst[i - 1] = lst[i - 1], lst[i]
        i -= 1
    return lst

n = get_int("Введите N (>= 2): ", 2)
lst = sorted([random.randint(1, 50) for _ in range(n - 1)]) + [random.randint(1, 50)]

print("Исходный список:", lst)
print("Упорядоченный список:", move_last(lst))