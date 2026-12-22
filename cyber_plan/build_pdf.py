# -*- coding: utf-8 -*-
"""Генератор PDF: План обучения кибербезопасности."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, Image, KeepTogether, PageBreak, NextPageTemplate, HRFlowable, ListFlowable, ListItem)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "План_обучения_кибербезопасность.pdf")

# ---------- Fonts ----------
FDIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Arial", os.path.join(FDIR,"arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FDIR,"arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(FDIR,"ariali.ttf")))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", os.path.join(FDIR,"arialbi.ttf")))
pdfmetrics.registerFont(TTFont("Consolas", os.path.join(FDIR,"consola.ttf")))
pdfmetrics.registerFont(TTFont("Consolas-Bold", os.path.join(FDIR,"consolab.ttf")))
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-BoldItalic")

# ---------- Colors ----------
NAVY   = HexColor("#1B2A4A")
BLUE   = HexColor("#2E6FB7")
TEAL   = HexColor("#0E7C7B")
AMBER  = HexColor("#D9822B")
RED    = HexColor("#B5423A")
GREEN  = HexColor("#3E7C4F")
GRAY   = HexColor("#6B7280")
LGRAY  = HexColor("#E8EBF0")
PAPER  = HexColor("#FAFBFC")
CODEBG = HexColor("#F0F2F5")
WHITE  = white

ACCENTS = [BLUE, TEAL, AMBER, GREEN, RED]

# ---------- Styles ----------
styles = getSampleStyleSheet()
def S(name, **kw):
    base = kw.pop("parent", styles["Normal"])
    st = ParagraphStyle(name, parent=base, **kw)
    return st

body = S("body", fontName="Arial", fontSize=9.5, leading=13.5, textColor=HexColor("#1a1a1a"),
         alignment=TA_JUSTIFY, spaceAfter=4)
bodyL = S("bodyL", parent=body, alignment=TA_LEFT)
h1 = S("h1", parent=body, fontName="Arial-Bold", fontSize=22, leading=26, textColor=NAVY,
       alignment=TA_LEFT, spaceBefore=6, spaceAfter=6)
h2 = S("h2", parent=body, fontName="Arial-Bold", fontSize=15, leading=19, textColor=BLUE,
       alignment=TA_LEFT, spaceBefore=2, spaceAfter=4)
h3 = S("h3", parent=body, fontName="Arial-Bold", fontSize=11.5, leading=15, textColor=NAVY,
       alignment=TA_LEFT, spaceBefore=6, spaceAfter=2)
h4 = S("h4", parent=body, fontName="Arial-Bold", fontSize=10, leading=13, textColor=TEAL,
       alignment=TA_LEFT, spaceBefore=4, spaceAfter=1)
small = S("small", parent=body, fontSize=8, leading=11, textColor=GRAY, alignment=TA_LEFT)
code = S("code", parent=body, fontName="Consolas", fontSize=8.5, leading=11.5,
         textColor=HexColor("#24292e"), alignment=TA_LEFT, spaceBefore=1, spaceAfter=1)
quizQ = S("quizQ", parent=body, fontName="Arial-Bold", fontSize=9.5, leading=13,
          textColor=HexColor("#1a1a1a"), alignment=TA_LEFT, spaceBefore=5, spaceAfter=1)
quizA = S("quizA", parent=body, fontSize=9, leading=12.5, textColor=HexColor("#333333"),
          alignment=TA_LEFT, spaceBefore=0, spaceAfter=3)
tag = S("tag", parent=body, fontName="Consolas", fontSize=8, leading=11, textColor=TEAL, alignment=TA_LEFT)

# ---------- Page templates ----------
PW, PH = A4
LM = RM = 16*mm
TM = 20*mm
BM = 18*mm

def on_page(canvas, doc):
    canvas.saveState()
    # header line
    canvas.setStrokeColor(LGRAY); canvas.setLineWidth(0.6)
    canvas.line(LM, PH-12*mm, PW-RM, PH-12*mm)
    canvas.setFont("Arial", 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(LM, PH-10*mm, "План обучения кибербезопасности · от нуля до специалиста")
    canvas.drawRightString(PW-RM, PH-10*mm, f"стр. {canvas.getPageNumber()}")
    # footer
    canvas.line(LM, 12*mm, PW-RM, 12*mm)
    canvas.drawCentredString(PW/2, 8*mm, "© Учебный план · составлен экспертом по ИБ · 2026")
    canvas.restoreState()

def first_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, PH-70*mm, PW, 70*mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Arial-Bold", 30)
    canvas.drawCentredString(PW/2, PH-32*mm, "ПЛАН ОБУЧЕНИЯ")
    canvas.setFont("Arial-Bold", 20)
    canvas.drawCentredString(PW/2, PH-42*mm, "КИБЕРБЕЗОПАСНОСТЬ")
    canvas.setFont("Arial", 12)
    canvas.drawCentredString(PW/2, PH-50*mm, "от полного новичка до специалиста")
    canvas.setFont("Arial", 9)
    canvas.setFillColor(HexColor("#9CBFDF"))
    canvas.drawCentredString(PW/2, PH-56*mm, "16 уроков · 3 модуля · 14–18 месяцев · конспекты, практики, тесты, шпаргалки")
    # footer
    canvas.setFillColor(GRAY); canvas.setFont("Arial", 8)
    canvas.drawCentredString(PW/2, 10*mm, "© 2026 · Подробный учебный план")
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title="План обучения кибербезопасности", author="Эксперт по ИБ")
frame_first = Frame(LM, BM, PW-LM-RM, PH-70*mm-BM, id="first")
frame_body  = Frame(LM, BM, PW-LM-RM, PH-TM-BM, id="body")
doc.addPageTemplates([
    PageTemplate(id="First", frames=[frame_first], onPage=first_page),
    PageTemplate(id="Body", frames=[frame_body], onPage=on_page),
])

# ---------- Helpers ----------
def P(text, style=body):
    return Paragraph(text, style)

def code_block(text):
    """Render a code/command block with background."""
    lines = text.strip("\n").split("\n")
    t = Table([[Paragraph(ln.replace(" ","&nbsp;").replace("<","&lt;").replace(">","&gt;"), code)] for ln in lines],
              colWidths=[PW-LM-RM])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),CODEBG),
        ("BOX",(0,0),(-1,-1),0.5,LGRAY),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
    ]))
    return t

def section_header(text, color=NAVY, size=16):
    t = Table([[Paragraph(f"<b>{text}</b>", S("sh", parent=h2, fontSize=size, textColor=color, leading=size+4))]],
              colWidths=[PW-LM-RM])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),color),
        ("TEXTCOLOR",(0,0),(-1,-1),white),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ]))
    return t

def module_banner(name, subtitle):
    els = []
    els.append(Spacer(1,4))
    t = Table([[Paragraph(f"<b>{name}</b>", S("mb", parent=h1, fontSize=17, textColor=white, leading=21))],
               [Paragraph(subtitle, S("ms", parent=body, fontSize=9, textColor=HexColor("#dfe7f3"), leading=12))]],
              colWidths=[PW-LM-RM])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),NAVY),
        ("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),10),
        ("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8),
    ]))
    els.append(t)
    els.append(Spacer(1,6))
    return els

def lesson_header(lesson, accent):
    els = []
    # colored bar
    bar = Table([[Paragraph(f"<b>{lesson['title']}</b>", S("lt", parent=h2, fontSize=14, textColor=white, leading=18)),
                  Paragraph(lesson["time"], S("ltime", parent=body, fontSize=8.5, textColor=HexColor("#e8eef7"), alignment=2))]],
              colWidths=[(PW-LM-RM)*0.72, (PW-LM-RM)*0.28])
    bar.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),accent),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ]))
    els.append(bar)
    els.append(Spacer(1,4))
    els.append(Paragraph(f"<b>Цель:</b> {lesson['goal']}", bodyL))
    els.append(Spacer(1,2))
    return els

def topics_table(topics):
    data = [[Paragraph("<b>Тема</b>", S("th", parent=h4, fontSize=9, textColor=white)),
             Paragraph("<b>Содержание</b>", S("th2", parent=h4, fontSize=9, textColor=white))]]
    for t, d in topics:
        data.append([Paragraph(f"<b>{t}</b>", S("tt", parent=body, fontSize=8.8, leading=12)),
                     Paragraph(d, S("td", parent=body, fontSize=8.8, leading=12))])
    t = Table(data, colWidths=[(PW-LM-RM)*0.26, (PW-LM-RM)*0.74], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),NAVY),
        ("TEXTCOLOR",(0,0),(-1,0),white),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[white, HexColor("#f4f6f9")]),
        ("GRID",(0,0),(-1,-1),0.4,LGRAY),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
        ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ]))
    return t

def cheat_table(rows, accent=TEAL, header=("Что нужно","Команды / инструменты")):
    data = [[Paragraph(f"<b>{header[0]}</b>", S("ch", parent=h4, fontSize=9, textColor=white)),
             Paragraph(f"<b>{header[1]}</b>", S("ch2", parent=h4, fontSize=9, textColor=white))]]
    for a, b in rows:
        data.append([Paragraph(f"<b>{a}</b>", S("ca", parent=body, fontSize=8.5, leading=11.5)),
                     Paragraph(b.replace(" ","&nbsp;").replace("<","&lt;").replace(">","&gt;"), S("cb", parent=code, fontSize=8, leading=11))])
    t = Table(data, colWidths=[(PW-LM-RM)*0.30, (PW-LM-RM)*0.70], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),accent),
        ("TEXTCOLOR",(0,0),(-1,0),white),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[white, HexColor("#f4f6f9")]),
        ("GRID",(0,0),(-1,-1),0.4,LGRAY),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
        ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
    ]))
    return t

def quiz_block(quiz):
    els = [Spacer(1,3), Paragraph("<b>✓ ТЕСТ ДЛЯ ПРОВЕРКИ</b> (ответы — внизу урока)", S("qh", parent=h3, fontSize=11, textColor=RED))]
    for i, (q, ans, expl) in enumerate(quiz, 1):
        els.append(Paragraph(f"<b>Вопрос {i}.</b> {q}", quizQ))
        els.append(Paragraph(f"<b>Ответ:</b> {ans}. <i>{expl}</i>", quizA))
    return els

def resources_block(res):
    items = "<br/>".join(f"&bull; {r}" for r in res)
    return Paragraph(f"<b>📚 Ресурсы и литература:</b><br/>{items}", S("rb", parent=body, fontSize=8.8, leading=12))

def practice_block(practice):
    els = [Paragraph("<b>🏋️ ПРАКТИЧЕСКИЕ УПРАЖНЕНИЯ</b>", S("ph", parent=h3, fontSize=11, textColor=GREEN))]
    for p in practice:
        els.append(Paragraph(f"&bull; {p}", S("pi", parent=body, fontSize=9, leading=12.5, leftIndent=10)))
    return els

def image_block(path, max_w=None, caption=None):
    if not os.path.exists(path):
        return [Paragraph(f"<i>[изображение отсутствует: {os.path.basename(path)}]</i>", small)]
    from PIL import Image as PILImage
    im = PILImage.open(path)
    w, h = im.size
    max_w = max_w or (PW-LM-RM)
    ratio = max_w / w
    img = Image(path, width=max_w, height=h*ratio)
    img.hAlign = "CENTER"
    els = [img]
    if caption:
        els.append(Paragraph(f"<i>{caption}</i>", S("cap", parent=small, fontSize=8, alignment=TA_CENTER)))
    els.append(Spacer(1,3))
    return els

# ============================================================
# BUILD STORY
# ============================================================
story = []

from content_part1 import MODULE_1
from content_part2 import MODULE_2
from content_part3 import MODULE_3, SOFT_SKILLS, CHEAT_MASTER, GLOSSARY

# ---------- Title page ----------
story.append(NextPageTemplate("Body"))
story.append(Spacer(1, 52*mm))
story.append(P("ЭТОТ ДОКУМЕНТ — ПОДРОБНЫЙ УЧЕБНЫЙ ПЛАН", S("tp1", parent=h2, fontSize=13, textColor=BLUE, alignment=TA_CENTER)))
story.append(Spacer(1,4))
story.append(P("16 уроков · 3 модуля · 14–18 месяцев интенсивной подготовки", S("tp2", parent=h1, fontSize=15, textColor=NAVY, alignment=TA_CENTER)))
story.append(Spacer(1,8))
story.append(HRFlowable(width="60%", thickness=1, color=LGRAY, spaceAfter=8, spaceBefore=4))
story.append(P("Каждый урок содержит: <b>темы с конспектами</b>, <b>таблицу команд-шпаргалку</b>, "
               "<b>конкретные практические упражнения</b>, <b>тест для самопроверки</b> и <b>список ресурсов</b>. "
               "План построен по принципу «от фундамента к профессии»: сначала как устроены компьютеры и сети, "
               "потом инфраструктура и атаки/защита, затем специализация и карьера.", body))
story.append(Spacer(1,6))
story.append(P("<b>Как пользоваться планом:</b> идти последовательно, не перескакивай. Каждый урок — 3–6 недель "
               "при 8–10 часах в неделю. Практика важнее теории: выполняй упражнения, веди конспекты, коммить в Git. "
               "Тесты в конце урока — не для оценки, а для выявления пробелов: неправильный ответ = тема на повторение.", body))
story.append(Spacer(1,6))
story.append(P("<b>Железные правила:</b> (1) атаки — только на свои лаборатории или разрешённые платформы; "
               "(2) всё, что пишешь, коммить в Git; (3) слепая печать — ежедневно 15 минут с первого месяца; "
               "(4) если застрял на 2+ дня — ask for help (сообщества, ментор).", S("tp3", parent=body, fontSize=9, leading=12)))
story.append(Spacer(1,10))
story.append(P("Составил: эксперт по кибербезопасности · Дата: декабрь 2026", small))

story.append(PageBreak())

# ---------- Roadmap diagram ----------
story.append(P("Дорожная карта обучения", h2))
story += image_block(os.path.join(ASSETS,"roadmap.png"), caption="Рис. 0.1 — Пять этапов пути от нуля до специалиста")
story.append(Spacer(1,4))
story.append(P("План разбит на три модуля. Внутри каждого — уроки (темы). Параллельно всему идёт "
               "«Слепая печать», английский, Git и ведение конспектов (раздел «Сквозные навыки»). "
               "Общее время: <b>14–18 месяцев</b> при 8–10 ч/неделю. Ускориться можно, если увеличить нагрузку, "
               "но не пропусти фундамент — на нём стоит всё остальное.", body))
story.append(Spacer(1,6))

# Overview table
ov_data = [[Paragraph("<b>Модуль</b>", S("ovh", parent=h4, fontSize=9, textColor=white)),
            Paragraph("<b>Уроки</b>", S("ovh2", parent=h4, fontSize=9, textColor=white)),
            Paragraph("<b>Срок</b>", S("ovh3", parent=h4, fontSize=9, textColor=white)),
            Paragraph("<b>Результат</b>", S("ovh4", parent=h4, fontSize=9, textColor=white))]]
ov_rows = [
    ("1. Фундамент", "1–6", "1–4 мес", "Понимание ОС, сетей, кода, криптографии; своя лаборатория; Git-портфолио"),
    ("2. Инфраструктура и защита", "7–12", "5–9 мес", "Веб-пентест, реверс-инженерия, защита сети, облака/контейнеры; мини-SOC"),
    ("3. Профессионализация", "13–16", "10–14 мес", "SOC/Blue Team, баунти, DevSecOps, сертификации, карьерная стратегия"),
]
for a,b,c,d in ov_rows:
    ov_data.append([Paragraph(f"<b>{a}</b>", body), Paragraph(b, body), Paragraph(c, body), Paragraph(d, body)])
ovt = Table(ov_data, colWidths=[(PW-LM-RM)*0.22,(PW-LM-RM)*0.10,(PW-LM-RM)*0.14,(PW-LM-RM)*0.54], repeatRows=1)
ovt.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),white),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[white,HexColor("#f4f6f9")]),
    ("GRID",(0,0),(-1,-1),0.4,LGRAY),("VALIGN",(0,0),(-1,-1),"TOP"),
    ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
]))
story.append(ovt)
story.append(PageBreak())

# ---------- Soft skills ----------
story.append(section_header("СКВОЗНЫЕ НАВЫКИ (вся дорога)", NAVY))
story.append(Spacer(1,4))
story.append(P("Эти навыки развиваются <b>параллельно всем модулям</b>, фоном, каждый день. Без них профессиональный рост замедляется вдвое.", body))
story.append(Spacer(1,4))
ss_data = [[Paragraph("<b>Навык</b>", S("ssh", parent=h4, fontSize=9, textColor=white)),
            Paragraph("<b>Что и зачем</b>", S("ssh2", parent=h4, fontSize=9, textColor=white))]]
for name, desc in SOFT_SKILLS["items"]:
    ss_data.append([Paragraph(f"<b>{name}</b>", body), Paragraph(desc, body)])
sst = Table(ss_data, colWidths=[(PW-LM-RM)*0.22,(PW-LM-RM)*0.78], repeatRows=1)
sst.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),white),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[white,HexColor("#f4f6f9")]),
    ("GRID",(0,0),(-1,-1),0.4,LGRAY),("VALIGN",(0,0),(-1,-1),"TOP"),
    ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
    ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
]))
story.append(sst)
story.append(PageBreak())

# ============================================================
# MODULES
# ============================================================
def render_module(module, module_img=None, img_caption=None):
    els = []
    els += module_banner(module["name"], module["subtitle"])
    if module_img and os.path.exists(module_img):
        els += image_block(module_img, caption=img_caption)
    for li, lesson in enumerate(module["lessons"]):
        accent = ACCENTS[li % len(ACCENTS)]
        els += lesson_header(lesson, accent)
        # Topics table
        els.append(Paragraph("<b>Темы урока (конспект-таблица):</b>", h4))
        els.append(topics_table(lesson["topics"]))
        els.append(Spacer(1,4))
        # Cheatsheet
        els.append(Paragraph("<b>⌨ Шпаргалка по командам:</b>", h4))
        els.append(cheat_table(lesson["cheatsheet"], accent=accent))
        els.append(Spacer(1,4))
        # Practice
        els += practice_block(lesson["practice"])
        els.append(Spacer(1,3))
        # Quiz
        els += quiz_block(lesson["quiz"])
        els.append(Spacer(1,3))
        # Resources
        els.append(resources_block(lesson["resources"]))
        els.append(Spacer(1,6))
        els.append(HRFlowable(width="100%", thickness=0.6, color=LGRAY, spaceBefore=2, spaceAfter=6))
    return els

# Module 1 with OSI diagram
story.append(P("МОДУЛЬ 1 · ФУНДАМЕНТ", S("mtitle", parent=h1, fontSize=18, textColor=BLUE)))
story += image_block(os.path.join(ASSETS,"osi.png"), caption="Рис. 1.0 — Модель OSI: 7 уровней, на которых строится вся сетевая безопасность")
story += image_block(os.path.join(ASSETS,"tcpip.png"), caption="Рис. 1.1 — Стек TCP/IP: реальная основа интернета")
story += render_module(MODULE_1)
story.append(PageBreak())

# Module 2 with packet + cia diagrams
story.append(P("МОДУЛЬ 2 · ИНФРАСТРУКТУРА И ЗАЩИТА", S("mtitle2", parent=h1, fontSize=18, textColor=TEAL)))
story += image_block(os.path.join(ASSETS,"packet.png"), caption="Рис. 2.0 — Инкапсуляция пакета: как данные «упаковываются» по уровням")
story += image_block(os.path.join(ASSETS,"cia.png"), caption="Рис. 2.1 — Триада CIA: конфиденциальность, целостность, доступность")
story += image_block(os.path.join(ASSETS,"killchain.png"), caption="Рис. 2.2 — Cyber Kill Chain: этапы атаки и точки разрыва защитником")
story += image_block(os.path.join(ASSETS,"lab.png"), caption="Рис. 2.3 — Изолированная лаборатория: твой полигон для атак на свои ВМ")
story += image_block(os.path.join(ASSETS,"auth.png"), caption="Рис. 2.4 — Аутентификация и авторизация: как работает доступ")
story += render_module(MODULE_2)
story.append(PageBreak())

# Module 3
story.append(P("МОДУЛЬ 3 · ПРОФЕССИОНАЛИЗАЦИЯ", S("mtitle3", parent=h1, fontSize=18, textColor=AMBER)))
story += render_module(MODULE_3)
story.append(PageBreak())

# ============================================================
# MASTER CHEAT SHEET
# ============================================================
story.append(section_header("ОБЩАЯ ТАБЛИЦА-ПАМЯТКА: ИНСТРУМЕНТЫ И КОМАНДЫ", NAVY, size=15))
story.append(Spacer(1,4))
story.append(P("Сводная шпаргалка по всем инструментам курса. Распечатай или держи открытой — это твой «второй мозг» по командам. "
               "Категории: ОС, сети, кодинг, Linux, Windows, крипта, веб, пентест, реверс, защита, облако, DevSecOps, SOC, мобильное, OSINT.", body))
story.append(Spacer(1,4))
# Build cheat master table
cm_header = CHEAT_MASTER[0]
cm_rows = CHEAT_MASTER[1:]
cm_data = [[Paragraph(f"<b>{cm_header[0]}</b>", S("cmh", parent=h4, fontSize=8.5, textColor=white)),
            Paragraph(f"<b>{cm_header[1]}</b>", S("cmh2", parent=h4, fontSize=8.5, textColor=white)),
            Paragraph(f"<b>{cm_header[2]}</b>", S("cmh3", parent=h4, fontSize=8.5, textColor=white)),
            Paragraph(f"<b>{cm_header[3]}</b>", S("cmh4", parent=h4, fontSize=8.5, textColor=white))]]
for row in cm_rows:
    cm_data.append([Paragraph(f"<b>{row[0]}</b>", S("cma", parent=body, fontSize=8, leading=10.5)),
                    Paragraph(row[1].replace("<","&lt;").replace(">","&gt;"), S("cmb", parent=code, fontSize=7.8, leading=10)),
                    Paragraph(row[2], S("cmc", parent=body, fontSize=8, leading=10.5)),
                    Paragraph(row[3], S("cmd", parent=body, fontSize=8, leading=10.5, alignment=TA_CENTER))])
cmt = Table(cm_data, colWidths=[(PW-LM-RM)*0.16,(PW-LM-RM)*0.40,(PW-LM-RM)*0.34,(PW-LM-RM)*0.10], repeatRows=1)
cmt.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),white),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[white,HexColor("#f4f6f9")]),
    ("GRID",(0,0),(-1,-1),0.3,LGRAY),("VALIGN",(0,0),(-1,-1),"TOP"),
    ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
    ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
]))
story.append(cmt)
story.append(PageBreak())

# ============================================================
# GLOSSARY
# ============================================================
story.append(section_header("СЛОВАРЬ ТЕРМИНОВ", TEAL, size=15))
story.append(Spacer(1,4))
gl_header = GLOSSARY[0]
gl_rows = GLOSSARY[1:]
gl_data = [[Paragraph(f"<b>{gl_header[0]}</b>", S("glh", parent=h4, fontSize=8.5, textColor=white)),
            Paragraph(f"<b>{gl_header[1]}</b>", S("glh2", parent=h4, fontSize=8.5, textColor=white))]]
for row in gl_rows:
    gl_data.append([Paragraph(f"<b>{row[0]}</b>", S("gla", parent=body, fontSize=8.5, leading=11)),
                    Paragraph(row[1], S("glb", parent=body, fontSize=8.5, leading=11))])
glt = Table(gl_data, colWidths=[(PW-LM-RM)*0.26,(PW-LM-RM)*0.74], repeatRows=1)
glt.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),TEAL),("TEXTCOLOR",(0,0),(-1,0),white),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[white,HexColor("#f4f6f9")]),
    ("GRID",(0,0),(-1,-1),0.3,LGRAY),("VALIGN",(0,0),(-1,-1),"TOP"),
    ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
    ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
]))
story.append(glt)
story.append(PageBreak())

# ============================================================
# FINAL: How to use, motivation, checklist
# ============================================================
story.append(section_header("КАК НЕ СЛОМАТЬСЯ В ПУТИ: МЕТОДИКА И МОТИВАЦИЯ", AMBER, size=15))
story.append(Spacer(1,4))
story.append(P("<b>1. Режим.</b> 8–10 часов в неделю — это минимум. Лучше 1 час ежедневно, чем 10 часов в выходные. "
               "Мозг консолидирует знания во сне: не зубри до 3 ночи, спи 7–8 часов. Повторение — интервальное (Anki): "
               "новый материал → повтор через 1 день → 3 дня → неделю → месяц.", body))
story.append(Spacer(1,3))
story.append(P("<b>2. Практика > теория.</b> Прочитанное забывается, сделанное руками — остаётся. Каждый урок имеет блок "
               "«Практические упражнения» — выполняй все, без исключений. Веди «журнал практики»: дата, что делал, что получилось, "
               "что не понял, как решил. Через месяц перечитай — увидишь прогресс.", body))
story.append(Spacer(1,3))
story.append(P("<b>3. Лаборатория — твой полигон.</b> С 1-го месяца ставь VirtualBox, поднимай ВМ. К 5-му месяцу у тебя должна быть "
               "своя мини-сеть: атакующая ВМ (Kali), серверная (Ubuntu + сервисы), жертва (Windows в домене). Это не «игрушка» — "
               "это твой тренажёр, на котором ты будешь учиться думать как атакующий и защитник одновременно.", body))
story.append(Spacer(1,3))
story.append(P("<b>4. Портфолио с первого дня.</b> Каждый значимый навык → коммит → push → закреплённый профиль. GitHub — живой резюме: "
               "репозитории с инструментами, writeups, CTF-профиль, bug bounty leaderboard. Работодатели смотрят на код и документацию, "
               "не на диплом.", body))
story.append(Spacer(1,3))
story.append(P("<b>5. Сообщество.</b> ИБ — тусовка. Discord/Telegram-чаты (c0ny, HackTheBox, локальные митапы), conferences (DEF CON, BSides, "
               "0x06, PHDays). Задавай вопросы, отвечай другим, выступай с докладами. Изоляция = выгорание; сообщество = мотор.", body))
story.append(Spacer(1,3))
story.append(P("<b>6. Этика и закон — фундамент карьеры.</b> Никогда не тестируй чужое без письменного разрешения. Веди «журнал этики»: "
               "какие действия были легальны и почему. Это защищает тебя юридически и формирует professional identity. Баунти и пентест — "
               "это легальная профессия, если соблюдать правила.", body))
story.append(Spacer(1,6))
story.append(P("<b>Чек-лист готовности к следующему этапу:</b>", h4))
checklist = [
    "Модуль 1: можешь объяснить модель OSI на пальцах; написал сканер портов и лог-парсер на Python; поднял домен в ВМ.",
    "Модуль 2: нашёл SQL-инъекцию вручную и через sqlmap; прошёл 5+ HTB easy машин; развернул Wazuh и поймал брутфорс.",
    "Модуль 3: сдал Security+ или eJPT; опубликовал 1+ writeup; прошёл SOC Level 1 на THM; have GitHub-портфолио с 3+ repos.",
    "Сквозное: 60+ WPM слепой печати; читаю тех.документацию на английском; веду конспекты в Obsidian; участвую в 1 сообществе.",
]
for c in checklist:
    story.append(Paragraph(f"&bull; {c}", S("cl", parent=body, fontSize=9, leading=12, leftIndent=10)))
story.append(Spacer(1,8))
story.append(HRFlowable(width="100%", thickness=1, color=LGRAY, spaceBefore=4, spaceAfter=6))
story.append(P("<b>Последнее слово учителя.</b> Этот план — карта, но идти придётся самому. Будут моменты, когда всё бесит: "
               "сети не идут, эксплойт не работает, тест провален. Это нормально — так учатся все специалисты, которых ты уважаешь. "
               "Не сравнивай себя с «успешными хакерами» из интернета (они часто выдумывают успех). Сравнивай себя со собой вчерашним. "
               "14–18 месяцев пролетят в любом случае — вопрос только в том, кем ты выйдешь с другой стороны. Удачи. Я в тебя верю.", 
               S("final", parent=body, fontSize=10, leading=14, alignment=TA_JUSTIFY)))
story.append(Spacer(1,6))
story.append(P("— Твой наставник по кибербезопасности", S("sign", parent=body, fontSize=9, textColor=GRAY, alignment=2)))

# ---------- Build ----------
doc.build(story)
print("PDF built:", OUT)
print("Size:", os.path.getsize(OUT), "bytes")