"""№6. Простейшие уравнения."""
from fractions import Fraction

from ..tasks import Task, Rejected
from ..utils import ans, poly, signed, frac_tex

TITLE = "Простейшие уравнения"


def linear(rng):
    r = rng.randint(-12, 12)
    a = rng.randint(2, 9)
    c = rng.randint(-5, 5)
    if c == a or c == 0:
        raise Rejected
    b = rng.randint(-20, 20)
    d = (a - c) * r + b
    eq = f"{poly([(a, 'x'), (b, '')])} = {poly([(c, 'x'), (d, '')])}"
    return Task(rf"Найдите корень уравнения ${eq}$.", ans(r), (a, b, c, d))


def sqrt_eq(rng):
    r = rng.randint(-10, 15)
    a = rng.choice([1, 2, 3, 4, 5, -1, -2])
    c = rng.randint(2, 9)
    b = c * c - a * r
    inside = poly([(a, 'x'), (b, '')])
    return Task(rf"Найдите корень уравнения $\sqrt{{{inside}}} = {c}$.", ans(r), (a, b, c))


def exp_eq(rng):
    base = rng.choice([2, 3, 5])
    d = rng.randint(1, {2: 6, 3: 4, 5: 3}[base])
    s = rng.randint(-6, 6)
    if s == 0:
        raise Rejected
    kind = rng.choice(["pos", "inv", "neg"])
    exp = f"x {signed(s)}"
    if kind == "pos":         # 2^(x+s) = 2^d
        eq, r = rf"{base}^{{{exp}}} = {base ** d}", d - s
    elif kind == "inv":       # (1/2)^(x+s) = 2^d  ->  -(x+s) = d
        eq, r = rf"\left(\frac{{1}}{{{base}}}\right)^{{{exp}}} = {base ** d}", -d - s
    else:                     # 2^(x+s) = 1/2^d
        eq, r = rf"{base}^{{{exp}}} = {frac_tex(Fraction(1, base ** d))}", -d - s
    return Task(rf"Найдите корень уравнения ${eq}$.", ans(r), (base, d, s, kind))


def log_eq(rng):
    a = rng.choice([2, 3, 4, 5, 7])
    c = rng.randint(1, {2: 6, 3: 4, 4: 3, 5: 3, 7: 2}[a])
    k = rng.choice([1, 1, 2, 3])
    b = rng.randint(-15, 15)
    if (a ** c - b) % k:
        raise Rejected
    r = (a ** c - b) // k
    inside = poly([(k, 'x'), (b, '')])
    return Task(rf"Найдите корень уравнения $\log_{{{a}}}({inside}) = {c}$.", ans(r), (a, c, k, b))


def quadratic(rng):
    r1, r2 = sorted(rng.sample(range(-9, 10), 2))
    p, q = -(r1 + r2), r1 * r2
    which = rng.choice(["меньший", "больший"])
    eq = poly([(1, 'x^2'), (p, 'x'), (q, '')])
    text = (rf"Найдите корень уравнения ${eq} = 0$. Если уравнение имеет более одного корня, "
            rf"в ответе укажите {which} из них.")
    return Task(text, ans(r1 if which == "меньший" else r2), (p, q, which))


def fraction_eq(rng):
    r = rng.randint(-10, 10)
    a = rng.randint(1, 6)
    b = rng.randint(-12, 12)
    c = a * r + b
    if c == 0:
        raise Rejected
    m = rng.randint(1, 5)
    den = poly([(a, 'x'), (b, '')])
    text = rf"Найдите корень уравнения $\frac{{{m}}}{{{den}}} = {frac_tex(Fraction(m, c))}$."
    return Task(text, ans(r), (a, b, m))


TYPES = [linear, sqrt_eq, exp_eq, log_eq, quadratic, fraction_eq]
