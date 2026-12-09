"""№5. Вероятности сложных событий."""
from fractions import Fraction as Fr

from ..tasks import Task, Rejected
from ..utils import ans, txt, rounded, is_finite_decimal, plural

TITLE = "Сложная теория вероятностей"


def _p(rng, lo, hi, step=5):
    """Случайная вероятность lo..hi (в процентах) с шагом step -> Fraction."""
    return Fr(rng.randrange(lo, hi + 1, step), 100)


def two_machines(rng):
    p = _p(rng, 5, 30)
    if rng.random() < 0.5:
        text = (r"В магазине стоят два платёжных автомата. Каждый из них может быть неисправен "
                rf"с вероятностью ${txt(p).replace(',', '{,}')}$ независимо от другого автомата. "
                r"Найдите вероятность того, что хотя бы один автомат исправен.")
        return Task(text, ans(1 - p * p), (p, "one"))
    text = (r"В магазине стоят два платёжных автомата. Каждый из них может быть неисправен "
            rf"с вероятностью ${txt(p).replace(',', '{,}')}$ независимо от другого автомата. "
            r"Найдите вероятность того, что оба автомата исправны.")
    return Task(text, ans((1 - p) ** 2), (p, "both"))


def shooter(rng):
    p = rng.choice([Fr(6, 10), Fr(7, 10), Fr(8, 10), Fr(9, 10)])
    n = rng.randint(3, 5)
    k = rng.randint(1, n - 1)
    val = p ** k * (1 - p) ** (n - k)
    r, ok = rounded(val)
    if not ok or val < Fr(2, 100):
        raise Rejected
    text = (rf"Биатлонист ${n}$ раз стреляет по мишеням. Вероятность попадания в мишень при одном "
            rf"выстреле равна ${txt(p).replace(',', '{,}')}$. Найдите вероятность того, что "
            rf"биатлонист первые ${k}$ {plural(k, 'раз', 'раза', 'раз')} попал в мишени, "
            rf"а последние ${n - k}$ {plural(n - k, 'раз', 'раза', 'раз')} промахнулся. "
            r"Результат округлите до сотых.")
    return Task(text, r, (p, n, k))


def factories(rng):
    a = rng.randrange(20, 81, 5)
    x = rng.choice([1, 2, 3, 4, 5])
    y = rng.choice([1, 2, 3, 4, 5])
    if x == y:
        raise Rejected
    val = Fr(a, 100) * Fr(x, 100) + Fr(100 - a, 100) * Fr(y, 100)
    text = (r"Две фабрики выпускают одинаковые стёкла для автомобильных фар. "
            rf"Первая фабрика выпускает ${a}\%$ этих стёкол, вторая — ${100 - a}\%$. "
            rf"Первая фабрика выпускает ${x}\%$ бракованных стёкол, а вторая — ${y}\%$. "
            r"Найдите вероятность того, что случайно купленное в магазине стекло окажется бракованным.")
    return Task(text, ans(val), (a, x, y))


def exam_threshold(rng):
    n = rng.randint(5, 12)
    p1 = Fr(rng.randint(40, 80), 100)
    p2 = p1 + Fr(rng.randint(3, 19), 100)
    subj = rng.choice(["истории", "физике", "химии", "биологии", "математике"])
    text = (rf"Вероятность того, что на тесте по {subj} учащийся верно решит больше ${n}$ задач, "
            rf"равна ${txt(p1).replace(',', '{,}')}$. Вероятность того, что он верно решит больше "
            rf"${n - 1}$ задач, равна ${txt(p2).replace(',', '{,}')}$. Найдите вероятность того, "
            rf"что учащийся верно решит ровно ${n}$ задач.")
    return Task(text, ans(p2 - p1), (n, p1, p2))


def coffee(rng):
    p = Fr(rng.randint(20, 40), 100)
    q = Fr(rng.randint(5, int(p * 100) - 5), 100)
    if q <= p * p:  # события должны быть зависимыми «в разумную сторону»
        raise Rejected
    text = (r"В торговом центре два одинаковых автомата продают кофе. Вероятность того, что к концу "
            rf"дня в автомате закончится кофе, равна ${txt(p).replace(',', '{,}')}$. Вероятность того, "
            rf"что кофе закончится в обоих автоматах, равна ${txt(q).replace(',', '{,}')}$. "
            r"Найдите вероятность того, что к концу дня кофе останется в обоих автоматах.")
    return Task(text, ans(1 - 2 * p + q), (p, q))


def sequential_independent(rng):
    p = Fr(rng.randrange(50, 96, 5), 100)
    q = Fr(rng.randrange(50, 96, 5), 100)
    val = p * q
    if not is_finite_decimal(val):
        raise Rejected
    text = (r"Чтобы поступить в институт на специальность «Программирование», абитуриент должен "
            r"набрать проходной балл по каждому из двух экзаменов. Вероятность набрать проходной "
            rf"балл по математике равна ${txt(p).replace(',', '{,}')}$, по информатике — "
            rf"${txt(q).replace(',', '{,}')}$. Считая результаты экзаменов независимыми, "
            r"найдите вероятность того, что абитуриент поступит.")
    return Task(text, ans(val), (p, q))


TYPES = [two_machines, factories, shooter, exam_threshold, coffee, sequential_independent]
