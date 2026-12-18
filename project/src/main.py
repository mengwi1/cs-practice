"""Отсюда происходит запуск всего проекта( python3 src/main.py на макОс использовать эту команду)"""

import sys

import analysis
import block
import charts

if __name__ == "__main__":
    analysis.main()
    print()
    block.main()
    print()
    charts.main()