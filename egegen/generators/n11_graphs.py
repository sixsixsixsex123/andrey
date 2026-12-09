"""№11. Графики функций: по рисунку восстановить формулу и найти значение."""
import math
from fractions import Fraction as Fr

from ..tasks import Task, Rejected
from ..utils import ans, num, is_finite_decimal
from .. import figures as F

TITLE = "Графики функций"

WIN = (-6, 7, -5, 6)


def _inside(x, y, m=1):
    return WIN[0] + m <= x <= WIN[1] - m and WIN[2] + m <= y <= WIN[3] - m


def linear(rng):
    x1, y1 = rng.randint(-4, 4), rng.randint(-3, 4)
    dx = rng.choice([1, 2, 3, 4])
    dy = rng.randint(-4, 4)
    x2, y2 = x1 + dx, y1 + dy
    if not (_inside(x1, y1) and _inside(x2, y2)):
        raise Rejected
    k = Fr(dy, dx)
    b = y1 - k * x1
    x0 = rng.choice([v for v in range(-20, 21) if abs(v) > 6])
    val = k * x0 + b
    if not is_finite_decimal(val) or not is_finite_decimal(k):
        raise Rejected
    fig = F.plot_function(lambda x: float(k) * x + float(b), [(WIN[0], WIN[1])], WIN,
                          points=[(x1, y1), (x2, y2)])
    text = (r"На рисунке изображён график функции $f(x) = kx + b$. "
            rf"Найдите $f({num(x0)})$.")
    return Task(text, ans(val), (x1, y1, x2, y2, x0), fig)


def parabola(rng):
    a = rng.choice([Fr(1, 2), 1, 2, Fr(-1, 2), -1, -2])
    a = Fr(a)
    h, k = rng.randint(-3, 3), rng.randint(-3, 3)
    pts = [(h, k), (h - 1, k + a), (h + 1, k + a), (h + 2, k + 4 * a)]
    if a.denominator != 1:
        pts = [(h, k), (h - 2, k + 4 * a), (h + 2, k + 4 * a)]
    if any(not _inside(x, y, 0.5) for x, y in pts):
        raise Rejected
    x0 = rng.choice([v for v in range(-10, 11) if abs(v - h) > 4])
    val = a * (x0 - h) ** 2 + k
    fa, fh, fk = float(a), h, k
    fig = F.plot_function(lambda x: fa * (x - fh) ** 2 + fk, [(WIN[0], WIN[1])], WIN,
                          points=[(x, float(y)) for x, y in pts])
    text = (r"На рисунке изображён график функции $f(x) = ax^2 + bx + c$. "
            rf"Найдите $f({num(x0)})$.")
    return Task(text, ans(val), (a, h, k, x0), fig)


def hyperbola(rng):
    kk = rng.choice([v for v in range(-6, 7) if v != 0])
    a = rng.randint(-2, 2)
    b = rng.randint(-2, 2)
    pts = [(a + 1, b + kk), (a - 1, b - kk)]
    if abs(kk) >= 2:
        if kk % 2 == 0:
            pts.append((a + 2, b + kk // 2))
    if any(not _inside(x, y, 0.5) for x, y in pts):
        raise Rejected
    x0 = rng.choice([v for v in range(-20, 21) if v != a and abs(v - a) > 3])
    val = Fr(kk, x0 - a) + b
    if not is_finite_decimal(val) or len(ans(val)) > 5:
        raise Rejected

    def f(x):
        if abs(x - a) < 1e-3:
            return None
        return kk / (x - a) + b

    rng_parts = [(WIN[0], a - 0.02), (a + 0.02, WIN[1])]
    fig = F.plot_function(f, rng_parts, WIN, points=pts, asymptotes=[("v", a), ("h", b)])
    text = (r"На рисунке изображён график функции $f(x) = \frac{k}{x + a} + b$. "
            rf"Найдите $f({num(x0)})$.")
    return Task(text, ans(val), (kk, a, b, x0), fig)


def root(rng):
    k = rng.choice([1, 2, -1, -2, 3, -3])
    a = rng.randint(-5, 0)
    b = rng.randint(-3, 3)
    pts = [(a, b), (a + 1, b + k), (a + 4, b + 2 * k)]
    if any(not _inside(x, y, 0.5) for x, y in pts):
        raise Rejected
    s = rng.randint(4, 12)
    x0 = a + s * s
    val = k * s + b
    fig = F.plot_function(lambda x: k * math.sqrt(max(x - a, 0)) + b, [(a, WIN[1])], WIN,
                          points=pts)
    text = (r"На рисунке изображён график функции $f(x) = k\sqrt{x + a} + b$. "
            rf"Найдите $f({x0})$.")
    return Task(text, ans(val), (k, a, b, x0), fig)


def logarithm(rng):
    base = rng.choice([2, 3])
    b = rng.randint(-3, 2)
    c = rng.randint(-2, 2)
    pts = [(1 - b, c), (base - b, c + 1)]
    if base == 2:
        pts.append((4 - b, c + 2))
    if any(not _inside(x, y, 0.5) for x, y in pts):
        raise Rejected
    n = rng.randint(3, 6)
    x0 = base ** n - b
    val = n + c

    def f(x):
        if x + b <= 0.01:
            return None
        return math.log(x + b, base) + c

    fig = F.plot_function(f, [(-b + 0.02, WIN[1])], WIN, points=pts, asymptotes=[("v", -b)])
    text = (r"На рисунке изображён график функции $f(x) = \log_a(x + b) + c$. "
            rf"Найдите $f({x0})$.")
    return Task(text, ans(val), (base, b, c, x0), fig)


TYPES = [linear, parabola, hyperbola, root, logarithm]
