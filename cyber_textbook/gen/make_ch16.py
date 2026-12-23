# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *
print("== Глава 16 ==")

fig, ax = newfig(9.5, 4.6)
box(ax, 42, 6, 16, 12, NAVY, r=0.06)
txt(ax, 50, 12, "ТЫ ЗДЕСЬ\n(Junior)", color=WHITE, fs=9, bold=True)
branches = [("OFFENSIVE","Пентестер / Red Team","Metasploit, Burp,\nadversary sim",RED),("DEFENSIVE","SOC / Blue Team","SIEM, форензика,\nthreat hunting",BLUE),("BUILD","AppSec / DevSecOps","Secure coding,\nCI/CD security",GREEN),("AUDIT","GRC / Комплаенс","ISO 27001,\nполитики, риски",AMBER)]
xs = [4, 28, 52, 76]
for i,(head, role, tools, col) in enumerate(branches):
    x = xs[i]
    arrow(ax, 50, 18, x+10, 30, color=col, lw=2, con="arc3,rad=0.15")
    box(ax, x, 32, 20, 44, WHITE, ec=col, lw=2.2, r=0.05)
    txt(ax, x+10, 68, head, color=col, fs=8.4, bold=True)
    txt(ax, x+10, 56, role, color=NAVY, fs=8.0, bold=True)
    txt(ax, x+10, 42, tools, color=GRAY, fs=7.4)
txt(ax, 50, 96, "4 направления после базы — база нужна везде одинаковая", color=GRAY, fs=9, italic=True)
title(ax, "Куда расти после джуниора")
save(fig, "ch16_careers.png")

fig, ax = newfig(9.5, 4.2)
items = [("Лабы → отчёты","TryHackMe/HTB writeups\nв блог/Notion",TEAL),("Homelab","своя сеть: AD, SIEM,\nфаервол — опиши",BLUE),("GitHub","скрипты, пайплайны,\nдетекты (README!)",GREEN),("CVE / bounty","первый отчёт,\nдаже low = опыт",AMBER),("CTF","командные флаги,\nwriteups, комьюнити",PURPLE)]
x = 2
for name, desc, col in items:
    box(ax, x, 30, 17.8, 52, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+8.9, 70, name, color=col, fs=8.2, bold=True)
    txt(ax, x+8.9, 48, desc, color=INK, fs=7.3)
    x += 19.5
txt(ax, 50, 12, "Портфолио = доказательства. Работодатель гуглит тебя за 5 минут до собеса.", color=GRAY, fs=8.8, italic=True)
title(ax, "Портфолио джуниора: 5 источников доказательств")
save(fig, "ch16_portfolio.png")

fig, ax = newfig(9.5, 4.4)
certs = [("Старт","CompTIA Security+","базовый вход,\nHR-фильтр",GREEN),("Фундамент","Network+,\nLFCS","если есть\nпробелы",BLUE),("Офенсив","eJPT → OSCP","стандарт индустрии\nдля пентеста",RED),("Защита","BTL1 → GCFA","SOC, IR,\nфорензика",TEAL),("Cloud/App","AWS Security,\nOSWE","специализация\nпосле базы",PURPLE)]
x = 2
for stage, name, desc, col in certs:
    box(ax, x, 30, 17.8, 54, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+8.9, 76, stage, color=GRAY, fs=7.2, italic=True)
    txt(ax, x+8.9, 60, name, color=col, fs=7.8, bold=True)
    txt(ax, x+8.9, 42, desc, color=INK, fs=7.2)
    x += 19.5
txt(ax, 50, 12, "Сертификат открывает дверь; на собесе спросят «покажи, как умеешь».", color=GRAY, fs=8.6, italic=True)
title(ax, "Сертификационный путь по этапам")
save(fig, "ch16_certs.png")

fig, ax = newfig(9.5, 4.0)
box(ax, 4, 20, 92, 60, CREAM, ec=AMBER, lw=2, r=0.03)
txt(ax, 50, 72, "Правила игры профессионала", color=NAVY, fs=11, bold=True)
rules = [
    "1. Только с письменного разрешения. Устное «ну ладно» — не разрешение.",
    "2. Scope — граница всего: домены, IP, время, типы атак. Вышел — уже нарушение.",
    "3. Не оставляй бэкдоры. Нашёл дыру — репортни, не используй.",
    "4. Персональные данные: минимизируй, шифруй, удаляй после задачи.",
    "5. Конфиденциальность под NDA важнее «крутого» кейса в LinkedIn.",
]
y = 62
for rline in rules:
    txt(ax, 50, y, rline, color=INK, fs=8.4)
    y -= 9
title(ax, "Этика: 5 золотых правил")
save(fig, "ch16_ethics.png")
print("DONE 16")
