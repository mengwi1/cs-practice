import os
import sys

from load_data import read_games

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "source.csv")
OUT_PATH = os.path.join(ROOT, "results", "answers.txt")
YEAR_FROM = 2000
YEAR_TO = 2015
GENRE_A = "Action"
GENRE_B = "Role-Playing"



def total(values):
    """Сумма списка чисел."""
    result = 0.0
    for v in values:
        result += v
    return result


def average(values):
    """Среднее списка чисел (0, если список пуст)."""
    if len(values) == 0:
        return 0.0
    return total(values) / len(values)


def column(rows, key):
    """Список значений одного столбца."""
    return [row[key] for row in rows]


def filter_years(rows, year_from, year_to):
    """Оставляет игры, у которых известен год и он в диапазоне."""
    result = []
    for row in rows:
        if row["year"] is not None and year_from <= row["year"] <= year_to:
            result.append(row)
    return result


def sum_by(rows, group_key, value_key):
    """Словарь {категория: сумма значений}."""
    sums = {}
    for row in rows:
        group = row[group_key]
        sums[group] = sums.get(group, 0.0) + row[value_key]
    return sums


def count_by(rows, group_key):
    """Словарь {категория: количество строк}."""
    counts = {}
    for row in rows:
        group = row[group_key]
        counts[group] = counts.get(group, 0) + 1
    return counts


def top_category(sums):
    """Категория с наибольшим значением: (название, значение)."""
    best_name = None
    best_value = None
    for name, value in sums.items():
        if best_value is None or value > best_value:
            best_name = name
            best_value = value
    return best_name, best_value


def genre_share_by_year(rows, genre):
    """Доля жанра в мировых продажах каждого года: {год: доля от 0 до 1}."""
    year_totals = sum_by(rows, "year", "global_sales")
    genre_rows = [r for r in rows if r["genre"] == genre]
    genre_totals = sum_by(genre_rows, "year", "global_sales")
    shares = {}
    for year, year_total in year_totals.items():
        if year_total > 0:
            shares[year] = genre_totals.get(year, 0.0) / year_total
    return shares


def biggest_gap(shares_a, shares_b):
    """Год, в котором доли двух жанров различаются сильнее всего."""
    best_year = None
    best_gap = None
    for year in shares_a:
        if year not in shares_b:
            continue
        gap = abs(shares_a[year] - shares_b[year])
        if best_gap is None or gap > best_gap:
            best_year = year
            best_gap = gap
    return best_year, best_gap


def japan_share_list(rows):
    """Для каждой игры считаем долю Японии: JP_Sales / Global_Sales.
    Такого столбца в CSV нет, формула своя."""
    result = []
    for row in rows:
        if row["global_sales"] > 0:
            result.append(row["jp_sales"] / row["global_sales"])
    return result


#Форматирование

def fmt(x, digits=2):
    """1234.5 -> '1 234,50' (пробел между тысячами, запятая у дроби)."""
    s = f"{x:,.{digits}f}"
    return s.replace(",", " ").replace(".", ",")


def pct(x):
    return fmt(x * 100, 1) + "%"


#Основная программа

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else CSV_PATH
    all_games = read_games(path)

    no_year = [g for g in all_games if g["year"] is None]
    games = filter_years(all_games, YEAR_FROM, YEAR_TO)

    lines = []

    #Сколько строк прочитано
    lines.append(f"Строк в файле: {len(all_games)}")
    lines.append(f"Строк без года (отброшены): {len(no_year)}")
    lines.append(f"Строк за {YEAR_FROM}-{YEAR_TO}, использовано в анализе: {len(games)}")

    #Сумма и среднее одного столбца
    sales = column(games, "global_sales")
    lines.append(f"Общие мировые продажи: {fmt(total(sales))} млн копий")
    lines.append(f"Средние продажи одной игры: {fmt(average(sales), 3)} млн копий")

    #Категория с самым большим значением
    by_genre = sum_by(games, "genre", "global_sales")
    genre, value = top_category(by_genre)
    lines.append(f"Самый продаваемый жанр: {genre} ({fmt(value)} млн копий)")

    #Значения по годам
    by_year = sum_by(games, "year", "global_sales")
    lines.append("Продажи по годам (млн копий):")
    for year in sorted(by_year):
        lines.append(f"  {year}: {fmt(by_year[year])}")

    #Сравнение двух групп
    total_a = by_genre.get(GENRE_A, 0.0)
    total_b = by_genre.get(GENRE_B, 0.0)
    lines.append(f"Продажи {GENRE_A}: {fmt(total_a)} млн копий")
    lines.append(f"Продажи {GENRE_B}: {fmt(total_b)} млн копий")
    if total_b > 0:
        lines.append(f"Отношение продаж {GENRE_A} к {GENRE_B}: {fmt(total_a / total_b)}")

    shares_a = genre_share_by_year(games, GENRE_A)
    shares_b = genre_share_by_year(games, GENRE_B)
    lines.append(f"Доля жанров в продажах года ({GENRE_A} / {GENRE_B}):")
    for year in sorted(shares_a):
        lines.append(f"  {year}: {pct(shares_a[year])} / {pct(shares_b.get(year, 0.0))}")

    gap_year, gap = biggest_gap(shares_a, shares_b)
    if gap_year is not None:
        lines.append(f"Наибольший разрыв долей: {gap_year} год ({fmt(gap * 100, 1)} п.п.)")

    #Своя формула: доля Японии в продажах игры
    jp_shares = japan_share_list(games)
    lines.append(f"Средняя доля Японии в продажах игры: {pct(average(jp_shares))}")

    text = "\n".join(lines)
    print(text)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()