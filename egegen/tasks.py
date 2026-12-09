"""Модель задачи и банк задач.

Каждый номер ЕГЭ описан модулем в egegen/generators/. В модуле есть
TITLE (название номера) и TYPES — список функций-шаблонов. Функция
получает генератор случайных чисел и возвращает готовую задачу Task.

Банк строится детерминированно (фиксированный seed), поэтому у каждой
задачи постоянный код вида «3.17»: номер ЕГЭ и порядковый номер в банке.
"""
import random
from dataclasses import dataclass, field
from typing import Callable, Optional

BANK_SIZE = 30          # сколько задач хранится на каждый номер (минимум 20)
MAX_ATTEMPTS = 5000     # защита от бесконечного цикла при генерации


@dataclass
class Task:
    text: str                       # условие; формулы внутри $...$
    answer: str                     # ответ в формате ЕГЭ
    key: tuple                      # параметры задачи — для проверки уникальности
    figure: Optional[Callable] = None   # функция, рисующая чертёж (matplotlib)
    number: int = 0                 # номер задания ЕГЭ (1–12)
    index: int = 0                  # порядковый номер в банке

    @property
    def code(self):
        return f"{self.number}.{self.index:02d}"


class Rejected(Exception):
    """Шаблон выдал неудачные параметры — нужно сгенерировать заново."""


def build_bank(number, module, size=BANK_SIZE):
    """Собирает банк из `size` уникальных задач для одного номера.
    Типы задач чередуются по кругу, чтобы банк был разнообразным."""
    rng = random.Random(1000 + number)
    bank, seen = [], set()
    attempts = 0
    while len(bank) < size:
        attempts += 1
        if attempts > MAX_ATTEMPTS:
            raise RuntimeError(f"Не удалось набрать {size} задач для №{number}")
        template = module.TYPES[attempts % len(module.TYPES)]
        try:
            task = template(rng)
        except Rejected:
            continue
        k = (template.__name__,) + tuple(task.key)
        if k in seen:
            continue
        seen.add(k)
        task.number = number
        task.index = len(bank) + 1
        bank.append(task)
    return bank


def all_banks():
    """Возвращает {номер: (название, [задачи])} для всех 12 номеров."""
    from .generators import MODULES
    return {n: (m.TITLE, build_bank(n, m)) for n, m in MODULES.items()}
