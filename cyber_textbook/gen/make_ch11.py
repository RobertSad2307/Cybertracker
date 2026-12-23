# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *
print("== Глава 11 ==")

fig, ax = newfig(9.5, 4.4)
layers = [("Периметр","фаервол, WAF, VPN",BLUE),("Сеть","сегментация, VLAN, IDS",TEAL),("Хост","EDR, hardening, патчи",GREEN),("Приложение","auth, RBAC, валидация",AMBER),("Данные","шифрование, DLP, бэкапы",PURPLE),("Люди","обучение, phishing-учения",PINK)]
for i,(name, desc, col) in enumerate(layers):
    y = 12 + i*13
    box(ax, 6 + i*0.8, y, 88 - i*1.6, 10, WHITE, ec=col, lw=2, r=0.03)
    txt(ax, 50, y+5, name + "  —  " + desc, color=col, fs=9, bold=True)
arrow(ax, 50, 4, 50, 10, color=GRAY, lw=2)
txt(ax, 50, 1.5, "Атакующий должен пройти ВСЕ слои; защитнику достаточно удержать один", color=GRAY, fs=8.5, italic=True)
title(ax, "Defense in Depth: эшелонированная защита")
save(fig, "ch11_defense.png")

fig, ax = newfig(9.5, 4.0)
zones = [("Интернет",BLUE),("DMZ",TEAL),("Внутренний сегмент",GREEN),("Критичный сегмент",RED)]
x = 3
for name, col in zones:
    box(ax, x, 40, 20, 34, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+10, 57, name, color=col, fs=8.6, bold=True)
    x += 25
txt(ax, 15, 30, "IDS пассивен:\nкопия трафика,\nсигнатуры + аномалии", color=GRAY, fs=8)
txt(ax, 40, 30, "IPS активен:\nблокирует в linea,\nосторожно с FP", color=GRAY, fs=8)
txt(ax, 65, 30, "Микросегментация:\ndefault deny между\nзонами", color=GRAY, fs=8)
txt(ax, 90, 30, "Максимум\nконтроля:\nwhitelist, MFA", color=GRAY, fs=8)
title(ax, "IDS/IPS и сегментация: где ставить")
save(fig, "ch11_ids.png")

fig, ax = newfig(9.5, 4.0)
pipe = [("Источники","Windows events,\nsyslog, EDR, netflow",BLUE),("Агенты /\nфорвардеры","Beat, syslog,\nAPI-коннекторы",TEAL),("SIEM","нормализация,\nобогащение",AMBER),("Правила","Sigma, корреляция,\nаномалии",PURPLE),("Алерт","кейс в SOAR,\nplaybook, эскалация",RED)]
x = 2
for name, desc, col in pipe:
    box(ax, x, 34, 16.6, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+8.3, 68, name, color=col, fs=8.2, bold=True)
    txt(ax, x+8.3, 50, desc, color=INK, fs=7.2)
    if x < 80:
        arrow(ax, x+16.8, 57, x+18.2, 57, color=GRAY, lw=1.5, ms=11)
    x += 19.2
txt(ax, 50, 12, "Качество детектов = качество логов на входе. Нет логов — нет SOC.", color=GRAY, fs=8.8, italic=True)
title(ax, "Поток логов: от источника до алерта")
save(fig, "ch11_siem_flow.png")

fig, ax = newfig(9.5, 4.0)
dirs = [("Учётки","мин. привилегии,\nMFA, ротация",BLUE),("Сеть","default deny,\nсегментация",TEAL),("Патчи","менеджмент\nуязвимостей",AMBER),("Конфиги","CIS benchmarks,\nbaseline",GREEN),("Логи","аудит,\nмониторинг дрейфа",PURPLE),("Бэкапы","проверенное\nвосстановление",RED)]
x = 2
for name, desc, col in dirs:
    box(ax, x, 30, 14.6, 52, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+7.3, 70, name, color=col, fs=8.6, bold=True)
    txt(ax, x+7.3, 48, desc, color=INK, fs=7.4)
    x += 16.4
txt(ax, 50, 12, "Hardening — цикл: baseline, проверка дрейфа, исправление.", color=GRAY, fs=8.8, italic=True)
title(ax, "Hardening: 6 направлений")
save(fig, "ch11_hardening.png")
print("DONE 11")
