# -*- coding: utf-8 -*-
"""Сборка финального PDF учебника: обложка -> 16 глав -> шпаргалка -> словарь."""
import os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "chapters"))

from bt_part1 import *
from chapters import _common as C

CH_IDS = ["c%02d" % i for i in range(1, 17)]
story = []

def build_chapter(ch):
    global story
    M = ch.META
    acc_name = M.get("accent", "blue")
    acc, pale = ACCENTS[acc_name]
    ACCENT[:] = [acc]
    story.append(PageBreak())
    story.append(Spacer(1, 2 * mm))
    hexcol = "#%02x%02x%02x" % (int(acc.red * 255), int(acc.green * 255), int(acc.blue * 255))
    tt = Table([[Paragraph('<font size="9" color="%s"><b>УРОК %s ИЗ 16</b></font>' % (
        hexcol, M["num"]), S(name="chtag", fontName="Arial-Bold", fontSize=9, leading=12, textColor=acc))]], colWidths=[CW])
    tt.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    story.append(tt)
    data = C.LESSONS.get(M["num"])
    title = data.get("title") if data else ""
    story.append(P(esc(title), h1))
    if M.get("lead"):
        story.append(callout("remember", M["lead"], acc, pale))
    # Sections: each is (h2_title, [content_blocks])
    for sec_tuple in M.get("sections", []):
        h2_title, content_blocks = sec_tuple
        story += h2banner(h2_title, acc)
        for block in content_blocks:
            kind = block[0]
            if kind == "p":
                story.append(P(block[1], bodyJ))
            elif kind == "code":
                story += code_block(block[1])
            elif kind == "callout":
                story.append(callout(block[1], block[2], acc, pale))
            elif kind == "img":
                story += img(block[1], caption=block[2] if len(block) > 2 else None)
    # Иллюстрации главы
    diags = M.get("diagrams", [])
    if diags:
        story += h2banner("Иллюстрации урока", acc)
        for d in diags:
            story += img(d[0], caption=d[1] if len(d) > 1 else None)
    # Практика
    if data:
        story += h2banner("Домашняя практика", GREEN)
        pr = data.get("practice", [])
        if isinstance(pr, list):
            for item in pr:
                story.append(P("&bull;&nbsp; " + esc(item), body))
        else:
            story.append(P(esc(pr), body))
        # Тест
        quiz = data.get("quiz")
        if quiz:
            story += h2banner("Проверь себя: тест урока %s" % M["num"], NAVY)
            story.append(P("Не подглядывайте в ответы сразу. Сначала ответьте, потом сверьтесь и прочитайте разбор - "
                "именно разбор учит больше всего.", small))
            story.append(Spacer(1, 4))
            story.append(quiz_table(quiz))
        # Ресурсы
        res = data.get("resources")
        if res:
            story += h2banner("Что почитать дальше", TEAL)
            if isinstance(res, list):
                for item in res:
                    story.append(P("&bull;&nbsp; " + esc(item), body))
            else:
                story.append(P(esc(res), body))
    story.append(Spacer(1, 8))

# ---------- ОБЛОЖКА ----------
story.append(NextPageTemplate("cover"))
story.append(Spacer(1, 95 * mm))
t = Table([
    [Paragraph('<font size="34" color="#FFFFFF"><b>УЧЕБНИК</b></font>', S(name="tt1", fontName="Arial-Bold", fontSize=34, leading=40, textColor=WHITE, alignment=TA_CENTER))],
    [Paragraph('<font size="34" color="#60A5FA"><b>КИБЕРБЕЗОПАСНОСТИ</b></font>', S(name="tt2", fontName="Arial-Bold", fontSize=34, leading=40, textColor=SKY, alignment=TA_CENTER))],
    [Spacer(1, 6 * mm)],
    [Paragraph('<font size="14" color="#CCFBF1">От полного нуля до специалиста: 16 уроков, 70+ иллюстраций, тесты и практика</font>', S(name="tt3", fontName="Arial", fontSize=14, leading=18, textColor=PALETEAL, alignment=TA_CENTER))],
    [Spacer(1, 4 * mm)],
    [Paragraph('<font size="11" color="#94A3B8">Cybertracker - учебный проект 2026</font>', S(name="tt4", fontName="Arial", fontSize=11, leading=14, textColor=GRAY, alignment=TA_CENTER))],
], colWidths=[CW + 20 * mm])
t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                       ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                       ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
story.append(t)
story.append(NextPageTemplate("normal"))
story.append(PageBreak())

