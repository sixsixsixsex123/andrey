"""Чертежи к задачам (matplotlib). Каждая функция возвращает Figure."""
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

matplotlib.rcParams["mathtext.fontset"] = "dejavuserif"
matplotlib.rcParams["font.family"] = "DejaVu Serif"

LW = 1.4


def _geo(w=2.6, h=2.0):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def _label(ax, x, y, s, dx=0.0, dy=0.0, size=11):
    ax.text(x + dx, y + dy, s, ha="center", va="center", fontsize=size, style="italic")


# ---------- планиметрия ----------

def right_triangle(right="C"):
    """Прямоугольный треугольник ABC с прямым углом при вершине C."""
    def draw():
        fig, ax = _geo()
        C, A, B = (0, 0), (4, 0), (0, 2.6)
        ax.plot([C[0], A[0], B[0], C[0]], [C[1], A[1], B[1], C[1]], "k-", lw=LW)
        s = 0.3
        ax.plot([s, s, 0], [0, s, s], "k-", lw=0.9)
        _label(ax, *C, "C", -0.25, -0.2)
        _label(ax, *A, "A", 0.25, -0.2)
        _label(ax, *B, "B", -0.25, 0.15)
        ax.set_xlim(-0.6, 4.6); ax.set_ylim(-0.5, 3.0)
        return fig
    return draw


def isosceles_triangle():
    def draw():
        fig, ax = _geo()
        A, B, C = (0, 0), (2, 2.6), (4, 0)
        ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], "k-", lw=LW)
        for p, q in ((A, B), (B, C)):  # отметки равных сторон
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            vx, vy = q[0] - p[0], q[1] - p[1]
            ln = math.hypot(vx, vy)
            nx, ny = -vy / ln * 0.15, vx / ln * 0.15
            ax.plot([mx - nx, mx + nx], [my - ny, my + ny], "k-", lw=0.9)
        _label(ax, *A, "A", -0.25, -0.15)
        _label(ax, *B, "B", 0, 0.22)
        _label(ax, *C, "C", 0.25, -0.15)
        ax.set_xlim(-0.6, 4.6); ax.set_ylim(-0.5, 3.0)
        return fig
    return draw


def circle_inscribed(central_deg):
    """Окружность с центром O, хорда AB, точка C на большей дуге."""
    def draw():
        fig, ax = _geo(2.4, 2.4)
        t = [math.radians(a) for a in range(0, 361, 2)]
        ax.plot([math.cos(a) for a in t], [math.sin(a) for a in t], "k-", lw=LW)
        half = math.radians(central_deg) / 2
        base = -math.pi / 2
        A = (math.cos(base - half), math.sin(base - half))
        B = (math.cos(base + half), math.sin(base + half))
        C = (math.cos(math.pi / 2 + 0.35), math.sin(math.pi / 2 + 0.35))
        O = (0, 0)
        ax.plot([A[0], O[0], B[0]], [A[1], O[1], B[1]], "k-", lw=1.0)
        ax.plot([A[0], C[0], B[0]], [A[1], C[1], B[1]], "k-", lw=1.0)
        for p in (A, B, C, O):
            ax.plot(*p, "ko", ms=3)
        for p, s in ((A, "A"), (B, "B"), (C, "C")):
            _label(ax, p[0] * 1.17, p[1] * 1.17, s)
        _label(ax, 0.12, 0.12, "O")
        ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.35, 1.35)
        return fig
    return draw


def trapezoid():
    def draw():
        fig, ax = _geo(2.8, 1.6)
        P = [(0, 0), (4, 0), (3, 1.8), (1, 1.8), (0, 0)]
        ax.plot([p[0] for p in P], [p[1] for p in P], "k-", lw=LW)
        ax.plot([0.5, 3.5], [0.9, 0.9], "k--", lw=0.9)
        for (x, y), s in zip(P[:4], "ADCB"):
            _label(ax, x, y, s, -0.2 if x < 2 else 0.2, -0.18 if y == 0 else 0.18)
        ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.45, 2.2)
        return fig
    return draw


