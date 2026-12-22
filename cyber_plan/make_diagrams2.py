# -*- coding: utf-8 -*-
"""Генератор иллюстраций v2 — современный книжный дизайн.
Запуск: python make_diagrams2.py  (на хосте, где есть matplotlib)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Polygon, Rectangle, Wedge
from matplotlib.path import Path
import matplotlib.patches as mpatches
import os, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets2")
os.makedirs(OUT, exist_ok=True)

# ---------- Палитра (современная, как в O'Reilly / Manning) ----------
NAVY    = "#0F172A"
DEEP    = "#1E293B"
BLUE    = "#2563EB"
SKY     = "#60A5FA"
PALEBLUE= "#DBEAFE"
TEAL    = "#0D9488"
PALETEAL= "#CCFBF1"
CYAN    = "#06B6D4"
PALECYAN= "#CFFAFE"
AMBER   = "#D97706"
PALEAMBER="#FEF3C7"
ORANGE  = "#EA580C"
PALEORANGE="#FFEDD5"
RED     = "#DC2626"
PALERED = "#FEE2E2"
GREEN   = "#059669"
PALEGREEN="#D1FAE5"
PURPLE  = "#7C3AED"
PALEPURPLE="#EDE9FE"
PINK    = "#DB2777"
PALEPINK= "#FCE7F3"
GRAY    = "#64748B"
LGRAY   = "#E2E8F0"
INK     = "#1E293B"
WHITE   = "#FFFFFF"
CREAM   = "#FFFBEB"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": LGRAY})
import matplotlib.font_manager as _fm
if "Arial" in {f.name for f in _fm.fontManager.ttflist}:
    plt.rcParams["font.family"] = "Arial"

def newfig(w, h, bg=WHITE):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
    fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
    return fig, ax

def box(ax, x, y, w, h, fc, ec="none", lw=1.5, r=0.03, alpha=1.0, ls="-"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                       fc=fc, ec=ec, lw=lw, alpha=alpha, linestyle=ls, mutation_aspect=1)
    ax.add_patch(p)
    return p

def txt(ax, x, y, s, color=INK, fs=10, bold=False, ha="center", va="center", rot=0, italic=False, zorder=5):
    ax.text(x, y, s, ha=ha, va=va, color=color, fontsize=fs,
            fontweight="bold" if bold else "normal",
            style="italic" if italic else "normal", rotation=rot, zorder=zorder)

def arrow(ax, x1, y1, x2, y2, color=GRAY, lw=2.0, ls="-", style="-|>", alpha=1.0, con=None, ms=16):
    kw = dict(arrowstyle=style, mutation_scale=ms, color=color, lw=lw, linestyle=ls,
              alpha=alpha, shrinkA=2, shrinkB=2)
    if con: kw["connectionstyle"] = con
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), **kw))

def badge(ax, x, y, r, s, fc, tc=WHITE, fs=10, bold=True):
    ax.add_patch(Circle((x, y), r, fc=fc, ec="none", zorder=6))
    ax.text(x, y, s, ha="center", va="center", color=tc, fontsize=fs,
            fontweight="bold" if bold else "normal", zorder=7)

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=180, bbox_inches="tight",
                facecolor=fig.get_facecolor(), pad_inches=0.12)
    plt.close(fig)
    print("  saved:", name)

def title(ax, s, sub=None, y=97):
    txt(ax, 50, y, s, color=NAVY, fs=13, bold=True)
    if sub:
        txt(ax, 50, y-4.2, sub, color=GRAY, fs=9, italic=True)

# ============================================================
print("== Блок 1: базовые схемы ==")

# ---- 1.1 Дорожная карта (4 этапа, карточки) ----
fig, ax = newfig(10.5, 4.2)
stages = [
    ("ЭТАП 1", "ФУНДАМЕНТ", "Уроки 1–6\n≈ 1–4 месяц", "Компьютер · ОС · сети\nPython · криптография\nсвоя лаборатория", BLUE, PALEBLUE),
    ("ЭТАП 2", "АТАКА И ЗАЩИТА", "Уроки 7–12\n≈ 5–9 месяц", "Веб-пентест · реверс\nзащита сети · облака\nмини-SOC", TEAL, PALETEAL),
    ("ЭТАП 3", "ПРОФЕССИЯ", "Уроки 13–16\n≈ 10–14 месяц", "SOC · bug bounty\nDevSecOps · certs\nкарьера", AMBER, PALEAMBER),
    ("ЭТАП 4", "МАСТЕРСТВО", "постоянно\nвесь дальше", "Специализация\nглубина вместо широты\nнаставничество", PURPLE, PALEPURPLE),
]
x = 1.5
for i, (tag, name, when, what, accent, pale) in enumerate(stages):
    box(ax, x, 26, 21.5, 58, pale, ec=accent, lw=2, r=0.05)
    box(ax, x, 72, 21.5, 12, accent, r=0.05)
    txt(ax, x+10.75, 78, tag, color=WHITE, fs=8.5, bold=True)
    txt(ax, x+10.75, 66, name, color=NAVY, fs=11, bold=True)
    txt(ax, x+10.75, 56, when, color=accent, fs=9, bold=True)
    txt(ax, x+10.75, 42, what, color=INK, fs=8.5)
    if i < 3:
        arrow(ax, x+21.8, 55, x+24.3, 55, color=GRAY, lw=2.5, style="-|>", ms=18)
    x += 24.6
box(ax, 1.5, 6, 96.4, 13, CREAM, ec=AMBER, lw=1.2, r=0.04)
txt(ax, 50, 13.5, "Сквозные навыки — вся дорога, фоном каждый день", color=AMBER, fs=9.5, bold=True)
txt(ax, 50, 8.8, "слепая печать 15 мин/день  ·  английский  ·  Git-портфолио  ·  конспекты (Obsidian)  ·  этика и закон", color=INK, fs=8.5)
save(fig, "roadmap.png")

# ---- 1.2 Модель OSI ----
fig, ax = newfig(8.2, 8.0)
layers = [
    ("7–6", "ПРИКЛАДНОЙ", "HTTP · DNS · SMTP · FTP · TLS", BLUE, PALEBLUE, "Ты и сервер обмениваются сообщениями"),
    ("5", "СЕАНСОВЫЙ", "сессии, RPC, NetBIOS", SKY, PALEBLUE, "Установка/разрыв разговора"),
    ("4", "ТРАНСПОРТНЫЙ", "TCP · UDP · порты", TEAL, PALETEAL, "Надёжность, сегментация, номера портов"),
    ("3", "СЕТЕВОЙ", "IP · ICMP · маршрутизация", CYAN, PALECYAN, "Адресация и путь пакета"),
    ("2", "КАНАЛЬНЫЙ", "Ethernet · MAC · ARP", AMBER, PALEAMBER, "Доставка в пределах локальной сети"),
    ("1", "ФИЗИЧЕСКИЙ", "кабели · радиосигналы · биты", ORANGE, PALEORANGE, "Физика: 0 и 1"),
]
y = 80
for num, name, proto, accent, pale, note in layers:
    box(ax, 6, y, 52, 10.5, pale, ec=accent, lw=1.4)
    box(ax, 6, y, 1.6, 10.5, accent, r=0)
    badge(ax, 2.8, y+5.25, 3.6, num, accent, fs=9.5)
    txt(ax, 10, y+5.25, name, color=NAVY, fs=10, bold=True, ha="left")
    txt(ax, 31.5, y+5.25, proto, color=accent, fs=7.8, ha="left")
    txt(ax, 61, y+5.25, note, color=GRAY, fs=7.6, ha="left", italic=True)
    y -= 13.8
arrow(ax, 0.5, 2, 0.5, 88, color=BLUE, lw=2.2, style="-|>")
arrow(ax, 0.5, 88, 0.5, 2, color=BLUE, lw=2.2, style="-|>")
txt(ax, -2.2, 45, "инкапсуляция вниз · деинкапсуляция наверх", color=GRAY, fs=7.5, rot=90)
title(ax, "Модель OSI — скелет всех сетей", "Каждый уровень решает свою задачу и знает только о «своём» соседе", y=99)
save(fig, "osi.png")

# ---- 1.3 TCP/IP стек ----
fig, ax = newfig(7.6, 5.6)
pairs = [
    ("HTTP · FTP · DNS · SMTP · SSH", "Прикладной", "HTTP · FTP · DNS · SMTP · SSH", BLUE, PALEBLUE),
    ("сеансовый + presentation", "Транспортный", "TCP · UDP", TEAL, PALETEAL),
    ("IP · ICMP", "Сетевой", "IP · ICMP", CYAN, PALECYAN),
    ("Ethernet · Wi-Fi · ARP", "Канальный + физический", "Ethernet · Wi-Fi", AMBER, PALEAMBER),
]
txt(ax, 25, 96, "OSI — 7 уровней", color=NAVY, fs=11, bold=True)
txt(ax, 72, 96, "TCP/IP — 4 уровня", color=NAVY, fs=11, bold=True)
y = 84
for osi_name, tcp_name, proto, accent, pale in pairs:
    box(ax, 3, y, 44, 11, pale, ec=accent, lw=1.4)
    txt(ax, 25, y+5.5, osi_name, color=INK, fs=8.5, bold=True)
    box(ax, 53, y, 44, 11, accent, r=0.03)
    txt(ax, 75, y+5.5, tcp_name, color=WHITE, fs=8.5, bold=True)
    arrow(ax, 47.5, y+5.5, 52.5, y+5.5, color=LGRAY, lw=1.5, style="<|-|>")
    y -= 17
txt(ax, 50, 6, "На практике ты живёшь в TCP/IP: интернет построен на нём.", color=GRAY, fs=8.5, italic=True)
save(fig, "tcpip.png")

# ---- 1.4 Инкапсуляция пакета ----
fig, ax = newfig(9.5, 4.6)
packets = [
    ("Данные", "T", PURPLE),
    ("+ заголовок TCP\n(порт, порядок, окно)", "сегмент", TEAL),
    ("+ заголовок IP\n(адреса src/dst)", "пакет", CYAN),
    ("+ кадр Ethernet\n(MAC src/dst)", "кадр", AMBER),
    ("+ биты\n0101101…", "сигнал", ORANGE),
]
x = 2
for i, (label, name, accent) in enumerate(packets):
    w = 17.5 if i == 0 else 18.5
    box(ax, x, 30, w, 42, WHITE, ec=accent, lw=2, r=0.04)
    if i > 0:
        txt(ax, x+w/2, 62, "внешняя обёртка", color=accent, fs=8, bold=True)
    txt(ax, x+w/2, 50, label, color=INK, fs=8.3)
    txt(ax, x+w/2, 36, name.upper(), color=accent, fs=8, bold=True)
    if i < 4:
        arrow(ax, x+w+0.3, 51, x+w+2.2, 51, color=GRAY, lw=2, ms=14)
    x += w + 2.6
txt(ax, 50, 82, "На каждом уровне добавляется своя «конвертная вкладка»", color=NAVY, fs=10.5, bold=True)
arrow(ax, 10, 22, 90, 22, color=LGRAY, lw=1.5, style="-|>")
arrow(ax, 90, 12, 10, 12, color=LGRAY, lw=1.5, style="-|>")
txt(ax, 50, 25.5, "отправитель: оборачивает (инкапсуляция)", color=GRAY, fs=8, italic=True)
txt(ax, 50, 8.5, "получатель: разворачивает (деинкапсуляция)", color=GRAY, fs=8, italic=True)
save(fig, "packet.png")

# ---- 1.5 Триада CIA ----
fig, ax = newfig(6.4, 6.0)
cx, cy, R = 50, 52, 30
pts = [(cx, cy+R), (cx+R*math.cos(math.radians(-30)), cy+R*math.sin(math.radians(-30))),
       (cx-R*math.cos(math.radians(-30)), cy+R*math.sin(math.radians(-30)))]
# triangle fill light
tri = Polygon(pts, closed=True, fc=PALEBLUE, ec="none", alpha=0.5)
ax.add_patch(tri)
for (x, y) in pts:
    ax.add_patch(Circle((x, y), 13.5, fc=WHITE, ec=BLUE, lw=2.5, zorder=4))
specs = [
    (pts[0][0], pts[0][1]+1.5, "C", "Конфиденциальность", "данные видны только тем, кому положено", BLUE),
    (pts[1][0], pts[1][1], "I", "Целостность", "данные не изменены посторонними", TEAL),
    (pts[2][0], pts[2][1], "A", "Доступность", "сервис доступен когда нужен", AMBER),
]
for x, y, letter, name, desc, accent in specs:
    txt(ax, x, y+1.5, letter, color=accent, fs=16, bold=True)
    txt(ax, x, y-4.5, name, color=NAVY, fs=8.5, bold=True)
txt(ax, cx, cy-2, "CIA", color=NAVY, fs=13, bold=True)
txt(ax, cx, cy-7.5, "триада", color=GRAY, fs=9, italic=True)
txt(ax, cx, cy-38, "Любая защита = баланс трёх. Сломал один — сломал систему.", color=GRAY, fs=8.5, italic=True)
for i in range(3):
    x1, y1 = pts[i]; x2, y2 = pts[(i+1)%3]
    mx, my = (x1+x2)/2, (y1+y2)/2
    # inner dashed lines from center to midpoints
    ax.plot([cx, mx], [cy-2, my], color=LGRAY, lw=1, ls=":", zorder=1)
save(fig, "cia.png")

# ---- 1.6 Kill Chain ----
fig, ax = newfig(10.5, 3.8)
steps = [
    ("1", "Разведка", "рекогносцешн", "#1D4ED8"),
    ("2", "Оружие", "weaponization", "#2563EB"),
    ("3", "Доставка", "delivery", "#0891B2"),
    ("4", "Эксплуатация", "exploitation", "#0D9488"),
    ("5", "Установка", "installation", "#059669"),
    ("6", "C2", "command & control", "#65A30D"),
    ("7", "Действие", "actions on obj.", "#D97706"),
]
x = 1.2
for i, (num, name, en, color) in enumerate(steps):
    box(ax, x, 42, 12.6, 30, WHITE, ec=color, lw=2, r=0.06)
    badge(ax, x+6.3, 66, 3.2, num, color, fs=9)
    txt(ax, x+6.3, 55, name, color=NAVY, fs=8.8, bold=True)
    txt(ax, x+6.3, 47.5, en, color=GRAY, fs=7, italic=True)
    if i < 6:
        arrow(ax, x+12.8, 57, x+14.4, 57, color=GRAY, lw=1.8, ms=12)
    x += 14.3
# defender line
ax.plot([0, 100], [36, 36], color=LGRAY, lw=1, ls="--")
txt(ax, 50, 28, "Защитник рвёт цепочку в 7 точках: firewalls · EDR · SIEM · обучение · MFA · сетевой анализ · реагирование", color=INK, fs=8.5)
txt(ax, 50, 16, "Чем раньше разорвана цепочка — тем дешевле инцидент. Ideal: на этапе 1–3.", color=GRAY, fs=8, italic=True)
title(ax, "Cyber Kill Chain — 7 шагов атаки и 7 точек обороны")
save(fig, "killchain.png")

print("Блок 1 готов:", len(os.listdir(OUT)), "файлов")