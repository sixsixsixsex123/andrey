"""Генераторы задач ЕГЭ (профиль, первая часть): один модуль на номер."""
from . import (n01_planimetry, n02_vectors, n03_stereometry, n04_probability,
               n05_probability2, n06_equations, n07_expressions, n08_derivative,
               n09_applied, n10_word, n11_graphs, n12_extremum)

MODULES = {
    1: n01_planimetry, 2: n02_vectors, 3: n03_stereometry, 4: n04_probability,
    5: n05_probability2, 6: n06_equations, 7: n07_expressions, 8: n08_derivative,
    9: n09_applied, 10: n10_word, 11: n11_graphs, 12: n12_extremum,
}
