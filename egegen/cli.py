"""Запуск из командной строки (удобно для проверки):

    python -m egegen.cli 1:5 3:6 8:2 -o вариант.pdf
    python -m egegen.cli --all -o весь_банк.pdf
"""
import argparse
import sys

from .pdf import build_pdf
from .selector import select
from .tasks import all_banks


def main():
    # консоль Windows по умолчанию не в UTF-8 — без этого print с кириллицей падает
    for stream in (sys.stdout, sys.stderr):
        if stream and hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Генератор вариантов ЕГЭ")
    ap.add_argument("counts", nargs="*", help="номер:количество, например 1:5 3:6")
    ap.add_argument("-o", "--out", default="variant.pdf")
    ap.add_argument("--all", action="store_true", help="вывести весь банк задач")
    ap.add_argument("--shuffle", action="store_true")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--title", default="Тренировочный вариант")
    args = ap.parse_args()

    banks = all_banks()
    if args.all:
        tasks = [t for n in sorted(banks) for t in banks[n][1]]
        title = "Банк задач"
    else:
        counts = {int(a): int(b) for a, b in (c.split(":") for c in args.counts)}
        tasks, warns = select(banks, counts, shuffle=args.shuffle, seed=args.seed)
        for w in warns:
            print(w)
        title = args.title
    build_pdf(args.out, tasks, title=title)
    print(f"Готово: {args.out} ({len(tasks)} задач)")


if __name__ == "__main__":
    main()
