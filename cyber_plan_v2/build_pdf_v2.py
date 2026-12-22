# -*- coding: utf-8 -*-
"""Генератор PDF v2 — книжный дизайн, много иллюстраций, воздух."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak, NextPageTemplate, HRFlowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "cyber_plan", "assets2")
OUT = os.path.join(HERE, "План_обучения_кибербезопасность_v2.pdf")
sys.path.insert(0, os.path.join(HERE, "..", "cyber_plan"))

# ---------- Fonts ----------
FDIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Arial", os.path.join(FDIR,"arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FDIR,"arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(FDIR,"ariali.ttf")))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", os.path.join(FDIR,"arialbi.ttf")))
pdfmetrics.registerFont(TTFont("Consolas", os.path.join(FDIR,"consola.ttf")))
pdfmetrics.registerFont(TTFont("Consolas-Bold", os.path.join(FDIR,"consolab.ttf")))
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-BoldItalic")
registerFontFamily("Consolas", normal="Consolas", bold="Consolas-Bold", italic="Consolas", boldItalic="Consolas-Bold")

# ---------- Palette ----------
NAVY    = HexColor("#0F172A")
INK     = HexColor("#1E293B")
BLUE    = HexColor("#2563EB")
SKY     = HexColor("#60A5FA")
PALEBLUE= HexColor("#DBEAFE")
TEAL    = HexColor("#0D9488")
PALETEAL= HexColor("#CCFBF1")
AMBER   = HexColor("#D97706")
PALEAMBER=HexColor("#FEF3C7")
RED     = HexColor("#DC2626")
PALERED = HexColor("#FEE2E2")
GREEN   = HexColor("#059669")
PALEGREEN=HexColor("#D1FAE5")
PURPLE  = HexColor("#7C3AED")
PALEPURPLE=HexColor("#EDE9FE")
GRAY    = HexColor("#64748B")
LGRAY   = HexColor("#E2E8F0")
WHITE   = white
CREAM   = HexColor("#FFFBEB")
PAGEBG  = HexColor("#F8FAFC")

def lighter(c, f):
    r,g,b = c.red, c.green, c.blue
    return HexColor("#%02X%02X%02X" % (int(r*255+(255-r*255)*f), int(g*255+(255-g*255)*f), int(b*255+(255-b*255)*f)))

ACCENTS = [(BLUE,PALEBLUE),(TEAL,PALETEAL),(AMBER,PALEAMBER),(GREEN,PALEGREEN),(PURPLE,PALEPURPLE)]

# ---------- Styles ----------
def S(**kw):
    """ParagraphStyle с гарантией font family: reportlab НЕ наследует fontName
    через parent, поэтому всегда мапим на Arial/Consolas семейство."""
    parent = kw.pop("parent", None)
    fn = kw.get("fontName")
    if fn is None:
        # наследуем от родителя или ставим Arial
        fn = parent.fontName if parent is not None else "Arial"
        kw["fontName"] = fn
    # для обычных стилей (не Bold/Italic) регистрируем маппинг жирного/курсива
    if fn == "Arial":
        from reportlab.lib.fonts import addMapping
        addMapping("Arial", 1, 0, "Arial-Bold")
        addMapping("Arial", 0, 1, "Arial-Italic")
        addMapping("Arial", 1, 1, "Arial-BoldItalic")
    return ParagraphStyle(**kw)

body  = S(name="body", fontName="Arial", fontSize=9.5, leading=14, textColor=INK, alignment=TA_LEFT, spaceAfter=4)
# глобальный маппинг семейства Arial — на случай <b>/<i> внутри любых стилей
from reportlab.lib.fonts import addMapping
addMapping("Arial", 1, 0, "Arial-Bold")
addMapping("Arial", 0, 1, "Arial-Italic")
addMapping("Arial", 1, 1, "Arial-BoldItalic")
bodyJ = S(name="bodyJ", parent=body, alignment=TA_JUSTIFY)
small = S(name="small", parent=body, fontSize=8, leading=11, textColor=GRAY)
cap   = S(name="cap", parent=body, fontSize=8, leading=10.5, textColor=GRAY, alignment=TA_CENTER)
h1    = S(name="h1", parent=body, fontName="Arial-Bold", fontSize=21, leading=26, textColor=NAVY, spaceBefore=4, spaceAfter=8)
h2    = S(name="h2", parent=body, fontName="Arial-Bold", fontSize=14.5, leading=18, textColor=NAVY, spaceBefore=2, spaceAfter=5)
h3    = S(name="h3", parent=body, fontName="Arial-Bold", fontSize=11, leading=14, textColor=NAVY, spaceBefore=6, spaceAfter=3)
code  = S(name="code", parent=body, fontName="Consolas", fontSize=8.3, leading=11.5, textColor=INK)
quizQ = S(name="quizQ", parent=body, fontName="Arial-Bold", fontSize=9.5, leading=13, spaceBefore=5)
quizA = S(name="quizA", parent=body, fontSize=8.8, leading=12, textColor=INK, leftIndent=8)

# ---------- Page geometry ----------
PW, PH = A4
LM = RM = 17*mm
TM = 22*mm
BM = 17*mm
CW = PW - LM - RM   # content width

def on_page(canvas, doc):
    canvas.saveState()
    # page background band top
    canvas.setFillColor(PAGEBG)
    canvas.rect(0, PH-14*mm, PW, 14*mm, fill=1, stroke=0)
    canvas.setStrokeColor(LGRAY); canvas.setLineWidth(0.5)
    canvas.line(LM, PH-14*mm, PW-RM, PH-14*mm)
    canvas.setFont("Arial", 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(LM, PH-9.5*mm, "План обучения кибербезопасности · от нуля до специалиста")
    canvas.drawRightString(PW-RM, PH-9.5*mm, "стр. %d" % canvas.getPageNumber())
    # footer accent line + text
    canvas.setStrokeColor(HEXACCENT); canvas.setLineWidth(1.2)
    canvas.line(LM, 12*mm, PW-RM, 12*mm)
    canvas.setFont("Arial", 7.5); canvas.setFillColor(GRAY)
    canvas.drawCentredString(PW/2, 8*mm, "CyberTracker · учебный план 2026")
    canvas.restoreState()

HEXACCENT = BLUE  # module accent, set before build sections via global swap below

def on_page_mod(canvas, doc):
    global HEXACCENT
    canvas.saveState()
    canvas.setFillColor(PAGEBG)
    canvas.rect(0, PH-14*mm, PW, 14*mm, fill=1, stroke=0)
    canvas.setStrokeColor(LGRAY); canvas.setLineWidth(0.5)
    canvas.line(LM, PH-14*mm, PW-RM, PH-14*mm)
    canvas.setFont("Arial", 7.5); canvas.setFillColor(GRAY)
    canvas.drawString(LM, PH-9.5*mm, doc.course_title if hasattr(doc, "course_title") else "План обучения кибербезопасности")
    canvas.drawRightString(PW-RM, PH-9.5*mm, "стр. %d" % canvas.getPageNumber())
    canvas.setStrokeColor(HEXACCENT); canvas.setLineWidth(1.2)
    canvas.line(LM, 12*mm, PW-RM, 12*mm)
    canvas.setFont("Arial", 7.5); canvas.setFillColor(GRAY)
    canvas.drawCentredString(PW/2, 8*mm, "CyberTracker · учебный план 2026")
    canvas.restoreState()

def cover_page(canvas, doc):
    canvas.saveState()
    # Full navy cover
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, PW, PH, fill=1, stroke=0)
    # decorative dot grid (top-right corner)
    canvas.setFillColor(HexColor("#1E293B"))
    for i in range(0, 12):
        for j in range(0, 14):
            canvas.circle(PW-LM-(j*16), PH-20*mm-(i*16), 1.1, fill=1, stroke=0)
    # three accent bars above title
    canvas.setFillColor(BLUE);  canvas.rect(LM, PH-92*mm, 38*mm, 2.6*mm, fill=1, stroke=0)
    canvas.setFillColor(TEAL);  canvas.rect(LM+41*mm, PH-92*mm, 38*mm, 2.6*mm, fill=1, stroke=0)
    canvas.setFillColor(AMBER); canvas.rect(LM+82*mm, PH-92*mm, 38*mm, 2.6*mm, fill=1, stroke=0)
    # Title block
    canvas.setFillColor(WHITE)
    canvas.setFont("Arial-Bold", 33)
    canvas.drawString(LM, PH-74*mm, "ПЛАН ОБУЧЕНИЯ")
    # second title line: КИБЕР (sky) + БЕЗОПАСНОСТИ (white) — measure precisely
    canvas.setFont("Arial-Bold", 33)
    part1 = "КИБЕР-"
    w1 = pdfmetrics.stringWidth(part1, "Arial-Bold", 33)
    canvas.setFillColor(HexColor("#60A5FA"))
    canvas.drawString(LM, PH-86*mm, part1)
    canvas.setFillColor(WHITE)
    canvas.drawString(LM + w1, PH-86*mm, "БЕЗОПАСНОСТИ")
    # subtitle
    canvas.setFillColor(HexColor("#94A3B8"))
    canvas.setFont("Arial", 13)
    canvas.drawString(LM, PH-98*mm, "от полного новичка до специалиста")
    # meta chips (single row, measured widths)
    chips = [("16 уроков", BLUE), ("3 модуля", TEAL), ("14–18 месяцев", AMBER), ("с практикой", GREEN)]
    x = LM
    canvas.setFont("Arial", 9.5)
    for label, col in chips:
        w = pdfmetrics.stringWidth(label, "Arial", 9.5) + 9*mm
        canvas.setFillColor(col)
        canvas.roundRect(x, PH-112*mm, w, 7.5*mm, 3.7*mm, fill=1, stroke=0)
        canvas.setFillColor(WHITE)
        canvas.drawString(x+4.5*mm, PH-109.6*mm, label)
        x += w + 3.5*mm
    # bottom text
    canvas.setFillColor(HexColor("#475569"))
    canvas.setFont("Arial", 9)
    canvas.drawString(LM, 30*mm, "конспекты · схемы · шпаргалки · практика · тесты с ответами")
    canvas.drawString(LM, 24*mm, "составлен экспертом по ИБ · декабрь 2026 · v2 (книжное издание)")
    canvas.restoreState()

# ---------- Documents with multiple templates ----------
def build_doc(sections):
    """sections: list of (template_id, onpage_func)"""
    pass

# ---------- Helpers ----------
def P(text, style=body):
    return Paragraph(text, style)

def img(name, max_w=None, caption=None):
    """Вставляем иллюстрацию на ШИРИНУ колонки (DPI-aware), а не пиксель-в-пиксель.
    PNG генерятся при 180 dpi, поэтому делим пиксели на 180/72 — получаем корректные points."""
    path = os.path.join(ASSETS, name)
    els = []
    if not os.path.exists(path):
        els.append(P("<i>[нет изображения: %s]</i>" % name, cap))
        return els
    from PIL import Image as PILImage
    w0, h0 = PILImage.open(path).size
    max_w = max_w or CW
    # PNG сохранены при 180 dpi → 1 pt = 2.5 px. Фиксируем физическую ширину.
    target_w = min(max_w, w0 / (180.0/72.0))
    scale = target_w / w0
    img_flow = Image(path, width=w0*scale, height=h0*scale)
    img_flow.hAlign = "CENTER"
    els.append(img_flow)
    if caption:
        els.append(Spacer(1, 2))
        els.append(P(caption, cap))
    els.append(Spacer(1, 6))
    return els

def hrule(color=LGRAY, w="100%", thickness=0.8):
    return HRFlowable(width=w, thickness=thickness, color=color, spaceBefore=4, spaceAfter=6)

def banner(title_text, subtitle_text, accent, pale):
    """Big lesson banner with accent."""
    t = Table([[Paragraph("<b>%s</b>" % title_text,
               S(name="bt", fontName="Arial-Bold", fontSize=15, leading=19, textColor=WHITE)),
                Paragraph(subtitle_text,
               S(name="bs", fontName="Arial", fontSize=8.5, leading=11, textColor=HexColor("#E2E8F0"), alignment=2))]],
              colWidths=[CW*0.72, CW*0.28])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),accent),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),10),
        ("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7),
    ]))
    return [t, Spacer(1, 6)]

def callout(title_text, text, accent, pale):
    """Одна таблица-выноска: цветной фон + акцентная полоса слева."""
    inner = Table([[
                 Paragraph("<b>%s</b>" % title_text,
                         S(name="cot", fontName="Arial-Bold", fontSize=9, leading=12, textColor=accent))],
                 [Paragraph(esc(text), S(name="cob", fontName="Arial", fontSize=8.8, leading=12, textColor=INK))]],
              colWidths=[CW-16*mm])
    inner.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),pale),
        ("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
        ("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
    ]))
    outer = Table([["", inner]], colWidths=[2.2*mm, CW-2.2*mm])
    outer.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(0,0),accent),
        ("BACKGROUND",(1,0),(1,0),pale),
        ("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),
    ]))
    return [Spacer(1,3), outer, Spacer(1,3)]

def code_block(text, accent=GRAY):
    lines = text.strip("\n").split("\n")
    rows = [[Paragraph(ln.replace(" ","&nbsp;").replace("<","&lt;").replace(">","&gt;"), code)] for ln in lines]
    t = Table(rows, colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),HexColor("#F1F5F9")),
        ("LINEBEFORE",(0,0),(0,-1),2,accent),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),1.5),("BOTTOMPADDING",(0,0),(-1,-1),1.5),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
    ]))
    return t

def esc(s):
    """Escape HTML special chars for reportlab paragraphs."""
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def two_col_table(rows, accent, pale, headers=("Тема","Содержание"), widths=(0.26,0.74), fs=8.6, bold_first=True):
    data = [[Paragraph("<b>%s</b>" % headers[0], S(name="t1h", fontName="Arial-Bold", fontSize=fs, leading=fs+3, textColor=WHITE)),
             Paragraph("<b>%s</b>" % headers[1], S(name="t2h", fontName="Arial-Bold", fontSize=fs, leading=fs+3, textColor=WHITE))]]
    for i, (a, b) in enumerate(rows):
        first = ("<b>%s</b>" % esc(a)) if bold_first else esc(a)
        data.append([Paragraph(first, S(name="t1", fontName="Arial", fontSize=fs, leading=fs+3.4, textColor=NAVY)),
                     Paragraph(esc(b), S(name="t2", fontName="Arial", fontSize=fs, leading=fs+3.4, textColor=INK))])
    t = Table(data, colWidths=[CW*widths[0], CW*widths[1]], repeatRows=1)
    style = [
        ("BACKGROUND",(0,0),(-1,0),accent),
        ("TEXTCOLOR",(0,0),(-1,0),WHITE),
        ("GRID",(0,1),(-1,-1),0.4,LGRAY),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),3.5),
    ]
    for i in range(1, len(data)):
        style.append(("BACKGROUND",(0,i),(-1,i), WHITE if i%2==1 else lighter(pale,0.55)))
    t.setStyle(TableStyle(style))
    return t

def quiz_table(quiz):
    data = [[Paragraph("<b>№</b>", S(name="q1", fontName="Arial-Bold", fontSize=8.5, leading=11.5, textColor=WHITE)),
             Paragraph("<b>Утверждение / вопрос</b>", S(name="q2", fontName="Arial-Bold", fontSize=8.5, leading=11.5, textColor=WHITE)),
             Paragraph("<b>Ответ</b>", S(name="q3", fontName="Arial-Bold", fontSize=8.5, leading=11.5, textColor=WHITE)),
             Paragraph("<b>Почему</b>", S(name="q4", fontName="Arial-Bold", fontSize=8.5, leading=11.5, textColor=WHITE))]]
    for i, (q, ans, expl) in enumerate(quiz, 1):
        ans_hex = "#059669" if ans.startswith("Верно") else ("#DC2626" if ans.startswith("Неверно") else "#D97706")
        data.append([
            Paragraph("<b>%d</b>" % i, S(name="qn", fontName="Arial-Bold", fontSize=8.5, leading=11.5, textColor=GRAY)),
            Paragraph(esc(q), S(name="qq", fontName="Arial", fontSize=8.5, leading=11.5, textColor=INK)),
            Paragraph("<b><font color='%s'>%s</font></b>" % (ans_hex, esc(ans)),
                      S(name="qa", fontName="Arial-Bold", fontSize=8.3, leading=11, textColor=INK)),
            Paragraph(esc(expl), S(name="qe", fontName="Arial", fontSize=8, leading=10.8, textColor=INK)),
        ])
    t = Table(data, colWidths=[CW*0.05, CW*0.34, CW*0.13, CW*0.48], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),RED),
        ("GRID",(0,0),(-1,-1),0.4,LGRAY),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
        ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
    ]))
    return t

def practice_list(items, accent=GREEN):
    els = []
    for i, it in enumerate(items, 1):
        els.append(Spacer(1, 1.5))
        els.append(Paragraph("<b><font color='#059669'>%d.</font></b> %s" % (i, esc(it)),
                   S(name="pr", fontName="Arial", fontSize=8.9, leading=12.2, textColor=INK, leftIndent=6)))
    return els

def resources_line(res):
    items = " · ".join(res)
    return P("<b><font color='#64748B'>Ресурсы:</font></b> <font color='#64748B'>%s</font>" % items, small)

def section_divider(title_text, accent, pale):
    t = Table([[""]], colWidths=[CW], rowHeights=[10*mm])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),accent),
    ]))
    # overlay text via flowable in same cell — use nested
    inner = Paragraph("<b>%s</b>" % title_text, S(name="sd", fontName="Arial-Bold", fontSize=15, leading=19, textColor=WHITE))
    t2 = Table([[inner]], colWidths=[CW], rowHeights=[10*mm])
    t2.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),accent),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("LEFTPADDING",(0,0),(-1,-1),10),
    ]))
    return [Spacer(1,4), t2, Spacer(1,6)]

# ============================================================
# IMPORT CONTENT
# ============================================================
from content_part1 import MODULE_1
from content_part2 import MODULE_2
from content_part3 import MODULE_3, SOFT_SKILLS, CHEAT_MASTER, GLOSSARY

MODULE_META = {
    1: {"name": "МОДУЛЬ 1 · ФУНДАМЕНТ", "accent": BLUE, "pale": PALEBLUE,
        "diagrams": ["osi.png","tcpip.png"], "divider": "ФУНДАМЕНТ: как всё устроено",
        "intro": "Шесть уроков, на которых стоит всё остальное: компьютер и ОС, сети, Python, криптография, Git и Linux. Здесь ты закладываешь ментальные модели — без них дальнейшее превращается в заучивание команд без понимания."},
    2: {"name": "МОДУЛЬ 2 · АТАКА И ЗАЩИТА", "accent": TEAL, "pale": PALETEAL,
        "diagrams": ["web_request.png","owasp.png","pentest_cycle.png","defense_in_depth.png","cloud_models.png","zero_trust.png"], "divider": "ИНФРАСТРУКТУРА, АТАКА И ЗАЩИТА",
        "intro": "Шесть уроков о том, как ломаются реальные системы и как их чинят: веб-пентест, разведка, реверс-инженерия, защита сети, облака и контейнеры. Здесь ты впервые бьёшь по своим ВМ — легально и с методологией."},
    3: {"name": "МОДУЛЬ 3 · ПРОФЕССИОНАЛИЗАЦИЯ", "accent": AMBER, "pale": PALEAMBER,
        "diagrams": ["mitre.png","bounty_flow.png","devsecops.png","soc_flow.png"], "divider": "ПРОФЕССИЯ: SOC, баунти, DevSecOps",
        "intro": "Четыре урока о взрослой работе: SOC и работа с инцидентами, мобильный/API-пентест и баунти, DevSecOps и карьерная стратегия. Здесь план превращается в профессию и деньги."},
}

LESSON_DIAGRAMS = {
    # lesson index (1-based) -> list of (file, caption)
    1:  [("lab.png", "Рис. 1.1 — Твоя будущая лаборатория: атакующая ВМ, сервер и SIEM, наблюдающий за тобой")],
    2:  [("osi.png", "Рис. 2.1 — Модель OSI: 7 уровней, на которых построена вся сетевая безопасность"),
         ("packet.png", "Рис. 2.2 — Инкапсуляция: каждый уровень надевает свою «конвертную вкладку" )],
    3:  [("py_flow.png", "Рис. 3.1 — Путь кода: от твоего .py файла до процесса в памяти"),
         ("py_types.png", "Рис. 3.2 — Типы данных как коробочки: тип определяет поведение")],
    4:  [("crypto_sym.png", "Рис. 4.1 — Симметричное vs асимметричное шифрование: в чём принципиальная разница"),
         ("hash_passwords.png", "Рис. 4.2 — Как хранят пароли: от ужасного MD5 до bcrypt/argon2")],
    5:  [("lab.png", "Рис. 5.1 — Лабораторная сеть: три ВМ, три роли — атакующий, сервер, наблюдатель")],
    6:  [("week_rhythm.png", "Рис. 6.1 — Неделя ученика: ритм, который ведёт к результату без выгорания")],
    7:  [("web_request.png", "Рис. 7.1 — Анатомия веб-запроса: 6 остановок от клика до базы данных"),
         ("owasp.png", "Рис. 7.2 — OWASP Top 10: десерт веб-уязвимостей, который ты будешь есть годами")],
    8:  [("pentest_cycle.png", "Рис. 8.1 — Методология пентеста: замкнутый цикл, который воспроизводят профессионалы")],
    9:  [("cia.png", "Рис. 9.1 — Триада CIA и defense-in-depth: любая защита — баланс трёх")],
    10: [("cloud_models.png", "Рис. 10.1 — Облачные модели: чем выше уровень, тем меньше твоя зона, но данные всегда твои")],
    11: [("zero_trust.png", "Рис. 11.1 — Смена парадигмы: периметр vs Zero Trust")],
    12: [("soc_flow.png", "Рис. 12.1 — Жизненный цикл алерта: от события до обучения правила")],
    13: [("mitre.png", "Рис. 13.1 — MITRE ATT&CK: карта техник реальных атакующих")],
    14: [("bounty_flow.png", "Рис. 14.1 — Жизненный цикл баунти-охоты: от scope до выплаты")],
    15: [("devsecops.png", "Рис. 15.1 — DevSecOps: безопасность в каждом коммите")],
    16: [("career.png", "Рис. 16.1 — Карьерная развилка: три ветки из одного фундамента"),
         ("portfolio.png", "Рис. 16.2 — Четыре столпа портфолио")],
}

SOFT_DIAGRAMS = [("roadmap.png", "Рис. 0.1 — Дорожная карта: 4 этапа и сквозные навыки"),
                 ("week_rhythm.png", "Рис. 0.2 — Как выглядит неделя ученика")]

story = []

def module_render(module, mod_num):
    meta = MODULE_META[mod_num]
    accent, pale = meta["accent"], meta["pale"]
    els = []
    els += section_divider(meta["name"], accent, pale)
    # module subtitle from content (красивое вступление модуля)
    if module.get("subtitle"):
        els.append(P(esc(module["subtitle"]), bodyJ))
    els.append(P(meta["intro"], bodyJ))
    els.append(Spacer(1, 4))
    # module opener diagram (first one)
    if meta["diagrams"]:
        els += img(meta["diagrams"][0])
    for li, lesson in enumerate(module["lessons"], 1):
        abs_idx = (mod_num-1)*6 + li
        # ---- lesson banner ----
        els += banner(lesson["title"], lesson["time"], accent, pale)
        # goal callout
        els += callout("ЦЕЛЬ УРОКА", lesson["goal"], accent, pale)
        # lesson-specific diagrams
        for fname, captext in LESSON_DIAGRAMS.get(abs_idx, []):
            els += img(fname, caption=captext)
        # topics table
        els.append(P("<b>Темы урока</b>", h3))
        els.append(two_col_table(lesson["topics"], accent, pale))
        els.append(Spacer(1, 4))
        # cheatsheet
        els.append(P("<b>Шпаргалка: команды и инструменты</b>", h3))
        els.append(two_col_table(lesson["cheatsheet"], accent, pale,
                                 headers=("Что нужно","Команды / инструменты"), widths=(0.28,0.72), fs=8.2))
        els.append(Spacer(1, 4))
        # practice
        els.append(P("<b>Практические упражнения</b>", h3))
        els += practice_list(lesson["practice"])
        els.append(Spacer(1, 3))
        # quiz
        els.append(P("<b>Тест для самопроверки</b> — <font color='#64748B'>ответы в той же таблице</font>", h3))
        els.append(quiz_table(lesson["quiz"]))
        els.append(Spacer(1, 3))
        els.append(resources_line(lesson["resources"]))
        els.append(hrule())
    return els

# ============================================================
# STORY
# ============================================================
# --- Cover (first page uses cover_page) ---
story.append(Spacer(1, 230*mm))
story.append(PageBreak())

# --- Roadmap spread ---
story.append(P("Дорожная карта", h1))
story += img("roadmap.png", caption="Рис. 0.1 — Четыре этапа пути: фундамент → атака и защита → профессия → мастерство")
story.append(Spacer(1, 2))
story.append(P("План построен по принципу «от фундамента к профессии». Общее время — <b>14–18 месяцев</b> при 8–10 часах в неделю. "
               "Сквозные навыки (слепая печать, английский, Git, конспекты) идут фоном <b>всю дорогу</b> — см. следующий разворот.", bodyJ))
story.append(Spacer(1, 4))
story += img("week_rhythm.png", caption="Рис. 0.2 — Недельный ритм: 5 дней по 2 часа + лабораторный выходной")
els_ov = []
ov_rows = [
    ("Модуль 1 · Фундамент", "Уроки 1–6", "1–4 мес", "ОС, сети, Python, криптография, Git, своя лаборатория"),
    ("Модуль 2 · Атака и защита", "Уроки 7–12", "5–9 мес", "Веб-пентест, реверс, защита сети, облака, containers, мини-SOC"),
    ("Модуль 3 · Профессионализация", "Уроки 13–16", "10–14 мес", "SOC/Blue Team, баунти, DevSecOps, сертификации, карьера"),
]
story.append(two_col_table([(a, "%s · %s — %s" % (b, c, d)) for a,b,c,d in ov_rows],
                           NAVY, PALEBLUE, headers=("Модуль","Уроки · сроки · результат"), widths=(0.30,0.70), fs=9))
story.append(PageBreak())

# --- Soft skills ---
story.append(P("Сквозные навыки — вся дорога", h1))
story.append(P("Эти навыки развиваются <b>параллельно всем модулям</b>, фоном, каждый день. Без них профессиональный рост замедляется вдвое.", bodyJ))
story.append(Spacer(1, 4))
story.append(two_col_table(SOFT_SKILLS["items"], PURPLE, PALEPURPLE, headers=("Навык","Что и зачем"), widths=(0.22,0.78), fs=8.8))
story.append(PageBreak())

# --- Modules ---
story += module_render(MODULE_1, 1)
story.append(PageBreak())
story += module_render(MODULE_2, 2)
story.append(PageBreak())
story += module_render(MODULE_3, 3)
story.append(PageBreak())

# --- Master cheat sheet ---
story += section_divider("ОБЩАЯ ШПАРГАЛКА: ВСЕ ИНСТРУМЕНТЫ И КОМАНДЫ", NAVY, PALEBLUE)
cm_header = CHEAT_MASTER[0]
cm_rows = CHEAT_MASTER[1:]
data = [[Paragraph("<b>%s</b>" % cm_header[0], S(name="m1", fontName="Arial-Bold", fontSize=8, leading=10.5, textColor=WHITE)),
         Paragraph("<b>%s</b>" % cm_header[1], S(name="m2", fontName="Arial-Bold", fontSize=8, leading=10.5, textColor=WHITE)),
         Paragraph("<b>%s</b>" % cm_header[2], S(name="m3", fontName="Arial-Bold", fontSize=8, leading=10.5, textColor=WHITE)),
         Paragraph("<b>%s</b>" % cm_header[3], S(name="m4", fontName="Arial-Bold", fontSize=8, leading=10.5, textColor=WHITE))]]
for row in cm_rows:
    data.append([Paragraph("<b>%s</b>" % esc(row[0]), S(name="ma", fontName="Arial", fontSize=7.8, leading=10, textColor=NAVY)),
                 Paragraph(esc(row[1]), S(name="mb", fontName="Consolas", fontSize=7.4, leading=9.6, textColor=INK)),
                 Paragraph(esc(row[2]), S(name="mc", fontName="Arial", fontSize=7.8, leading=10, textColor=INK)),
                 Paragraph(esc(row[3]), S(name="md", fontName="Arial", fontSize=7.8, leading=10, textColor=INK, alignment=TA_CENTER))])
t = Table(data, colWidths=[CW*0.16, CW*0.40, CW*0.34, CW*0.10], repeatRows=1)
style = [("BACKGROUND",(0,0),(-1,0),NAVY),("GRID",(0,0),(-1,-1),0.3,LGRAY),
         ("VALIGN",(0,0),(-1,-1),"TOP"),
         ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
         ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]
for i in range(1, len(data)):
    style.append(("BACKGROUND",(0,i),(-1,i), WHITE if i%2==1 else HexColor("#F8FAFC")))
t.setStyle(TableStyle(style))
story.append(t)
story.append(PageBreak())

# --- Glossary ---
story += section_divider("СЛОВАРЬ ТЕРМИНОВ", TEAL, PALETEAL)
gl_header = GLOSSARY[0]
gl_rows = GLOSSARY[1:]
data = [[Paragraph("<b>%s</b>" % gl_header[0], S(name="g1", fontName="Arial-Bold", fontSize=8.5, leading=11, textColor=WHITE)),
         Paragraph("<b>%s</b>" % gl_header[1], S(name="g2", fontName="Arial-Bold", fontSize=8.5, leading=11, textColor=WHITE))]]
for row in gl_rows:
    data.append([Paragraph("<b>%s</b>" % esc(row[0]), S(name="ga", fontName="Arial", fontSize=8.5, leading=11.4, textColor=NAVY)),
                 Paragraph(esc(row[1]), S(name="gb", fontName="Arial", fontSize=8.5, leading=11.4, textColor=INK))])
t = Table(data, colWidths=[CW*0.26, CW*0.74], repeatRows=1)
style = [("BACKGROUND",(0,0),(-1,0),TEAL),("GRID",(0,0),(-1,-1),0.3,LGRAY),
         ("VALIGN",(0,0),(-1,-1),"TOP"),
         ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
         ("TOPPADDING",(0,0),(-1,-1),2.5),("BOTTOMPADDING",(0,0),(-1,-1),2.5)]
for i in range(1, len(data)):
    style.append(("BACKGROUND",(0,i),(-1,i), WHITE if i%2==1 else lighter(PALETEAL,0.5)))
t.setStyle(TableStyle(style))
story.append(t)
story.append(PageBreak())

# --- Final ---
story += section_divider("МЕТОДИКА: КАК НЕ СЛОМАТЬСЯ В ПУТИ", AMBER, PALEAMBER)
rules = [
    ("Режим", "8–10 часов в неделю — минимум. Лучше 1 час ежедневно, чем 10 в выходные. Мозг консолидирует знания во сне: спи 7–8 часов. Повторение интервальное: новый материал → 1 день → 3 дня → неделя → месяц (Anki)."),
    ("Практика > теория", "Прочитанное забывается, сделанное руками — остаётся. Выполняй все упражнения. Веди «журнал практики»: дата, что делал, что получилось, что не понял."),
    ("Лаборатория с 1-го месяца", "К 5-му месяцу у тебя должна быть мини-сеть: Kali-атакующая ВМ, Ubuntu-сервер с сервисами, Windows-«жертва». Это тренажёр, на котором ты думаешь как атакующий и защитник одновременно."),
    ("Портфолио с первого дня", "Каждый значимый навык → коммит → push. GitHub — живое резюме: работодатели смотрят на код и документацию, не на диплом."),
    ("Сообщество", "ИБ — тусовка. Discord/Telegram-чаты, митапы, конференции. Изоляция = выгорание; сообщество = мотор."),
    ("Этика и закон", "Никогда не тестируй чужое без письменного разрешения. Веди «журнал этики». Это защищает тебя юридически и формирует профессиональную идентичность."),
]
story.append(two_col_table(rules, AMBER, PALEAMBER, headers=("Правило","Суть"), widths=(0.22,0.78), fs=8.8))
story.append(Spacer(1, 6))
story.append(P("<b>Чек-лист готовности к следующему этапу</b>", h3))
checklist = [
    "Модуль 1: объясняешь OSI на пальцах; написал сканер портов и лог-парсер на Python; поднял домен в ВМ.",
    "Модуль 2: нашёл SQL-инъекцию вручную и через sqlmap; прошёл 5+ HTB easy; развернул Wazuh и поймал брутфорс.",
    "Модуль 3: сдал Security+ или eJPT; опубликовал writeup; прошёл SOC Level 1 на THM; GitHub с 3+ репо.",
    "Сквозное: 60+ WPM печати; читаешь техдоку на английском; Obsidian с конспектами; 1 сообщество.",
]
for c in checklist:
    story.append(Paragraph("• %s" % c, S(name="chk", fontName="Arial", fontSize=9, leading=12.5, leftIndent=8)))
story.append(Spacer(1, 8))
story.append(HRFlowable(width="100%", thickness=1, color=LGRAY, spaceBefore=4, spaceAfter=6))
story.append(P("<b>Последнее слово учителя.</b> Этот план — карта, но идти придётся самому. Будут моменты, когда всё бесит: сети не идут, "
               "эксплойт не работает, тест провален. Это нормально — так учатся все специалисты, которых ты уважаешь. Не сравнивай себя с "
               "«успешными хакерами» из интернета. Сравнивай себя со собой вчерашним. 14–18 месяцев пролетят в любом случае — вопрос лишь в том, "
               "кем ты выйдешь с другой стороны. Удачи. Я в тебя верю.", bodyJ))
story.append(Spacer(1, 4))
story.append(P("— Твой наставник по кибербезопасности", S(name="sign", fontName="Arial-Italic", fontSize=9, textColor=GRAY, alignment=2)))

# ============================================================
# BUILD with cover template
# ============================================================
doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title="План обучения кибербезопасности v2", author="Эксперт по ИБ")
frame_cover = Frame(0, 0, PW, PH, id="cover")
frame_body  = Frame(LM, BM, CW, PH-TM-BM, id="body")
doc.addPageTemplates([
    PageTemplate(id="Cover", frames=[frame_cover], onPage=cover_page),
    PageTemplate(id="Body", frames=[frame_body], onPage=on_page_mod),
])
# first story element after cover triggers switch
story.insert(0, NextPageTemplate("Body"))
doc.build(story)
print("PDF built:", OUT)
print("Size:", os.path.getsize(OUT), "bytes")