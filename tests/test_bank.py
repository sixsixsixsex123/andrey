"""Автотесты банка задач.

Ответы проверяются независимо от генераторов: условие задачи разбирается
заново (sympy / регулярные выражения), задача решается другим способом,
и результат сравнивается с ответом, который выдал генератор.

Запуск:  python -m pytest -q
"""
import re

import pytest
import sympy as sp
from sympy.parsing.latex import parse_latex

from egegen.selector import select
from egegen.tasks import all_banks

BANKS = all_banks()
ANSWER_RE = re.compile(r"^-?\d+(,\d+)?$")


def num(answer):
    return float(answer.replace(",", "."))


def formulas(text):
    return re.findall(r"\$([^$]+)\$", text)


def to_sympy(tex):
    tex = re.sub(r"(\d+)\^\\circ", r"(\1\\cdot\\frac{\\pi}{180})", tex)
    tex = tex.replace(r"\mathrm{tg}\,", r"\tan ").replace(r"\,", " ").replace("{,}", ".")
    expr = parse_latex(tex)
    # parse_latex читает e и log как символы — подставляем математические константы
    return expr.subs({sp.Symbol("e"): sp.E, sp.Symbol("pi"): sp.pi})


# ---------- общие свойства банка ----------

@pytest.mark.parametrize("n", range(1, 13))
def test_bank_size_and_uniqueness(n):
    title, bank = BANKS[n]
    assert len(bank) >= 20
    assert len({t.code for t in bank}) == len(bank)


@pytest.mark.parametrize("n", range(1, 13))
def test_answer_format(n):
    for t in BANKS[n][1]:
        assert ANSWER_RE.match(t.answer), (t.code, t.answer)


@pytest.mark.parametrize("n", [4, 5])
def test_probabilities_in_range(n):
    for t in BANKS[n][1]:
        assert 0 <= num(t.answer) <= 1, t.code


# ---------- независимая проверка ответов ----------

def test_equations_n6():
    x = sp.Symbol("x")
    for t in BANKS[6][1]:
        eq = to_sympy(formulas(t.text)[0])
        roots = [r for r in sp.solve(eq, x) if r.is_real]
        assert roots, t.code
        if "меньший" in t.text:
            expected = min(roots)
        elif "больший" in t.text:
            expected = max(roots)
        else:
            assert len(roots) == 1, t.code
            expected = roots[0]
        assert abs(float(expected) - num(t.answer)) < 1e-9, (t.code, expected, t.answer)


def test_expressions_n7():
    for t in BANKS[7][1]:
        val = float(sp.N(to_sympy(formulas(t.text)[0]), 30))
        assert abs(val - num(t.answer)) < 1e-6, (t.code, val, t.answer)


def test_vectors_n2():
    for t in BANKS[2][1]:
        coords = [tuple(map(int, re.findall(r"-?\d+", c)))
                  for c in re.findall(r"\(([^)]*;[^)]*)\)", t.text)]
        ans = num(t.answer)
        if "скалярное" in t.text:
            (a1, a2), (b1, b2) = coords
            assert a1 * b1 + a2 * b2 == ans, t.code
        elif "длину вектора $\\vec{a}+" in t.text:
            (a1, a2), (b1, b2) = coords
            assert ((a1 + b1) ** 2 + (a2 + b2) ** 2) ** 0.5 == ans, t.code
        elif "перпендикулярны" in t.text:
            (y,), (p, q) = coords
            assert ans * p + y * q == 0, t.code


def test_extremum_n12():
    """Ищем экстремум численно: перебором по мелкой сетке."""
    x = sp.Symbol("x")
    for t in BANKS[12][1]:
        f_tex = re.search(r"\$y = (.+?)\$", t.text).group(1)
        f = sp.lambdify(x, to_sympy(f_tex), "math")
        seg = re.search(r"\[(-?[\d{},]+);\\,(-?[\d{},]+)\]", t.text)
        ans = num(t.answer)
        if seg:
            lo, hi = (float(s.replace("{,}", ".")) for s in seg.groups())
            xs = [lo + (hi - lo) * i / 20000 for i in range(20001)]
            ys = [f(v) for v in xs]
            got = max(ys) if "наибольшее" in t.text else min(ys)
            assert abs(got - ans) < 1e-3, (t.code, got, ans)
        else:
            # точка экстремума: производная меняет знак в найденной точке
            h = 1e-4
            d = lambda v: (f(v + h) - f(v - h)) / (2 * h)
            if "максимума" in t.text:
                assert d(ans - 0.01) > 0 > d(ans + 0.01), t.code
            else:
                assert d(ans - 0.01) < 0 < d(ans + 0.01), t.code


def test_applied_ball_n9():
    for t in BANKS[9][1]:
        m = re.search(r"h\(t\) = ([\d{},]+) \+ (\d+)t - 5t\^2", t.text)
        if not m:
            continue
        h0, v = (float(s.replace("{,}", ".")) for s in m.groups())
        H = float(re.search(r"не менее \$([\d{},]+)\$", t.text).group(1).replace("{,}", "."))
        disc = v * v - 20 * (H - h0)
        assert abs(disc ** 0.5 / 5 - num(t.answer)) < 1e-9, t.code


# ---------- выбор задач ----------

def test_selection_without_repeats(tmp_path, monkeypatch):
    from egegen import selector
    monkeypatch.setattr(selector, "HISTORY_FILE", str(tmp_path / "h.json"))
    counts = {n: 10 for n in range(1, 13)}
    first, _ = select(BANKS, counts, avoid_used=True, seed=1)
    second, _ = select(BANKS, counts, avoid_used=True, seed=2)
    a, b = {t.code for t in first}, {t.code for t in second}
    assert len(a) == len(first) == 120
    assert not (a & b)


def test_pdf_builds(tmp_path):
    from egegen.pdf import build_pdf
    tasks, _ = select(BANKS, {n: 2 for n in range(1, 13)}, seed=0)
    out = tmp_path / "v.pdf"
    build_pdf(str(out), tasks)
    assert out.stat().st_size > 10_000
