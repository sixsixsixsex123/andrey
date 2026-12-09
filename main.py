"""Генератор вариантов ЕГЭ — оконное приложение (Tkinter).

Слева — 12 номеров ЕГЭ (профиль, часть 1), у каждого счётчик
«сколько задач взять». Кнопка «Создать PDF» собирает вариант.
"""
import os
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from egegen.pdf import build_pdf
from egegen.selector import reset_history, select
from egegen.tasks import all_banks


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Генератор вариантов ЕГЭ")
        self.resizable(False, False)
        self.banks = all_banks()
        self.counts = {}
        self._build_ui()

    def _build_ui(self):
        pad = dict(padx=8, pady=3)
        frm = ttk.Frame(self, padding=12)
        frm.grid()

        ttk.Label(frm, text="ЕГЭ по математике, профильный уровень — часть 1",
                  font=("Segoe UI", 11, "bold")).grid(row=0, column=0, columnspan=3, sticky="w", **pad)
        ttk.Label(frm, text="Номер").grid(row=1, column=0, sticky="w", **pad)
        ttk.Label(frm, text="Сколько задач").grid(row=1, column=2, **pad)

        for i, n in enumerate(sorted(self.banks)):
            title, bank = self.banks[n]
            var = tk.IntVar(value=0)
            self.counts[n] = var
            ttk.Label(frm, text=f"№{n}").grid(row=i + 2, column=0, sticky="w", **pad)
            ttk.Label(frm, text=f"{title} (в банке {len(bank)})").grid(
                row=i + 2, column=1, sticky="w", **pad)
            ttk.Spinbox(frm, from_=0, to=len(bank), width=5, textvariable=var).grid(
                row=i + 2, column=2, **pad)

        r = len(self.banks) + 2
        btns = ttk.Frame(frm)
        btns.grid(row=r, column=0, columnspan=3, sticky="w", **pad)
        ttk.Button(btns, text="Всем по 1", command=lambda: self._set_all(1)).pack(side="left")
        ttk.Button(btns, text="Обнулить", command=lambda: self._set_all(0)).pack(side="left", padx=6)

        ttk.Separator(frm).grid(row=r + 1, column=0, columnspan=3, sticky="ew", pady=8)

        ttk.Label(frm, text="Заголовок:").grid(row=r + 2, column=0, sticky="w", **pad)
        self.title_var = tk.StringVar(value="Тренировочный вариант")
        ttk.Entry(frm, textvariable=self.title_var, width=40).grid(
            row=r + 2, column=1, columnspan=2, sticky="w", **pad)

        self.answers = tk.BooleanVar(value=True)
        self.shuffle = tk.BooleanVar(value=False)
        self.no_repeat = tk.BooleanVar(value=False)
        ttk.Checkbutton(frm, text="Добавить ответы в конец", variable=self.answers).grid(
            row=r + 3, column=0, columnspan=3, sticky="w", **pad)
        ttk.Checkbutton(frm, text="Перемешать задачи", variable=self.shuffle).grid(
            row=r + 4, column=0, columnspan=3, sticky="w", **pad)
        hist = ttk.Frame(frm)
        hist.grid(row=r + 5, column=0, columnspan=3, sticky="w", **pad)
        ttk.Checkbutton(hist, text="Не повторять задачи из прошлых вариантов",
                        variable=self.no_repeat).pack(side="left")
        ttk.Button(hist, text="Сбросить историю", command=self._reset).pack(side="left", padx=8)

        self.total = ttk.Label(frm, text="")
        self.total.grid(row=r + 6, column=0, columnspan=2, sticky="w", **pad)
        self.go = ttk.Button(frm, text="Создать PDF", command=self._generate)
        self.go.grid(row=r + 6, column=2, sticky="e", **pad)
        self.status = ttk.Label(frm, text="", foreground="#555")
        self.status.grid(row=r + 7, column=0, columnspan=3, sticky="w", **pad)

        for v in self.counts.values():
            v.trace_add("write", lambda *_: self._update_total())
        self._update_total()

    def _get_counts(self):
        res = {}
        for n, v in self.counts.items():
            try:
                res[n] = max(0, int(v.get()))
            except (tk.TclError, ValueError):
                res[n] = 0
        return res

    def _update_total(self):
        self.total.config(text=f"Всего задач: {sum(self._get_counts().values())}")

    def _set_all(self, k):
        for v in self.counts.values():
            v.set(k)

    def _reset(self):
        reset_history()
        messagebox.showinfo("История", "История выданных задач очищена.")

    def _generate(self):
        counts = self._get_counts()
        if not sum(counts.values()):
            messagebox.showwarning("Пусто", "Выберите хотя бы одну задачу.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".pdf", filetypes=[("PDF", "*.pdf")],
            initialfile=f"{self.title_var.get().strip() or 'Вариант'}.pdf")
        if not path:
            return
        self.go.state(["disabled"])
        self.status.config(text="Собираю PDF…")
        threading.Thread(target=self._worker, args=(path, counts), daemon=True).start()

    def _worker(self, path, counts):
        try:
            tasks, warns = select(self.banks, counts, avoid_used=self.no_repeat.get(),
                                  shuffle=self.shuffle.get())
            build_pdf(path, tasks, title=self.title_var.get().strip() or "Тренировочный вариант",
                      with_answers=self.answers.get())
            self.after(0, self._done, path, warns, None)
        except Exception as e:  # показываем ошибку пользователю, а не падаем
            self.after(0, self._done, path, [], e)

    def _done(self, path, warns, err):
        self.go.state(["!disabled"])
        if err:
            self.status.config(text="Ошибка")
            messagebox.showerror("Ошибка", str(err))
            return
        self.status.config(text=f"Готово: {os.path.basename(path)}")
        if warns:
            messagebox.showinfo("Внимание", "\n".join(warns))
        _open_file(path)


def _open_file(path):
    try:
        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception:
        pass


if __name__ == "__main__":
    App().mainloop()
