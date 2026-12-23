# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *
print("== Глава 14 ==")

fig, ax = newfig(9.5, 4.4)
box(ax, 4, 12, 42, 78, WHITE, ec=GREEN, lw=2, r=0.04)
txt(ax, 25, 82, "Android", color=GREEN, fs=11, bold=True)
for i,(name, desc) in enumerate([("Приложения","APK, Java/Kotlin"),("Framework","API SDK"),("Runtime","ART / Dalvik"),("HAL + Kernel","Linux-ядро")]):
    y = 66 - i*13
    box(ax, 8, y, 34, 10, PALEGREEN, r=0.04)
    txt(ax, 25, y+5, name + "  —  " + desc, color=NAVY, fs=8)
box(ax, 54, 12, 42, 78, WHITE, ec=BLUE, lw=2, r=0.04)
txt(ax, 75, 82, "iOS", color=BLUE, fs=11, bold=True)
for i,(name, desc) in enumerate([("Приложения","IPA, Swift/ObjC"),("Frameworks","UIKit, Foundation"),("Runtime","ObjC runtime"),("Kernel","XNU (Mach)")]):
    y = 66 - i*13
    box(ax, 58, y, 34, 10, PALEBLUE, r=0.04)
    txt(ax, 75, y+5, name + "  —  " + desc, color=NAVY, fs=8)
txt(ax, 50, 5, "Обе системы изолируют приложения: sandbox, permissions, подпись кода", color=GRAY, fs=8.5, italic=True)
title(ax, "Мобильный стек: Android vs iOS")
save(fig, "ch14_mobilestack.png")

fig, ax = newfig(9.5, 4.6)
actors = [("Пользователь","браузер / app",BLUE),("Client","мобильное\nприложение",TEAL),("Auth\nServer","IdP: Keycloak,\nAuth0",AMBER),("Resource\nServer","API с данными",PURPLE)]
xs = [10, 36, 62, 88]
for i,(name, desc, col) in enumerate(actors):
    box(ax, xs[i]-10.5, 76, 21, 16, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, xs[i], 84, name, color=col, fs=8.4, bold=True)
    txt(ax, xs[i], 30, desc, color=GRAY, fs=7.2)
    ax.plot([xs[i],xs[i]],[8,76], color=LGRAY, lw=1, zorder=1)
steps = [(xs[0], xs[1], "1. Запрос доступа", GREEN),(xs[1], xs[2], "2. Redirect на логин", GREEN),(xs[2], xs[1], "3. code", TEAL),(xs[1], xs[3], "4. code + client_id", BLUE),(xs[3], xs[1], "5. access_token", PURPLE),(xs[1], xs[3], "6. GET /api/me Bearer", RED)]
ys = [68, 58, 48, 38, 28, 16]
for (x1, x2, label, col), y in zip(steps, ys):
    arrow(ax, x1, y, x2, y, color=col, lw=1.8, ms=12)
    txt(ax, (x1+x2)/2, y+3.4, label, color=col, fs=7.6)
txt(ax, 50, 3, "OAuth 2.0: клиент НЕ видит пароль — получает токен со scope", color=GRAY, fs=8.6, italic=True)
title(ax, "OAuth 2.0: authorization code flow")
save(fig, "ch14_oauth.png")

fig, ax = newfig(9.5, 4.2)
stages = [("Scope","что тестируем:\nдомены, API,\nправила",BLUE),("Recon","subdomains, JS,\nendpoints, leaks",TEAL),("Explore","фаззинг, IDOR,\nauth-баги",AMBER),("Report","PoC, шаги,\nimpact",PURPLE),("Triage →\nbounty","CVSS, дупы,\nвыплата",GREEN)]
x = 2
for name, desc, col in stages:
    box(ax, x, 34, 16.8, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+8.4, 68, name, color=col, fs=8.4, bold=True)
    txt(ax, x+8.4, 50, desc, color=INK, fs=7.3)
    if x < 80:
        arrow(ax, x+17.0, 57, x+18.4, 57, color=GRAY, lw=1.5, ms=11)
    x += 19.2
txt(ax, 50, 14, "Платформы: HackerOne, BugCrowd, Standoff. Только в scope, только с разрешения.", color=GRAY, fs=8.8, italic=True)
title(ax, "Bug bounty: путь от разведки до выплаты")
save(fig, "ch14_bounty.png")

fig, ax = newfig(9.5, 4.0)
checks = [("IDOR / BOLA","подмени ID сущности\n→ чужие данные?",RED),("Excessive data","API возвращает\nлишние поля",AMBER),("Rate limits","брутфорс без\nтроттлинга",PURPLE),("Mass assignment","подмени роль в\nтеле запроса",BLUE),("Misconfig","debug-эндпоинты,\nстарые версии API",TEAL)]
x = 2
for name, desc, col in checks:
    box(ax, x, 30, 17.8, 52, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+8.9, 70, name, color=col, fs=8.0, bold=True)
    txt(ax, x+8.9, 48, desc, color=INK, fs=7.3)
    x += 19.5
txt(ax, 50, 12, "Инструменты: Burp Repeater, curl, Postman, ffuf. Тестируй по подсистемам.", color=GRAY, fs=8.6, italic=True)
title(ax, "API pentest: 5 типовых проверок")
save(fig, "ch14_apichecks.png")
print("DONE 14")
