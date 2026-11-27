# Дано целое число N (> 0). Найти сумму 1^N + 2^(N-1) + ... + N^1

while True:
    try:
        n = int(input("Введите целое число N (> 0): "))
        if n > 0:
            break
        else:
            print("Ошибка: число N должно быть больше 0")
    except ValueError:
        print("Число введено неправильно")

res = 0

for i in range(1, n + 1):
    res += i ** (n - i + 1)

print("Сумма равна:", res)
