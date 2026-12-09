"""№7. Вычисления и преобразования."""
from fractions import Fraction

from ..tasks import Task, Rejected
from ..utils import ans, is_finite_decimal

TITLE = "Вычисления и преобразования"


def powers(rng):
    a = rng.choice([2, 3, 5, 7])
    m = rng.randint(-6, 12)
    n = rng.randint(-6, 12)
    res = rng.randint(-2, {2: 6, 3: 4, 5: 3, 7: 2}[a])
    k = m + n - res
    if 0 in (m, n, k) or k == 1:
        raise Rejected
    val = Fraction(a) ** res
    if not is_finite_decimal(val):
        raise Rejected
    text = rf"Найдите значение выражения $\frac{{{a}^{{{m}}}\cdot {a}^{{{n}}}}}{{{a}^{{{k}}}}}$."
    return Task(text, ans(val), (a, m, n, k))


def logs_sum(rng):
    if rng.random() < 0.5:
        # log_a(a^n * f) - log_a(f) = n
        a = rng.choice([2, 3, 5, 6])
        n = rng.randint(1, 3)
        f = rng.choice([x for x in (3, 5, 7, 11, 13) if x % a])
        if a ** n * f > 1500:
            raise Rejected
        text = rf"Найдите значение выражения $\log_{{{a}}}{a ** n * f} - \log_{{{a}}}{f}$."
        return Task(text, ans(n), (a, n, f, "diff"))
    # log_a(g) + log_a(a^n / g) = n, где g — не степень a
    a = rng.choice([6, 10, 12, 15])
    n = rng.randint(2, 3)
    N = a ** n
    powers_a = {a ** j for j in range(n + 1)}
    divs = [d for d in range(2, N) if N % d == 0 and d not in powers_a and N // d not in powers_a]
    g = rng.choice(divs)
    text = rf"Найдите значение выражения $\log_{{{a}}}{g} + \log_{{{a}}}{N // g}$."
    return Task(text, ans(n), (a, n, min(g, N // g), "sum"))


def log_identity(rng):
    a = rng.choice([2, 3, 5, 7, 9])
    b = rng.randint(2, 15)
    k = rng.randint(2, 9)
    if rng.random() < 0.5:
        text = rf"Найдите значение выражения ${k}\cdot {a}^{{\log_{{{a}}}{b}}}$."
        return Task(text, ans(k * b), (a, b, k, "id"))
    c = rng.choice([2, 3, 5])
    p = rng.randint(2, 4)
    text = (rf"Найдите значение выражения $\frac{{\log_{{{a}}}{c ** p}}}{{\log_{{{a}}}{c}}}$.")
    return Task(text, ans(p), (a, c, p, "ratio"))


def roots(rng):
    if rng.random() < 0.5:
        p = rng.randint(2, 60)
        q = rng.randint(2, 60)
        if p == q or int(p ** 0.5) ** 2 == p:
            raise Rejected
        text = rf"Найдите значение выражения $(\sqrt{{{p}}} - \sqrt{{{q}}})(\sqrt{{{p}}} + \sqrt{{{q}}})$."
        return Task(text, ans(p - q), (p, q, "diff"))
    m = rng.choice([2, 3, 5, 6, 7])
    u, v = rng.randint(1, 4), rng.randint(2, 5)
    a, b = m * u * u, m * v * v
    if a == b:
        raise Rejected
    text = rf"Найдите значение выражения $\sqrt{{{a}}}\cdot\sqrt{{{b}}}$."
    return Task(text, ans(m * u * v), (a, b, "mul"))


def trig(rng):
    beta = rng.randint(5, 85)
    k = rng.choice([x for x in range(-40, 41) if x not in (0, 1, -1)])
    kind = rng.choice(["sin", "cos", "tg", "sq"])
    if kind == "sin":
        text = rf"Найдите значение выражения $\frac{{{k}\sin {180 - beta}^\circ}}{{\sin {beta}^\circ}}$."
        val = k
    elif kind == "cos":
        text = rf"Найдите значение выражения $\frac{{{k}\cos {beta}^\circ}}{{\sin {90 - beta}^\circ}}$."
        val = k
    elif kind == "tg":
        text = (rf"Найдите значение выражения ${k}\,\mathrm{{tg}}\,{beta}^\circ"
                rf"\cdot\mathrm{{tg}}\,{90 - beta}^\circ$.")
        val = k
    else:
        text = (rf"Найдите значение выражения $\frac{{{k}}}{{\sin^2 {beta}^\circ + "
                rf"\sin^2 {90 - beta}^\circ}}$.")
        val = k
    return Task(text, ans(val), (beta, k, kind))


TYPES = [powers, logs_sum, roots, trig, log_identity]
