"""Вспомогательные функции: форматирование чисел и формул."""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def to_frac(x):
    """Приводит int / float / Fraction к точной дроби Fraction."""
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x)
    return Fraction(str(x))


def is_finite_decimal(x):
    """True, если дробь записывается конечной десятичной дробью
    (знаменатель раскладывается только на двойки и пятёрки)."""
    d = to_frac(x).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def ans(x):
    """Ответ в формате ЕГЭ: целое или конечная десятичная дробь с запятой."""
    fr = to_frac(x)
    if not is_finite_decimal(fr):
        raise ValueError(f"Ответ {fr} не является конечной десятичной дробью")
    if fr.denominator == 1:
        return str(fr.numerator)
    s = format(Decimal(fr.numerator) / Decimal(fr.denominator), "f")
    s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


def rounded(x, digits=2):
    """Округление «до сотых» по школьным правилам. Возвращает (строка, точно_ли_не_ничья)."""
    fr = to_frac(x)
    d = Decimal(fr.numerator) / Decimal(fr.denominator)
    q = Decimal(1).scaleb(-digits)
    r = d.quantize(q, rounding=ROUND_HALF_UP)
    # «ничья» вида 0,125 -> неоднозначно, такие задачи отбрасываем
    tie = (fr * 10 ** digits * 2).denominator == 1 and (fr * 10 ** digits).denominator != 1
    s = format(r, "f").replace(".", ",")
    return s, not tie


def num(x):
    """Число для вставки в формулу (mathtext): десятичная запятая без лишнего пробела."""
    return ans(x).replace(",", "{,}")


def txt(x):
    """Число для обычного текста."""
    return ans(x)


def frac_tex(x):
    """Дробь в виде \\frac{p}{q} (или целое)."""
    fr = to_frac(x)
    sign = "-" if fr < 0 else ""
    fr = abs(fr)
    if fr.denominator == 1:
        return f"{sign}{fr.numerator}"
    return rf"{sign}\frac{{{fr.numerator}}}{{{fr.denominator}}}"


def poly(terms):
    """Многочлен из списка (коэффициент, 'часть'), например
    [(1, 'x^2'), (-3, 'x'), (2, '')] -> 'x^2 - 3x + 2'."""
    out = []
    for c, part in terms:
        c = to_frac(c)
        if c == 0:
            continue
        sign = "-" if c < 0 else "+"
        a = abs(c)
        if part and a == 1:
            body = part
        else:
            body = num(a) + part
        if not out:
            out.append(("-" if c < 0 else "") + body)
        else:
            out.append(f" {sign} {body}")
    return "".join(out) if out else "0"


def signed(c):
    """'+ 3' / '- 3' для подстановки после переменной."""
    c = to_frac(c)
    return f"+ {num(c)}" if c >= 0 else f"- {num(-c)}"


def pt(x, y):
    """Координаты в формуле: (3;\\,-4)."""
    return rf"({num(x)};\,{num(y)})"


def times(n):
    """«в 2 раза», «в 5 раз», «в 22 раза» — согласование со словом «раз»."""
    n = int(n)
    if 11 <= n % 100 <= 14:
        w = "раз"
    elif n % 10 in (2, 3, 4):
        w = "раза"
    else:
        w = "раз"
    return f"в {n} {w}"


def plural(n, one, few, many):
    n = abs(int(n))
    if 11 <= n % 100 <= 14:
        return many
    if n % 10 == 1:
        return one
    if n % 10 in (2, 3, 4):
        return few
    return many
