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

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\nЗадание 3")
print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
center = temperatures[:2, 1:3]
print("Центральный фрагмент 2x2:\n", center)
print("shape фрагмента:", center.shape)

# ---------- Задание 4. Прямоугольные срезы ----------
matrix = np.arange(1, 26).reshape(5, 5)

print("\nЗадание 4")
print("Матрица:\n", matrix)

part = matrix[:3]
print("Первые три строки:\n", part)
print("shape:", part.shape)

part = matrix[-2:]
print("Последние две строки:\n", part)
print("shape:", part.shape)

part = matrix[:, :2]
print("Первые два столбца:\n", part)
print("shape:", part.shape)

part = matrix[1:4, 2:5]
print("Строки 1-3, столбцы 2-4:\n", part)
print("shape:", part.shape)

part = matrix[-2:, -2:]
print("Правый нижний угол 2x2:\n", part)
print("shape:", part.shape)