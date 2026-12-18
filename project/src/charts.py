import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")  # рисуем в файл, окно не нужно
import matplotlib.pyplot as plt

from analysis import ROOT, CSV_PATH, YEAR_FROM, YEAR_TO, filter_years, sum_by
from load_data import read_games

CHARTS_DIR = os.path.join(ROOT, "charts")


def save(fig, name):
    os.makedirs(CHARTS_DIR, exist_ok=True)
    fig.savefig(os.path.join(CHARTS_DIR, name), dpi=160, bbox_inches="tight")
    plt.close(fig)


def line_by_year(games):
    by_year = sum_by(games, "year", "global_sales")
    years = sorted(by_year)
    fig, ax = plt.subplots()
    ax.plot(years, [by_year[y] for y in years], marker="o")
    ax.set_title("Мировые продажи игр по годам выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Продажи, млн копий")
    ax.grid(alpha=0.3)
    save(fig, "by_year.png")


def bar_by_genre(games):
    by_genre = sum_by(games, "genre", "global_sales")
    names = sorted(by_genre, key=by_genre.get, reverse=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(names, [by_genre[n] for n in names])
    ax.set_ylim(bottom=0)  # ось начинается с нуля
    ax.set_title("Мировые продажи по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Продажи, млн копий")
    ax.tick_params(axis="x", rotation=45)
    save(fig, "by_genre.png")


def hist_sales(games):
    values = np.array([g["global_sales"] for g in games])
    fig, ax = plt.subplots()
    # у распределения длинный хвост (единичные хиты), поэтому показываем до 2 млн
    ax.hist(values, bins=40, range=(0, 2))
    ax.set_title("Распределение продаж одной игры (до 2 млн копий)")
    ax.set_xlabel("Продажи игры, млн копий")
    ax.set_ylabel("Количество игр")
    save(fig, "hist_sales.png")


def scatter_na_eu(games):
    na = np.array([g["na_sales"] for g in games])
    eu = np.array([g["eu_sales"] for g in games])
    fig, ax = plt.subplots()
    ax.scatter(na, eu, s=8, alpha=0.4)
    ax.set_title("Продажи в Северной Америке и Европе")
    ax.set_xlabel("Северная Америка, млн копий")
    ax.set_ylabel("Европа, млн копий")
    save(fig, "scatter_na_eu.png")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else CSV_PATH
    games = filter_years(read_games(path), YEAR_FROM, YEAR_TO)
    line_by_year(games)
    bar_by_genre(games)
    hist_sales(games)
    scatter_na_eu(games)
    print("Графики сохранены в charts/")


if __name__ == "__main__":
    main()