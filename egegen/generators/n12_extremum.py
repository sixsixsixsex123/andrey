"""№12. Исследование функций: наибольшее/наименьшее значение, точки экстремума."""
from fractions import Fraction as Fr

from ..tasks import Task, Rejected
from ..utils import ans, num, poly, signed

TITLE = "Наибольшее и наименьшее значение"


def cubic(rng):
    """y = x^3 + px^2 + qx + d, у производной 3(x-r1)(x-r2) целые корни."""
    r1, r2 = sorted(rng.sample(range(-8, 9), 2))
    if (r1 + r2) % 2:
        raise Rejected
    p = Fr(-3 * (r1 + r2), 2)
    q = 3 * r1 * r2
    d = rng.randint(-20, 20)

    def y(x):
        return x ** 3 + p * x ** 2 + q * x + d

    expr = poly([(1, 'x^3'), (p, 'x^2'), (q, 'x'), (d, '')])
    mode = rng.choice(["max_pt", "min_pt", "max_val", "min_val"])
    if mode == "max_pt":
        return Task(rf"Найдите точку максимума функции $y = {expr}$.", ans(r1), (r1, r2, d, mode))
    if mode == "min_pt":
        return Task(rf"Найдите точку минимума функции $y = {expr}$.", ans(r2), (r1, r2, d, mode))
    # отрезок, содержащий одну из критических точек
    c = rng.choice([r1, r2])
    lo, hi = c - rng.randint(1, 3), c + rng.randint(1, 3)
    cand = [lo, hi] + [r for r in (r1, r2) if lo <= r <= hi]
    vals = [y(x) for x in cand]
    if max(abs(v) for v in vals) > 2000:
        raise Rejected
    if mode == "max_val":
        text = rf"Найдите наибольшее значение функции $y = {expr}$ на отрезке $[{lo};\,{hi}]$."
        return Task(text, ans(max(vals)), (r1, r2, d, lo, hi, mode))
    text = rf"Найдите наименьшее значение функции $y = {expr}$ на отрезке $[{lo};\,{hi}]$."
    return Task(text, ans(min(vals)), (r1, r2, d, lo, hi, mode))


def exp_type(rng):
    """y = (x - a) e^(x - b): y' = (x - a + 1) e^(x - b), минимум в x = a - 1."""
    a = rng.randint(-9, 12)
    if rng.random() < 0.5:
        b = a - 1  # тогда наименьшее значение равно -1
        text = (rf"Найдите наименьшее значение функции $y = ({poly([(1, 'x'), (-a, '')])})"
                rf"e^{{{poly([(1, 'x'), (-b, '')])}}}$ на отрезке $[{a - 2};\,{a}]$.")
        return Task(text, ans(-1), (a, "val"))
    b = rng.randint(-9, 12)
    text = (rf"Найдите точку минимума функции $y = ({poly([(1, 'x'), (-a, '')])})"
            rf"e^{{{poly([(1, 'x'), (-b, '')])}}}$.")
    return Task(text, ans(a - 1), (a, b, "pt"))


def log_type(rng):
    """y = kx - k ln(x + a) + c: минимум в x = 1 - a, значение c + k(1 - a)."""
    k = rng.randint(2, 12)
    a = rng.randint(-5, 12)
    c = rng.randint(-15, 15)
    xm = 1 - a
    expr = (rf"{k}x - {k}\ln({poly([(1, 'x'), (a, '')])})"
            rf" {signed(c)}" if c else rf"{k}x - {k}\ln({poly([(1, 'x'), (a, '')])})")
    lo = Fr(2 * xm - 1, 2)
    hi = xm + rng.randint(1, 3)
    text = (rf"Найдите наименьшее значение функции $y = {expr}$ на отрезке "
            rf"$[{num(lo)};\,{num(hi)}]$.")
    return Task(text, ans(c + k * xm), (k, a, c, hi))


def frac_type(rng):
    """y = -(x^2 + a^2)/x: максимум в x = a, минимум в x = -a."""
    a = rng.randint(2, 20)
    if rng.random() < 0.5:
        text = rf"Найдите точку максимума функции $y = -\frac{{x^2 + {a * a}}}{{x}}$."
        return Task(text, ans(a), (a, "max"))
    text = rf"Найдите точку минимума функции $y = -\frac{{x^2 + {a * a}}}{{x}}$."
    return Task(text, ans(-a), (a, "min"))


def sqrt_type(rng):
    """y = c + 3m·x - 2x√x: y' = 3m - 3√x, максимум в x = m², значение c + m³."""
    m = rng.randint(2, 10)
    c = rng.randint(-30, 30)
    lo, hi = m * m - rng.randint(1, 3), m * m + rng.randint(1, 3)
    head = f"{c} + " if c > 0 else ""
    tail = f" {signed(c)}" if c < 0 else ""
    expr = rf"{head}{3 * m}x - 2x\sqrt{{x}}{tail}"
    text = rf"Найдите наибольшее значение функции $y = {expr}$ на отрезке $[{lo};\,{hi}]$."
    return Task(text, ans(c + m ** 3), (m, c, lo, hi))


TYPES = [cubic, exp_type, log_type, frac_type, sqrt_type]
