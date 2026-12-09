"""Выбор задач из банка: без повторов внутри варианта и (по желанию)
без повторов между вариантами — для этого ведётся история выданных задач."""
import json
import os
import random

HISTORY_FILE = os.path.join(os.path.expanduser("~"), ".ege_generator_history.json")


def load_history():
    try:
        with open(HISTORY_FILE, encoding="utf-8") as f:
            return set(json.load(f))
    except (OSError, ValueError):
        return set()


def save_history(codes):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(sorted(codes), f)
    except OSError:
        pass


def reset_history():
    save_history(set())


def select(banks, counts, avoid_used=False, shuffle=False, seed=None):
    """banks: {номер: (название, [Task])}; counts: {номер: сколько задач}.
    Возвращает (список задач, список предупреждений)."""
    rng = random.Random(seed)
    used = load_history() if avoid_used else set()
    chosen, warnings = [], []
    for n in sorted(counts):
        k = counts[n]
        if k <= 0:
            continue
        pool = banks[n][1]
        fresh = [t for t in pool if t.code not in used]
        if len(fresh) < k:
            # новых задач не хватает — добираем из уже выданных
            warnings.append(f"№{n}: новых задач осталось {len(fresh)}, добавлены уже выданные")
            rest = [t for t in pool if t.code in used]
            picked = fresh + rng.sample(rest, min(k - len(fresh), len(rest)))
        else:
            picked = rng.sample(fresh, k)
        picked.sort(key=lambda t: t.index)
        chosen.extend(picked)
    if shuffle:
        rng.shuffle(chosen)
    if avoid_used:
        save_history(used | {t.code for t in chosen})
    return chosen, warnings
