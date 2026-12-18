import os
import sys
 
import numpy as np
 
from analysis import ROOT, CSV_PATH, YEAR_FROM, YEAR_TO, filter_years
from load_data import read_games
 
OUT_PATH = os.path.join(ROOT, "results", "numpy_output.txt")
 
 
def run(games):
    """Блок NumPy: все массивы собраны из столбцов CSV."""
    lines = []
 
    # одномерный массив: мировые продажи каждой игры
    values = np.array([g["global_sales"] for g in games])
    lines.append(f"values.shape = {values.shape}")
    lines.append(f"Среднее: {values.mean():.3f}, максимум: {values.max():.2f}")
 
    # булева маска: игры с продажами выше среднего
    above_average = values[values > values.mean()]
    lines.append(f"Игр с продажами выше среднего: {len(above_average)}")
 
    # таблица из двух числовых столбцов: NA_Sales и EU_Sales
    table = np.array([[g["na_sales"], g["eu_sales"]] for g in games])
    lines.append(f"table.shape = {table.shape}")
    lines.append("Первые три строки, два столбца:")
    lines.append(str(table[:3, :2]))
    lines.append(f"Средние по столбцам (NA, EU): {table.mean(axis=0)}")
    return lines
 
 
def main():
    path = sys.argv[1] if len(sys.argv) > 1 else CSV_PATH
    games = filter_years(read_games(path), YEAR_FROM, YEAR_TO)
    lines = run(games)
    text = "\n".join(lines)
    print(text)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
 
 
if __name__ == "__main__":
    main()