# Описать функцию ShiftLeft3(A, B, C), выполняющую левый циклический сдвиг: значение A переходит в C, значение C — в B, значение B — в A 
# (A, B, C — вещественные параметры, являющиеся одновременно входными и выходными).
# С помощью этой функции выполнить левый циклический сдвиг для двух данных наборов из трёх чисел: (A1, B1, C1) и (A2, B2, C2).

def ShiftLeft3(A, B, C):
    return B, C, A

def input_three_floats(set_name):
    while True:
        try:
            raw = input(f"Введите три вещественных числа для {set_name} через пробел: ")
            parts = raw.split()
            if len(parts) != 3:
                print("Ошибка: нужно ввести ровно три числа.")
                continue
            return float(parts[0]), float(parts[1]), float(parts[2])
        except ValueError:
            print("Ошибка: все три значения должны быть числами.")

# Ввод двух наборов
A1, B1, C1 = input_three_floats("набора 1")
A2, B2, C2 = input_three_floats("набора 2")

# Выполняем сдвиг
A1, B1, C1 = ShiftLeft3(A1, B1, C1)
A2, B2, C2 = ShiftLeft3(A2, B2, C2)

print("Набор 1 после сдвига:", A1, B1, C1)
print("Набор 2 после сдвига:", A2, B2, C2)
