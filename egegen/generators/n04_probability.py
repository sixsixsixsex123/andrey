"""№4. Начала теории вероятностей."""
from fractions import Fraction
from math import comb

from ..tasks import Task, Rejected
from ..utils import ans, rounded, plural

TITLE = "Простая теория вероятностей"

NICE_N = [20, 25, 40, 50, 80, 100, 125, 200, 250, 400, 500]
SUBJECTS = [("биологии", "Ботаника"), ("химии", "Кислоты"), ("истории", "Петровские реформы"),
            ("физике", "Электричество"), ("географии", "Климат"), ("литературе", "Поэзия"),
            ("математике", "Вписанная окружность"), ("обществознанию", "Право")]
COUNTRIES = [("России", "США", "Китая"), ("Германии", "Франции", "Японии"),
             ("Италии", "Канады", "Бразилии"), ("Норвегии", "Швеции", "Финляндии")]


def tickets(rng):
    n = rng.choice(NICE_N[:7])
    m = rng.randint(1, n - 1)
    subj, topic = rng.choice(SUBJECTS)
    neg = rng.random() < 0.5
    text = (rf"В сборнике билетов по {subj} всего ${n}$ {plural(n, 'билет', 'билета', 'билетов')}, "
            rf"в ${m}$ из них встречается вопрос по теме «{topic}». "
            r"Найдите вероятность того, что в случайно выбранном на экзамене билете школьнику "
            + ("не достанется" if neg else "достанется") + " вопрос по этой теме.")
    p = Fraction(n - m, n) if neg else Fraction(m, n)
    return Task(text, ans(p), (n, m, neg))


def athletes(rng):
    n = rng.choice([20, 25, 40, 50])
    a = rng.randint(2, n // 2)
    b = rng.randint(2, n - a - 2)
    c1, c2, c3 = rng.choice(COUNTRIES)
    text = (rf"В чемпионате по гимнастике участвуют ${n}$ спортсменок: ${a}$ из {c1}, "
            rf"${b}$ из {c2}, остальные — из {c3}. Порядок, в котором выступают гимнастки, "
            rf"определяется жребием. Найдите вероятность того, что спортсменка, выступающая "
            rf"первой, окажется из {c3}.")
    return Task(text, ans(Fraction(n - a - b, n)), (n, a, b))


def coins(rng):
    n = rng.choice([2, 3, 4])
    k = rng.randint(0, n)
    times_word = {2: "дважды", 3: "трижды", 4: "четыре раза"}[n]
    side = rng.choice(["орёл", "решка"])
    if k == 0:
        what = f"{side} не выпадет ни разу"
    else:
        what = f"{side} выпадет ровно ${k}$ {plural(k, 'раз', 'раза', 'раз')}"
    text = (rf"В случайном эксперименте симметричную монету бросают {times_word}. "
            rf"Найдите вероятность того, что {what}.")
    return Task(text, ans(Fraction(comb(n, k), 2 ** n)), (n, k, side))


def dice(rng):
    s = rng.randint(3, 11)
    cnt = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
    r, ok = rounded(Fraction(cnt, 36))
    if not ok:
        raise Rejected
    text = (r"В случайном эксперименте бросают две игральные кости. "
            rf"Найдите вероятность того, что в сумме выпадет ${s}$ "
            rf"{plural(s, 'очко', 'очка', 'очков')}. Результат округлите до сотых.")
    return Task(text, r, (s,))


def defects(rng):
    n = rng.choice([500, 1000, 2000])
    k = rng.randint(3, 40)
    item = rng.choice([("насосов", "подтекают", "не подтекает", "насос"),
                       ("фонариков", "неисправны", "исправен", "фонарик"),
                       ("ручек", "пишут плохо", "пишет хорошо", "ручка")])
    many, bad, good, one = item
    text = (rf"В среднем из ${n}$ {many}, поступивших в продажу, ${k}$ {bad}. "
            rf"Найдите вероятность того, что случайно выбранный для контроля {one} {good}.")
    if one == "ручка":
        text = text.replace("выбранный", "выбранная")
    return Task(text, ans(Fraction(n - k, n)), (n, k, one))


def quality(rng):
    d = rng.randint(2, 25)
    r, ok = rounded(Fraction(100, 100 + d))
    if not ok:
        raise Rejected
    text = (rf"Фабрика выпускает сумки. В среднем на $100$ качественных сумок приходится ${d}$ "
            r"сумок со скрытыми дефектами. Найдите вероятность того, что купленная сумка "
            r"окажется качественной. Результат округлите до сотых.")
    return Task(text, r, (d,))


TYPES = [tickets, coins, athletes, dice, defects, quality]
