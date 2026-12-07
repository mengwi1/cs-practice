import numpy as np

# ---------- Задание 1. Создание векторов и матриц ----------
hours = np.arange(0, 22, 3)                 # от 0 до 21 с шагом 3
line = np.linspace(0, 1, 5)                 # пять равноудалённых чисел от 0 до 1 включительно
zeros = np.zeros(6, dtype=int)              # шесть целых нулей
unknown_table = np.full((2, 3), -1)         # матрица (2, 3), заполненная -1
identity = np.eye(3)                        # единичная матрица 3x3

print("Задание 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# ---------- Задание 2. Индексы и срезы в векторе ----------
print("\nЗадание 2")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Индексы 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])