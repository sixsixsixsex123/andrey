"""№1. Планиметрия."""
from fractions import Fraction

from ..tasks import Task, Rejected
from ..utils import ans, num, frac_tex
from .. import figures as F

TITLE = "Планиметрия"

TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]


def right_triangle_side(rng):
    a, b, c = rng.choice(TRIPLES)
    k = rng.randint(1, 3)
    a, b, c = a * k, b * k, c * k
    if rng.random() < 0.5:
        text = (rf"В треугольнике $ABC$ угол $C$ равен $90^\circ$, $AC = {a}$, $BC = {b}$. "
                r"Найдите $AB$.")
        answer, mode = c, "hyp"
    else:
        text = (rf"В треугольнике $ABC$ угол $C$ равен $90^\circ$, $AB = {c}$, $AC = {a}$. "
                r"Найдите $BC$.")
        answer, mode = b, "leg"
    return Task(text, ans(answer), (a, b, mode), F.right_triangle())


def right_triangle_trig(rng):
    p, q, r = rng.choice(TRIPLES[:4])
    k = rng.randint(1, 4)
    kind = rng.choice(["sin", "cos", "tg"])
    if kind == "sin":
        text = (rf"В треугольнике $ABC$ угол $C$ равен $90^\circ$, "
                rf"$\sin A = {frac_tex(Fraction(p, r))}$, $AB = {r * k}$. Найдите $BC$.")
        answer = p * k
    elif kind == "cos":
        text = (rf"В треугольнике $ABC$ угол $C$ равен $90^\circ$, "
                rf"$\cos A = {frac_tex(Fraction(q, r))}$, $AB = {r * k}$. Найдите $AC$.")
        answer = q * k
    else:
        text = (rf"В треугольнике $ABC$ угол $C$ равен $90^\circ$, "
                rf"$\mathrm{{tg}}\,A = {frac_tex(Fraction(p, q))}$, $AC = {q * k}$. Найдите $BC$.")
        answer = p * k
    return Task(text, ans(answer), (p, q, k, kind), F.right_triangle())


def isosceles_angles(rng):
    if rng.random() < 0.5:
        apex = rng.randrange(20, 161, 2)
        text = (rf"В треугольнике $ABC$ стороны $AB$ и $BC$ равны, угол $B$ равен ${apex}^\circ$. "
                r"Найдите угол $C$. Ответ дайте в градусах.")
        answer, key = (180 - apex) // 2, ("apex", apex)
    else:
        base = rng.randint(20, 85)
        text = (rf"В треугольнике $ABC$ стороны $AB$ и $BC$ равны, угол $A$ равен ${base}^\circ$. "
                r"Найдите угол $B$. Ответ дайте в градусах.")
        answer, key = 180 - 2 * base, ("base", base)
    return Task(text, ans(answer), key, F.isosceles_triangle())


def inscribed_angle(rng):
    central = rng.randrange(40, 171, 2)
    if rng.random() < 0.5:
        text = (r"Точка $O$ — центр окружности, на которой лежат точки $A$, $B$ и $C$. "
                rf"Известно, что $\angle AOB = {central}^\circ$. Найдите угол $ACB$. "
                r"Ответ дайте в градусах.")
        answer, mode = central // 2, "c2i"
    else:
        text = (r"Точка $O$ — центр окружности, на которой лежат точки $A$, $B$ и $C$. "
                rf"Известно, что $\angle ACB = {central // 2}^\circ$. Найдите угол $AOB$. "
                r"Ответ дайте в градусах.")
        answer, mode = central, "i2c"
    return Task(text, ans(answer), (central, mode), F.circle_inscribed(central))


def parallelogram_angle(rng):
    x = rng.randint(10, 170)
    if x == 90:
        raise Rejected
    s = 2 * x
    text = (rf"Сумма двух углов параллелограмма равна ${s}^\circ$. "
            r"Найдите один из оставшихся углов. Ответ дайте в градусах.")
    return Task(text, ans(180 - x), (s,))


def trapezoid_midline(rng):
    a = rng.randint(2, 20)
    b = rng.randint(a + 2, 40)
    if rng.random() < 0.5:
        text = (rf"Основания трапеции равны ${a}$ и ${b}$. "
                r"Найдите среднюю линию этой трапеции.")
        answer, key = Fraction(a + b, 2), (a, b, "m")
    else:
        if (a + b) % 2:
            raise Rejected
        m = (a + b) // 2
        text = (rf"Средняя линия трапеции равна ${m}$, а меньшее основание равно ${a}$. "
                r"Найдите большее основание трапеции.")
        answer, key = b, (a, m, "b")
    return Task(text, ans(answer), key, F.trapezoid())


TYPES = [right_triangle_side, inscribed_angle, isosceles_angles,
         right_triangle_trig, parallelogram_angle, trapezoid_midline]
