"""№10. Текстовые задачи."""
from fractions import Fraction as Fr

from ..tasks import Task, Rejected
from ..utils import ans, is_finite_decimal, plural

TITLE = "Текстовые задачи"


def _nice(x, places=1):
    """Ответ должен быть конечной дробью не длиннее places знаков после запятой."""
    return is_finite_decimal(x) and (x * 10 ** places).denominator == 1


def meeting(rng):
    v1 = rng.randrange(40, 91, 5)
    v2 = rng.randrange(40, 91, 5)
    t = Fr(rng.randint(2, 12), 2)
    S = (v1 + v2) * t
    if S.denominator != 1:
        raise Rejected
    if rng.random() < 0.5:
        text = (rf"Расстояние между городами A и B равно ${S}$ км. Из этих городов навстречу друг "
                rf"другу одновременно выехали два автомобиля: из A — со скоростью ${v1}$ км/ч, "
                rf"из B — со скоростью ${v2}$ км/ч. Через сколько часов автомобили встретятся?")
        return Task(text, ans(t), (v1, v2, S, "t"))
    text = (rf"Расстояние между городами A и B равно ${S}$ км. Из этих городов навстречу друг "
            rf"другу одновременно выехали два автомобиля: из A — со скоростью ${v1}$ км/ч, "
            rf"из B — со скоростью ${v2}$ км/ч. На каком расстоянии от города A автомобили "
            r"встретятся? Ответ дайте в километрах.")
    return Task(text, ans(v1 * t), (v1, v2, S, "d"))


def percent(rng):
    x = rng.randrange(200, 5001, 50)
    p = rng.choice([5, 10, 15, 20, 25, 30, 40, 50])
    up = rng.random() < 0.5
    new = Fr(x * (100 + p if up else 100 - p), 100)
    if new.denominator != 1:
        raise Rejected
    item = rng.choice(["чайник", "утюг", "телефон", "рюкзак", "велосипед", "холодильник"])
    verb = "повысилась" if up else "снизилась"
    text = (rf"Цена на {item} {verb} на ${p}\%$ и составила ${new}$ рублей. "
            rf"Сколько рублей стоил {item} до изменения цены?")
    return Task(text, ans(x), (x, p, up, item))


def mixture(rng):
    a = rng.randint(2, 12)
    b = rng.randint(2, 12)
    x = rng.randrange(5, 60, 5)
    y = rng.randrange(5, 60, 5)
    if x == y:
        raise Rejected
    c = Fr(a * x + b * y, a + b)
    if not _nice(c, 1):
        raise Rejected
    text = (rf"Смешали ${a}$ {plural(a, 'литр', 'литра', 'литров')} ${x}$-процентного водного "
            rf"раствора некоторого вещества с ${b}$ {plural(b, 'литром', 'литрами', 'литрами')} "
            rf"${y}$-процентного водного раствора этого же вещества. Сколько процентов составляет "
            r"концентрация получившегося раствора?")
    return Task(text, ans(c), (a, b, x, y))


def joint_work(rng):
    a = rng.randint(2, 30)
    b = rng.randint(a + 1, 60)
    t = Fr(a * b, a + b)
    if not _nice(t, 1):
        raise Rejected
    who = rng.choice([("Первая труба", "вторая", "бассейн", "наполняет", "наполнят", "трубы"),
                      ("Первый рабочий", "второй", "заказ", "выполняет", "выполнят", "рабочих")])
    w1, w2, obj, v, vv, both = who
    text = (rf"{w1} {v} {obj} за ${a}$ {plural(a, 'час', 'часа', 'часов')}, а {w2} — за ${b}$ "
            rf"{plural(b, 'час', 'часа', 'часов')}. За сколько часов {vv} {obj} обе "
            rf"{both}, работая одновременно?")
    if both == "рабочих":
        text = text.replace("обе рабочих", "оба рабочих")
    return Task(text, ans(t), (a, b, obj))


def river(rng):
    v = rng.randint(8, 30)
    u = rng.randint(1, 5)
    if u >= v:
        raise Rejected
    S = rng.randrange(20, 301, 4)
    T = Fr(S, v + u) + Fr(S, v - u)
    if not _nice(T, 1):
        raise Rejected
    text = (rf"Моторная лодка прошла против течения реки ${S}$ км и вернулась в пункт "
            rf"отправления, затратив на весь путь ${ans(T).replace(',', '{,}')}$ ч. "
            rf"Скорость течения реки равна ${u}$ км/ч. Найдите скорость лодки в неподвижной воде. "
            r"Ответ дайте в км/ч.")
    return Task(text, ans(v), (v, u, S))


TYPES = [meeting, percent, mixture, joint_work, river]
