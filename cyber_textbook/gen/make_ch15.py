# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *
print("== Глава 15 ==")

fig, ax = newfig(9.5, 4.2)
phases = [("Требования","threat modeling\n(STRIDE)",BLUE),("Дизайн","безопасная\nархитектура",TEAL),("Код","SAST, линтеры,\nreview",GREEN),("Build","SCA deps,\nподпись",AMBER),("Test","DAST, фаззинг",PURPLE),("Deploy","IaC-scan,\npolicies",ORANGE),("Run","мониторинг,\nреагирование",RED)]
x = 1.5
for name, desc, col in phases:
    box(ax, x, 34, 12.6, 44, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x+6.3, 66, name, color=col, fs=7.6, bold=True)
    txt(ax, x+6.3, 48, desc, color=GRAY, fs=6.8)
    if x < 82:
        arrow(ax, x+12.8, 56, x+14.0, 56, color=GRAY, lw=1.3, ms=9)
    x += 14.0
arrow(ax, 6, 84, 94, 84, color=GREEN, lw=2.4)
txt(ax, 50, 89, "SHIFT-LEFT: безопасность движется влево, к началу цикла", color=GREEN, fs=9.5, bold=True)
txt(ax, 50, 14, "Баг в проде в ~100 раз дороже, чем найденный на этапе кода.", color=GRAY, fs=8.8, italic=True)
title(ax, "Secure SDLC: shift-left")
save(fig, "ch15_sdlc.png")

fig, ax = newfig(9.5, 4.6)
stages = [("Commit","pre-commit хуки,\nsecrets-detection",BLUE),("Build","SAST (Semgrep),\nSCA (Dependabot)",TEAL),("Test","unit + security\nтесты, фаззинг",GREEN),("Package","образ: Trivy,\nподпись",AMBER),("Deploy","admission\npolicies, canary",PURPLE),("Monitor","runtime-детект,\nалерты",RED)]
x = 2
for name, desc, col in stages:
    box(ax, x, 30, 14.6, 52, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+7.3, 70, name, color=col, fs=8.4, bold=True)
    txt(ax, x+7.3, 50, desc, color=INK, fs=7.2)
    if x < 80:
        arrow(ax, x+14.8, 56, x+16.2, 56, color=GRAY, lw=1.5, ms=11)
    x += 19.0
txt(ax, 50, 12, "Блокирующие проверки < 10 минут; тяжёлые сканы — ночью.", color=GRAY, fs=8.8, italic=True)
title(ax, "DevSecOps: проверки безопасности в CI/CD")
save(fig, "ch15_pipeline.png")

fig, ax = newfig(9.5, 4.0)
kinds = [("SAST","статический анализ\nкода (белый ящик)","Semgrep, CodeQL",BLUE),("DAST","чёрный ящик:\nскан рантайма","OWASP ZAP, Nuclei",TEAL),("SCA","аудит зависимостей\n(CVE в libs)","Dependabot, Snyk",AMBER),("IAST","инструмент внутри\nприложения","Contrast, Seeker",PURPLE)]
x = 2
for name, desc, tools, col in kinds:
    box(ax, x, 28, 21.5, 56, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+10.75, 72, name, color=col, fs=10, bold=True)
    txt(ax, x+10.75, 56, desc, color=INK, fs=7.6)
    txt(ax, x+10.75, 38, tools, color=GRAY, fs=7.2, italic=True)
    x += 24.3
txt(ax, 50, 10, "Один класс не заменяет другие: SAST не видит конфиги, DAST не видит мёртвый код.", color=GRAY, fs=8.4, italic=True)
title(ax, "SAST / DAST / SCA / IAST: что чем ловит")
save(fig, "ch15_scanners.png")

fig, ax = newfig(9.5, 4.2)
items = [("S","Spoofing","подмена личности","аутентификация",BLUE),("T","Tampering","подмена данных","целостность, хэши",TEAL),("R","Repudiation","отказ от действий","аудит-логи",AMBER),("I","Info disclosure","утечка данных","шифрование",GREEN),("D","DoS","отказ в услуге","rate limits",PURPLE),("E","Elevation of priv","эскалация прав","мин. привилегии",RED)]
for i,(letter, name, risk, fix, col) in enumerate(items):
    row, colm = divmod(i, 3)
    x = 4 + colm*32
    y = 52 - row*34
    box(ax, x, y, 28, 28, WHITE, ec=col, lw=2, r=0.05)
    badge(ax, x+6, y+22, 3.2, letter, col, fs=11)
    txt(ax, x+16, y+22, name, color=col, fs=7.6, bold=True)
    txt(ax, x+14, y+12, risk, color=INK, fs=7.2)
    txt(ax, x+14, y+5, fix, color=GRAY, fs=7.0, italic=True)
title(ax, "STRIDE: 6 классов угроз при threat modeling")
save(fig, "ch15_stride.png")

fig, ax = newfig(9.5, 4.0)
rules = [("Валидация ввода","всё снаружи = враг:\nбелые списки",BLUE),("AuthN / AuthZ","проверяй права на\nКАЖДОМ запросе",TEAL),("Секреты","никогда в коде/git:\nvault, env, KMS",AMBER),("Зависимости","обновляй, пинь,\nсканируй CVE",GREEN),("Логирование","security-события,\nно без секретов",PURPLE),("Fail-safe","ошибка = отказ,\nне «открыли доступ»",RED)]
x = 2
for name, desc, col in rules:
    box(ax, x, 30, 14.6, 52, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+7.3, 70, name, color=col, fs=8.2, bold=True)
    txt(ax, x+7.3, 48, desc, color=INK, fs=7.1)
    x += 16.4
txt(ax, 50, 12, "OWASP ASVS + Top 10 — готовый чек-лист. Сверяйся при каждом PR.", color=GRAY, fs=8.6, italic=True)
title(ax, "Правила безопасного кода")
save(fig, "ch15_secrules.png")
print("DONE 15")