# ---------- координатная плоскость ----------

def _grid(xmin, xmax, ymin, ymax, w=None):
    """Клетчатая координатная плоскость в стиле ЕГЭ."""
    cell = 0.27
    w = w or (xmax - xmin) * cell
    h = (ymax - ymin) * cell
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(xmin, xmax); ax.set_ylim(ymin, ymax)
    ax.set_aspect("equal")
    ax.axis("off")
    for x in range(math.ceil(xmin), math.floor(xmax) + 1):
        ax.plot([x, x], [ymin, ymax], color="#c8c8c8", lw=0.5, zorder=0)
    for y in range(math.ceil(ymin), math.floor(ymax) + 1):
        ax.plot([xmin, xmax], [y, y], color="#c8c8c8", lw=0.5, zorder=0)
    arrow = dict(arrowstyle="-|>", lw=0.9, color="k", mutation_scale=8)
    ax.annotate("", xy=(xmax, 0), xytext=(xmin, 0), arrowprops=arrow)
    ax.annotate("", xy=(0, ymax), xytext=(0, ymin), arrowprops=arrow)
    ax.text(xmax - 0.25, -0.55, "x", fontsize=10, style="italic", ha="center")
    ax.text(-0.45, ymax - 0.35, "y", fontsize=10, style="italic", ha="center")
    ax.text(-0.35, -0.55, "0", fontsize=9, ha="center")
    ax.text(1, -0.6, "1", fontsize=9, ha="center")
    ax.text(-0.35, 1, "1", fontsize=9, va="center", ha="center")
    return fig, ax


def plot_function(f, xs_range, window, points=(), label=None, label_pos=None,
                  asymptotes=(), open_ends=False, marks=(), extra_lines=()):
    """Рисует график функции f на клетчатой плоскости.
    xs_range — список интервалов (a, b), где рисовать кривую;
    points — точки (x, y), отмеченные жирно; marks — подписи на оси x."""
    def draw():
        xmin, xmax, ymin, ymax = window
        fig, ax = _grid(xmin, xmax, ymin, ymax)
        for a, b in xs_range:
            n = 400
            xs = [a + (b - a) * i / n for i in range(n + 1)]
            ys = [f(x) for x in xs]
            # обрезаем по окну, разбивая линию на куски
            seg_x, seg_y = [], []
            for x, y in zip(xs, ys):
                if y is not None and ymin - 0.5 <= y <= ymax + 0.5:
                    seg_x.append(x); seg_y.append(y)
                else:
                    if len(seg_x) > 1:
                        ax.plot(seg_x, seg_y, "k-", lw=LW, zorder=3)
                    seg_x, seg_y = [], []
            if len(seg_x) > 1:
                ax.plot(seg_x, seg_y, "k-", lw=LW, zorder=3)
            if open_ends:
                for x in (a, b):
                    ax.plot(x, f(x), "o", mfc="white", mec="k", ms=4, zorder=4)
        for (x1, y1, x2, y2) in extra_lines:
            ax.plot([x1, x2], [y1, y2], "k-", lw=1.1, zorder=3)
        for x, y in points:
            ax.plot(x, y, "ko", ms=3.5, zorder=5)
        for kind, v in asymptotes:
            if kind == "v":
                ax.plot([v, v], [ymin, ymax], "k--", lw=0.7)
            else:
                ax.plot([xmin, xmax], [v, v], "k--", lw=0.7)
        for x, s in marks:
            ax.plot([x, x], [-0.15, 0.15], "k-", lw=1)
            ax.text(x, -0.75, s, fontsize=10, ha="center")
        if label:
            lx, ly = label_pos
            ax.text(lx, ly, label, fontsize=10, ha="center",
                    bbox=dict(fc="white", ec="none", pad=0.5))
        return fig
    return draw
