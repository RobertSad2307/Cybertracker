# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *
print("== Глава 13 ==")

fig, ax = newfig(9.5, 4.2)
tiers = [("T1 — Analyst","первичный триаж,\nфильтр шума,\nэскалация",TEAL),("T2 — Responder","расследование,\nсодержание инцидента,\ncontainment",BLUE),("T3 — Hunter","threat hunting,\nфорензика,\nулучшение детектов",PURPLE)]
x = 4
for name, desc, col in tiers:
    box(ax, x, 30, 28, 52, WHITE, ec=col, lw=2.2, r=0.05)
    txt(ax, x+14, 68, name, color=col, fs=9.5, bold=True)
    txt(ax, x+14, 48, desc, color=INK, fs=8)
    x += 32
txt(ax, 50, 12, "T1 фильтрует, T2 тушит, T3 ищет скрытое и улучшает правила.", color=GRAY, fs=8.8, italic=True)
title(ax, "Тиры аналитиков SOC")
save(fig, "ch13_tiers.png")

fig, ax = newfig(9.5, 4.4)
stages = [("Preparation","playbooks,\nобучение,\nдетекты",GREEN),("Identification","алерт →\nвалидация,\nscope",BLUE),("Containment","изоляция,\nблокировка,\nсохранение улик",AMBER),("Eradication","удаление\nperistence,\nсмена кредов",ORANGE),("Recovery","возврат\nв строй,\nмониторинг",TEAL),("Lessons","post-mortem,\nулучшение\nправил",PURPLE)]
x = 1.5
for name, desc, col in stages:
    box(ax, x, 34, 15, 44, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x+7.5, 66, name, color=col, fs=7.8, bold=True)
    txt(ax, x+7.5, 48, desc, color=GRAY, fs=7.0)
    if x < 80:
        arrow(ax, x+15.2, 56, x+16.6, 56, color=GRAY, lw=1.4, ms=10)
    x += 16.6
txt(ax, 50, 14, "PICERL: 6 фаз инцидента. Пропуск Lessons Learned = повторение ошибки.", color=GRAY, fs=8.8, italic=True)
title(ax, "Жизненный цикл инцидента: PICERL")
save(fig, "ch13_picerl.png")

fig, ax = newfig(9.5, 4.0)
pipe = [("Источники","логи Windows,\nsyslog, EDR, netflow",BLUE),("Коллекция","агенты,\nфорвардеры, API",TEAL),("Парсинг","нормализация,\nобогащение",AMBER),("Корреляция","правила Sigma,\nаномалии",PURPLE),("Алерт → SOC","кейс, playbook,\nэскалация",RED)]
x = 2
for name, desc, col in pipe:
    box(ax, x, 34, 16.6, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+8.3, 68, name, color=col, fs=8.2, bold=True)
    txt(ax, x+8.3, 50, desc, color=INK, fs=7.2)
    if x < 80:
        arrow(ax, x+16.8, 57, x+18.2, 57, color=GRAY, lw=1.5, ms=11)
    x += 19.2
txt(ax, 50, 12, "SIEM = коллекция + корреляция + детект. Бесполезные правила — следствие плохих логов.", color=GRAY, fs=8.6, italic=True)
title(ax, "Как SIEM превращает логи в алерты")
save(fig, "ch13_siem.png")

fig, ax = newfig(9.5, 4.2)
box(ax, 4, 8, 92, 84, CREAM, ec=AMBER, lw=2, r=0.03)
txt(ax, 50, 84, "Sigma — открытое вендор-независимое описание детектов", color=NAVY, fs=11, bold=True)
code = """title: Suspicious PowerShell Encoded Command
status: stable
logsource:
    category: process_creation
    product: windows
detection:
    selection:
        Image|endswith: '\powershell.exe'
        CommandLine|contains:
            - '-enc'
            - '-EncodedCommand'
    condition: selection
level: high"""
txt(ax, 50, 46, code, color=INK, fs=8.6)
save(fig, "ch13_sigma.png")

fig, ax = newfig(9.5, 4.0)
mets = [("MTTD","Mean Time to\nDetect","сколько живёт атака\nнезамеченной",BLUE),("MTTR","Mean Time to\nRespond","скорость реакции\nи восстановления",TEAL),("FP rate","False Positive\nrate","шум: алерты без\nреальной угрозы",AMBER),("Coverage","покрытие\nMITRE ATT&CK","сколько техник\nдетектится",PURPLE)]
x = 2.5
for name, sub, desc, col in mets:
    box(ax, x, 30, 21.5, 52, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+10.75, 70, name, color=col, fs=9.5, bold=True)
    txt(ax, x+10.75, 58, sub, color=INK, fs=7.6)
    txt(ax, x+10.75, 42, desc, color=GRAY, fs=7.2)
    x += 24.3
txt(ax, 50, 12, "MTTD/MTTR — язык разговора SOC с бизнесом. Не меряешь — не знаешь.", color=GRAY, fs=8.6, italic=True)
title(ax, "Ключевые метрики SOC")
save(fig, "ch13_metrics.png")
print("DONE 13")
