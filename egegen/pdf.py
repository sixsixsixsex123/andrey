"""Сборка PDF-файла с вариантом.

Обычный текст набирается шрифтом DejaVu Serif, формулы между знаками $...$
рендерятся через matplotlib (mathtext) в маленькие картинки и вставляются
прямо в строку. Чертежи — тоже картинки matplotlib.
"""
import hashlib
import io
import os
import re
import tempfile
from datetime import date
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import mathtext  # noqa: E402
from matplotlib.font_manager import FontProperties  # noqa: E402

from reportlab.lib import colors  # noqa: E402
from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.lib.styles import ParagraphStyle  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfbase import pdfmetrics  # noqa: E402
from reportlab.pdfbase.ttfonts import TTFont  # noqa: E402
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph,  # noqa: E402
                                SimpleDocTemplate, Spacer, Table, TableStyle)

matplotlib.rcParams["mathtext.fontset"] = "dejavuserif"

FONT_SIZE = 11.5
MATH_DPI = 400
_FONT_DIR = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
_CACHE = os.path.join(tempfile.gettempdir(), "ege_generator_math")
_fonts_ready = False


def _register_fonts():
    global _fonts_ready
    if _fonts_ready:
        return
    from reportlab.lib.fonts import addMapping
    for name, file in (("Serif", "DejaVuSerif.ttf"), ("Serif-Bold", "DejaVuSerif-Bold.ttf"),
                       ("Serif-Italic", "DejaVuSerif-Italic.ttf"),
                       ("Serif-BoldItalic", "DejaVuSerif-BoldItalic.ttf")):
        pdfmetrics.registerFont(TTFont(name, os.path.join(_FONT_DIR, file)))
    addMapping("Serif", 0, 0, "Serif")
    addMapping("Serif", 1, 0, "Serif-Bold")
    addMapping("Serif", 0, 1, "Serif-Italic")
    addMapping("Serif", 1, 1, "Serif-BoldItalic")
    _fonts_ready = True


def _prettify(tex):
    """Типографские правки: полноразмерные дроби, отступы у sin/cos, градусы."""
    tex = re.sub(r"\\frac(?=\{)", r"\\dfrac", tex)
    tex = re.sub(r"(\d)\\(sin|cos)", r"\1\\,\\\2", tex)
    tex = re.sub(r"\\(sin|cos)(\^2)? ", r"\\\1\2\\,", tex)
    tex = tex.replace(r"^\circ", r"^{\circ}")
    return tex


def _math_img(tex):
    """Формула -> тег <img> для Paragraph (картинки кешируются на диске)."""
    tex = _prettify(tex)
    os.makedirs(_CACHE, exist_ok=True)
    h = hashlib.md5(tex.encode("utf-8")).hexdigest()
    path = os.path.join(_CACHE, h + ".png")
    meta = path + ".txt"
    if os.path.exists(path) and os.path.exists(meta):
        depth = float(open(meta).read())
    else:
        depth = float(mathtext.math_to_image(f"${tex}$", path,
                                             prop=FontProperties(size=FONT_SIZE), dpi=MATH_DPI))
        with open(meta, "w") as fh:
            fh.write(str(depth))
    from PIL import Image as PILImage
    with PILImage.open(path) as im:
        w, hgt = im.size
    w_pt, h_pt = w / MATH_DPI * 72, hgt / MATH_DPI * 72
    path_url = path.replace("\\", "/")
    return f'<img src="{path_url}" width="{w_pt:.2f}" height="{h_pt:.2f}" valign="{-depth:.2f}"/>'


def rich(text):
    """Текст с $формулами$ -> разметка reportlab."""
    parts = re.split(r"(\$[^$]+\$)", text)
    out = []
    for p in parts:
        if p.startswith("$") and p.endswith("$") and len(p) > 1:
            out.append(_math_img(p[1:-1]))
        else:
            out.append(escape(p))
    return "".join(out)


def _figure_flowable(draw, max_w):
    fig = draw()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=220, facecolor="white", bbox_inches="tight", pad_inches=0.04)
    w_in, h_in = fig.get_size_inches()
    plt.close(fig)
    buf.seek(0)
    from PIL import Image as PILImage
    with PILImage.open(buf) as im:
        pw, ph = im.size
    buf.seek(0)
    w = pw / 220 * 72
    h = ph / 220 * 72
    if w > max_w:
        h, w = h * max_w / w, max_w
    img = Image(buf, width=w, height=h)
    img.hAlign = "LEFT"
    return img


def build_pdf(path, tasks, title="Тренировочный вариант", with_answers=True):
    """tasks — список Task в нужном порядке."""
    _register_fonts()
    st_title = ParagraphStyle("t", fontName="Serif-Bold", fontSize=16, leading=20, spaceAfter=2)
    st_sub = ParagraphStyle("s", fontName="Serif", fontSize=9.5, textColor=colors.grey,
                            leading=12, spaceAfter=10)
    st_head = ParagraphStyle("h", fontName="Serif-Bold", fontSize=FONT_SIZE, leading=15,
                             spaceBefore=8, spaceAfter=3)
    st_body = ParagraphStyle("b", fontName="Serif", fontSize=FONT_SIZE, leading=FONT_SIZE * 1.75,
                             autoLeading="max")
    st_ans = ParagraphStyle("a", fontName="Serif", fontSize=FONT_SIZE, leading=16, spaceBefore=4)

    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm,
                            title=title, author="Генератор вариантов ЕГЭ")
    max_w = doc.width * 0.6

    story = [Paragraph(escape(title), st_title),
             Paragraph(f"ЕГЭ по математике, профильный уровень · задач: {len(tasks)} · "
                       f"{date.today().strftime('%d.%m.%Y')}", st_sub)]

    for i, t in enumerate(tasks, 1):
        block = [Paragraph(f'Задача {i} <font name="Serif" size="9" color="#888888">'
                           f'&nbsp;&nbsp;(задание №{t.number}, код {t.code})</font>', st_head),
                 Paragraph(rich(t.text), st_body)]
        if t.figure:
            block += [Spacer(1, 4), _figure_flowable(t.figure, max_w)]
        block.append(Paragraph("Ответ: ______________________", st_ans))
        story.append(KeepTogether(block))

    def footer(canvas, d):
        canvas.saveState()
        canvas.setFont("Serif", 8.5)
        canvas.setFillColor(colors.grey)
        canvas.drawRightString(A4[0] - 18 * mm, 9 * mm, f"{d.page}")
        canvas.restoreState()

    if with_answers:
        story += [PageBreak(), Paragraph("Ответы", st_title), Spacer(1, 8)]
        rows = [["Задача", "Задание", "Код", "Ответ"]]
        rows += [[str(i), f"№{t.number}", t.code, t.answer] for i, t in enumerate(tasks, 1)]
        tbl = Table(rows, colWidths=[25 * mm, 25 * mm, 25 * mm, 40 * mm], hAlign="LEFT",
                    repeatRows=1)
        tbl.setStyle(TableStyle([
            ("FONT", (0, 0), (-1, -1), "Serif", 10.5),
            ("FONT", (0, 0), (-1, 0), "Serif-Bold", 10.5),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        story.append(tbl)

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return path
