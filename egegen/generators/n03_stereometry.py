"""№3. Стереометрия."""
from fractions import Fraction

from ..tasks import Task, Rejected
from ..utils import ans, is_finite_decimal, times

TITLE = "Стереометрия"



def box(rng):
    a, b, c = sorted(rng.sample(range(2, 13), 3))
    if rng.random() < 0.5:
        text = (r"Найдите объём прямоугольного параллелепипеда, рёбра которого, "
                rf"выходящие из одной вершины, равны ${a}$, ${b}$ и ${c}$.")
        return Task(text, ans(a * b * c), (a, b, c, "V"))
    text = (r"Найдите площадь поверхности прямоугольного параллелепипеда, рёбра которого, "
            rf"выходящие из одной вершины, равны ${a}$, ${b}$ и ${c}$.")
    return Task(text, ans(2 * (a * b + b * c + a * c)), (a, b, c, "S"))


def box_diagonal(rng):
    a, b, c, d = rng.choice([(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9),
                             (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 10, 11, 15)])
    k = rng.randint(1, 3)
    text = (r"Рёбра прямоугольного параллелепипеда, выходящие из одной вершины, "
            rf"равны ${a * k}$, ${b * k}$ и ${c * k}$. Найдите диагональ параллелепипеда.")
    return Task(text, ans(d * k), (a, b, c, k))


def cube_scale(rng):
    k = rng.randint(2, 6)
    if rng.random() < 0.5:
        text = (rf"Во сколько раз увеличится объём куба, если все его рёбра увеличить {times(k)}?")
        return Task(text, ans(k ** 3), (k, "V"))
    text = (r"Во сколько раз увеличится площадь поверхности куба, "
            rf"если все его рёбра увеличить {times(k)}?")
    return Task(text, ans(k ** 2), (k, "S"))


def cone_cylinder(rng):
    v = rng.randint(4, 60) * 3
    if rng.random() < 0.5:
        text = (r"Цилиндр и конус имеют общие основание и высоту. "
                rf"Объём цилиндра равен ${v}$. Найдите объём конуса.")
        return Task(text, ans(v // 3), (v, "cone"))
    text = (r"Цилиндр и конус имеют общие основание и высоту. "
            rf"Объём конуса равен ${v // 3}$. Найдите объём цилиндра.")
    return Task(text, ans(v), (v, "cyl"))


def cylinder_change(rng):
    k = rng.randint(2, 5)
    m = rng.choice([2, 4, 5])
    r = Fraction(k * k, m)
    if not is_finite_decimal(r) or r == 1:
        raise Rejected
    text = (rf"Радиус основания цилиндра увеличили {times(k)}, а высоту уменьшили {times(m)}. "
            r"Во сколько раз увеличился объём цилиндра?")
    return Task(text, ans(r), (k, m))


def sphere_scale(rng):
    k = rng.randint(2, 5)
    if rng.random() < 0.5:
        text = (rf"Объём одного шара {times(k ** 3)} больше объёма другого. "
                r"Во сколько раз площадь поверхности первого шара больше площади поверхности второго?")
        return Task(text, ans(k ** 2), (k, "S"))
    text = (rf"Площадь поверхности одного шара {times(k ** 2)} больше, чем другого. "
            r"Во сколько раз объём первого шара больше объёма второго?")
    return Task(text, ans(k ** 3), (k, "V"))


TYPES = [box, cone_cylinder, box_diagonal, cube_scale, cylinder_change, sphere_scale]
