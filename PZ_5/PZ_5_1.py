#Составить функцию решения задачи: из заданного числа вычли сумму его цифр. 
# Из результата вновь вычли сумму его цифр и т. д. Через сколько таких действий получится нуль?

def count_subtractions(n):
    steps = 0
    while n > 0:
        digit_sum = sum(int(digit) for digit in str(n))
        n -= digit_sum
        steps += 1
    return steps

while True:
    try:
        number = int(input("Введите целое неотрицательное число: "))
        if number < 0:
            print("Ошибка: число не может быть отрицательным. Попробуйте снова.")
            continue
        break
    except ValueError:
        print("Ошибка: нужно ввести именно целое число. Попробуйте снова.")

print("Количество действий:", count_subtractions(number))
