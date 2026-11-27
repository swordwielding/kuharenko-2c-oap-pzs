# Дано вещественное число X и целое число N (> 0). Найти значение выражения X - X^3/(3!) + X^5/(5!) - ...
# ... + (-1)^N * X^(2*N+1)/((2*N+1)!) (N! = 1*2*...*N). Полученное число является приближенным значением функции sin в точке X.

import math

while True:
    try:
        x = float(input("Введите вещественное число X: "))
        break
    except ValueError:
        print("Число введено неправильно")

while True:
    try:
        n = int(input("Введите целое число N (> 0): "))
        if n > 0:
            break
        else:
            print("Ошибка: число N должно быть больше 0")
    except ValueError:
        print("Число введено неправильно")

res = 0.0

for i in range(n + 1):
    term = ((-1) ** i) * (x ** (2 * i + 1)) / math.factorial(2 * i + 1)
    res += term

print("Приближенное значение sin(X):", res)
