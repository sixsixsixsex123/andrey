"""№8. Производная и её геометрический смысл (по графику)."""
from fractions import Fraction

import numpy as np

from ..tasks import Task, Rejected
from ..utils import ans, num
from .. import figures as F

TITLE = "Производная по графику"

WIN = (-8, 9, -6, 7)  # xmin, xmax, ymin, ymax


def tangent_slope(rng):
    x0 = rng.choice([-4, -3, -2, 2, 3, 4, 5])
    y0 = rng.randint(-2, 3)
    dx = rng.choice([1, 2, 4, 5])
    dy = rng.randint(1, 2 * dx) * rng.choice([1, -1])
    k = Fraction(dy, dx)
    if abs(k) > 2.5:
        raise Rejected
    p1 = (x0 - dx, y0 - dy)
    p2 = (x0 + dx, y0 + dy)
    for x, y in (p1, p2):
        if not (WIN[0] + 1 <= x <= WIN[1] - 1 and WIN[2] + 1 <= y <= WIN[3] - 1):
            raise Rejected
    c = rng.uniform(0.2, 0.35) * rng.choice([1, -1])
    d = rng.uniform(0.0, 0.012) * rng.choice([1, -1])
    kf = float(k)

    def f(x):
        t = x - x0
        return y0 + kf * t + c * t * t + d * t ** 3

    # кривая должна оставаться в окне хотя бы на 3 клетки в обе стороны от x0
    for t in (-3, -2, 2, 3):
        if not (WIN[2] + 0.3 <= f(x0 + t) <= WIN[3] - 0.3):
            raise Rejected

    line = (x0 - 12, y0 - 12 * kf, x0 + 12, y0 + 12 * kf)
    fig = F.plot_function(f, [(WIN[0], WIN[1])], WIN, points=[p1, p2, (x0, y0)],
                          marks=[(x0, r"$x_0$")], extra_lines=[line])
    text = (r"На рисунке изображены график функции $y = f(x)$ и касательная к нему в точке "
            r"с абсциссой $x_0$. Найдите значение производной функции $f(x)$ в точке $x_0$.")
    return Task(text, ans(k), (x0, y0, dx, dy, c > 0), fig)


def _poly_with_roots(rng, a, b):
    """Многочлен с целыми корнями внутри (a; b), отмасштабированный под окно."""
    m = rng.randint(3, 5)
    cand = list(range(a + 1, b))
    roots = sorted(rng.sample(cand, m))
    if any(r2 - r1 < 2 for r1, r2 in zip(roots, roots[1:])):
        raise Rejected
    s = rng.choice([1, -1])
    p = s * np.poly(roots)
    xs = np.linspace(a, b, 600)
    ys = np.polyval(p, xs)
    p = p * (4.6 / np.max(np.abs(ys)))
    ys = np.polyval(p, xs)
    # между соседними корнями график должен заметно отходить от оси
    for r1, r2 in zip([a] + roots, roots + [b]):
        seg = np.abs(ys[(xs > r1) & (xs < r2)])
        if seg.size == 0 or seg.max() < 0.9:
            raise Rejected
    return roots, p


def _sign_changes(p, roots):
    mx = [r for r in roots if np.polyval(p, r - 0.5) > 0 > np.polyval(p, r + 0.5)]
    mn = [r for r in roots if np.polyval(p, r - 0.5) < 0 < np.polyval(p, r + 0.5)]
    return mx, mn


def derivative_graph(rng):
    a = rng.randint(-7, -5)
    b = rng.randint(5, 8)
    roots, p = _poly_with_roots(rng, a, b)
    mx, mn = _sign_changes(p, roots)
    q = rng.choice(["max", "min", "ext", "pos", "neg", "argmax"])
    head = (r"На рисунке изображён график $y = f'(x)$ — производной функции $f(x)$, "
            rf"определённой на интервале $({a};\,{b})$. ")
    if q == "max":
        text, val = head + r"Найдите количество точек максимума функции $f(x)$ на этом интервале.", len(mx)
    elif q == "min":
        text, val = head + r"Найдите количество точек минимума функции $f(x)$ на этом интервале.", len(mn)
    elif q == "ext":
        text, val = head + r"Найдите количество точек экстремума функции $f(x)$ на этом интервале.", len(roots)
    elif q in ("pos", "neg"):
        ints = range(a + 1, b)
        if q == "pos":
            val = sum(1 for x in ints if np.polyval(p, x) > 1e-9)
            text = head + r"Найдите количество целых точек, в которых $f'(x) > 0$."
        else:
            val = sum(1 for x in ints if np.polyval(p, x) < -1e-9)
            text = head + r"Найдите количество целых точек, в которых $f'(x) < 0$."
    else:
        # отрезок, на котором ровно одна точка максимума и нет минимумов
        if not mx:
            raise Rejected
        r = rng.choice(mx)
        lo, hi = r - rng.randint(1, 2), r + rng.randint(1, 2)
        if lo <= a or hi >= b or any(lo <= t <= hi for t in roots if t != r):
            raise Rejected
        text = head + (rf"В какой точке отрезка $[{lo};\,{hi}]$ функция $f(x)$ "
                       r"принимает наибольшее значение?")
        val = r
    fig = F.plot_function(lambda x: float(np.polyval(p, x)), [(a, b)], (a - 1, b + 1, -5.5, 5.5),
                          label=r"$y=f'(x)$", label_pos=(a + 1.2, 4.9), open_ends=True)
    return Task(text, ans(val), (a, b, tuple(roots), q), fig)


def function_graph(rng):
    a = rng.randint(-7, -5)
    b = rng.randint(5, 8)
    roots, p = _poly_with_roots(rng, a, b)
    P = np.polyint(p)
    xs = np.linspace(a, b, 600)
    ys = np.polyval(P, xs)
    span = ys.max() - ys.min()
    P = P * (9.0 / span)
    P[-1] -= (np.polyval(P, xs).max() + np.polyval(P, xs).min()) / 2
    ext_vals = [np.polyval(P, r) for r in roots]
    allv = [np.polyval(P, a)] + ext_vals + [np.polyval(P, b)]
    if any(abs(v2 - v1) < 0.8 for v1, v2 in zip(allv, allv[1:])):
        raise Rejected
    dp = np.polyder(P)
    q = rng.choice(["zero", "neg", "pos"])
    head = (rf"На рисунке изображён график функции $y = f(x)$, определённой на интервале "
            rf"$({a};\,{b})$. ")
    ints = range(a + 1, b)
    if q == "zero":
        text = head + r"Найдите количество точек, в которых производная функции $f(x)$ равна $0$."
        val = len(roots)
    elif q == "neg":
        text = head + r"Найдите количество целых точек, в которых производная функции $f(x)$ отрицательна."
        val = sum(1 for x in ints if np.polyval(dp, x) < -1e-9)
    else:
        text = head + r"Найдите количество целых точек, в которых производная функции $f(x)$ положительна."
        val = sum(1 for x in ints if np.polyval(dp, x) > 1e-9)
    fig = F.plot_function(lambda x: float(np.polyval(P, x)), [(a, b)], (a - 1, b + 1, -5.5, 5.5),
                          label=r"$y=f(x)$", label_pos=(a + 1.2, 4.9), open_ends=True)
    return Task(text, ans(val), (a, b, tuple(roots), q), fig)


TYPES = [tangent_slope, derivative_graph, function_graph]
