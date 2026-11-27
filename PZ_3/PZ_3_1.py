# Проверить истинность высказывания: «Среди трех данных целых чисел есть хотя бы одна пара совпадающих»

while True:
    try:
        a = int(input("Введите целое число №1: "))
        break
    except ValueError:
        print("Число введено неправильно")

while True:
    try:
        b = int(input("Введите целое число №2: "))
        break
    except ValueError:
        print("Число введено неправильно")

while True:
    try:
        c = int(input("Введите целое число №3: "))
        break
    except ValueError:
        print("Число введено неправильно")

if (a == b) or (a == c) or (b == c):
    print("Верно, есть пара совпадающих")
else:
    print("Неверно, совпадающих чисел нет")