# ---------- КАК ПОЛЬЗОВАТЬСЯ КНИГОЙ ----------
ACCENT[:] = [BLUE]
story.append(P("Как пользоваться этой книгой", h1))
story.append(P("Это учебник по кибербезопасности для полных новичков. Он построен как серия из 16 уроков, "
    "которые идут строго по порядку: каждый следующий опирается на предыдущий. Не перескакивайте главы - "
    "пропущенная тема превратится в дыру, которую потом придётся латать.", bodyJ))
story += h2banner("Структура каждого урока", BLUE)
story.append(two_col_table([
    ("Лид", "Вводный абзац: зачем нужна эта тема и что вы будете уметь после урока."),
    ("Теория", "4-6 текстовых секций с пояснениями. Минимум воды - максимум смысла."),
    ("Иллюстрации", "Схемы и картинки: ~3-5 на главу. Смотрите на них, они закрепляют материал."),
    ("Код и команды", "Блоки кода с реальными командами. Повторяйте руками - мышца запоминает лучше глаза."),
    ("Врезки", "ЗАПОМНИ / ОСТОРОЖНО / ПРАКТИКА - самое важное вынесено отдельно."),
    ("Практика", "Конкретные домашние задания после теории. Без практики навык не формируется."),
    ("Тест", "6-8 вопросов реальной сложности с ответами и разбором в конце главы."),
], PALEBLUE, BLUE))
story.append(Spacer(1, 6))
story.append(callout("remember", "Золотое правило учёбы в ИБ: <b>теория без практики мертва</b>. "
    "На каждый час теории - минимум два часа практики. Тесты в конце глав - не для галочки: "
    "если ответили неверно, перечитайте секцию и вернитесь к тесту.", BLUE, PALEBLUE))
story.append(Spacer(1, 4))
story.append(callout("warn", "Этическая рамка всего курса: всё, что вы изучите, применимо только к "
    "<b>своим</b> системам или системам, где у вас есть <b>писменное разрешение</b> (договор, NDA, "
    "правила пентеста). Атаковать чужое без разрешения - это статья УК РФ (272-274.x). Точка.", RED, PALERED))

# ---------- ГЛАВЫ ----------
for cid in CH_IDS:
    mod = importlib.import_module(cid)
    build_chapter(mod)

# ---------- ШПАРГАЛКА ----------
ACCENT[:] = [AMBER]
story.append(PageBreak())
story.append(P("Шпаргалка: все инструменты и команды", h1))
story.append(P("Единая таблица-памятка по всему курсу. Найдите нужную утилиту или команду - и не ищите больше.", bodyJ))
story.append(Spacer(1, 4))
cm = C.CHEAT_MASTER
if isinstance(cm, dict):
    for topic, rows in cm.items():
        story += h2banner(topic, AMBER)
        story.append(two_col_table(rows, PALEAMBER, AMBER))
        story.append(Spacer(1, 6))
elif isinstance(cm, list):
    # list of rows, each row is a tuple (command, description) or a string
    story.append(two_col_table(cm, PALEAMBER, AMBER))
story.append(PageBreak())

# ---------- СЛОВАРЬ ----------
ACCENT[:] = [PURPLE]
story.append(P("Словарь терминов", h1))
story.append(P("Алфавитный указатель всех понятий курса. Если наткнулись на незнакомый термин - ищите здесь.", bodyJ))
story.append(Spacer(1, 4))
gl = C.GLOSSARY
if isinstance(gl, dict):
    items = sorted(gl.items(), key=lambda kv: kv[0].lower())
    story.append(two_col_table(items, PALEPURPLE, PURPLE))
elif isinstance(gl, list):
    # list of (term, definition) tuples
    story.append(two_col_table(gl, PALEPURPLE, PURPLE))

# ---------- СБОРКА ----------
OUT = os.path.join(HERE, "Учебник_кибербезопасности.pdf")
doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title="Учебник кибербезопасности", author="Cybertracker")
frame = Frame(LM, BM + 12 * mm, CW, PH - TM - BM - 12 * mm, id="main")
cover_frame = Frame(LM, BM, CW, PH - TM - BM, id="coverframe")
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[cover_frame], onPage=cover_page),
    PageTemplate(id="normal", frames=[frame], onPage=on_page),
])
doc.build(story)
print("OK:", OUT, os.path.getsize(OUT), "bytes")
