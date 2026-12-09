"""№2. Векторы."""
from ..tasks import Task, Rejected
from ..utils import ans, pt

TITLE = "Векторы"


def _nz(rng, lo=-7, hi=7):
    v = 0
    while v == 0:
        v = rng.randint(lo, hi)
    return v


def dot_product(rng):
    a = (_nz(rng), rng.randint(-7, 7))
    b = (rng.randint(-7, 7), _nz(rng))
    text = (rf"Даны векторы $\vec{{a}}{pt(*a)}$ и $\vec{{b}}{pt(*b)}$. "
            r"Найдите скалярное произведение $\vec{a}\cdot\vec{b}$.")
    return Task(text, ans(a[0] * b[0] + a[1] * b[1]), a + b)


def sum_length(rng):
    sx, sy = rng.choice([(3, 4), (4, 3), (6, 8), (8, 6), (5, 12), (12, 5), (0, 5), (5, 0), (0, 7)])
    sx *= rng.choice([1, -1]); sy *= rng.choice([1, -1])
    a = (rng.randint(-6, 6), rng.randint(-6, 6))
    b = (sx - a[0], sy - a[1])
    if 0 in a or 0 in b:
        raise Rejected
    text = (rf"Даны векторы $\vec{{a}}{pt(*a)}$ и $\vec{{b}}{pt(*b)}$. "
            r"Найдите длину вектора $\vec{a}+\vec{b}$.")
    return Task(text, ans(int((sx * sx + sy * sy) ** 0.5)), a + b)


def linear_combination(rng):
    a = (_nz(rng), _nz(rng))
    b = (_nz(rng), _nz(rng))
    k = rng.randint(2, 4)
    m = rng.randint(2, 4)
    sign = rng.choice([1, -1])
    op = "+" if sign > 0 else "-"
    cx, cy = k * a[0] + sign * m * b[0], k * a[1] + sign * m * b[1]
    text = (rf"Даны векторы $\vec{{a}}{pt(*a)}$ и $\vec{{b}}{pt(*b)}$. "
            rf"Найдите сумму координат вектора ${k}\vec{{a}} {op} {m}\vec{{b}}$.")
    return Task(text, ans(cx + cy), a + b + (k, m, sign))


def perpendicular(rng):
    p, q, y = _nz(rng, -6, 6), _nz(rng, -6, 6), _nz(rng, -6, 6)
    if (y * q) % p:
        raise Rejected
    x = -y * q // p
    text = (rf"При каком значении $x$ векторы $\vec{{a}}(x;\,{y})$ и $\vec{{b}}{pt(p, q)}$ "
            r"перпендикулярны?")
    return Task(text, ans(x), (p, q, y))


def vector_length(rng):
    s = rng.choice([(3, 4), (6, 8), (5, 12), (8, 15), (9, 12), (7, 24)])
    k = rng.randint(2, 3)
    a = (s[0] * rng.choice([1, -1]), s[1] * rng.choice([1, -1]))
    if rng.random() < 0.5:
        a = (a[1], a[0])
    length = int((a[0] ** 2 + a[1] ** 2) ** 0.5)
    text = (rf"Дан вектор $\vec{{a}}{pt(*a)}$. Найдите длину вектора ${k}\vec{{a}}$.")
    return Task(text, ans(k * length), a + (k,))


TYPES = [dot_product, sum_length, linear_combination, perpendicular, vector_length]
