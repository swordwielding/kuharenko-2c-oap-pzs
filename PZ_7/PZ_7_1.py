# Дана строка. Если она представляет собой запись целого числа, то вывести 1, 
# если вещественного (с дробной частью) — вывести 2; если строку нельзя преобразовать
# в число, то вывести 0. Считать, что дробная часть вещественного числа отделяется от его целой части десятичной точкой «.».

def check_number(s):
    s = s.strip()
    try:
        int(s)
        return 1
    except ValueError:
        try:
            val = float(s)
            if val == val and abs(val) != float("inf"):
                return 2
            return 0
        except ValueError:
            return 0

text = input("Введите строку: ")
print("Результат:", check_number(text))