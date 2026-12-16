import csv


def to_float(text):
    """Переводит строку в число, пустое значение считает нулём."""
    text = text.strip()
    if text == "":
        return 0.0
    return float(text)


def to_year(text):
    """Год может быть '2008', '2008.0' или 'N/A'. Для 'N/A' возвращаем None."""
    text = text.strip()
    if text == "" or text.upper() == "N/A":
        return None
    return int(float(text))


def read_games(path):
    """Читает vgsales.csv и возвращает список словарей, по одному на игру."""
    games = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            games.append({
                "name": row["Name"],
                "platform": row["Platform"],
                "year": to_year(row["Year"]),
                "genre": row["Genre"],
                "na_sales": to_float(row["NA_Sales"]),
                "eu_sales": to_float(row["EU_Sales"]),
                "jp_sales": to_float(row["JP_Sales"]),
                "global_sales": to_float(row["Global_Sales"]),
            })
    return games