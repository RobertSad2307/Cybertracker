# -*- coding: utf-8 -*-
"""Иллюстрации учебника — часть 2: главы 5–8."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *

# ============================================================
print("== Глава 5: Windows / AD ==")

# 5.1 Домен и контроллер домена
fig, ax = newfig(9.5, 4.6)
box(ax, 4, 30, 30, 50, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 19, 72, "Контроллер\nдомена (DC)", color=BLUE, fs=10, bold=True)
txt(ax, 19, 52, "база AD\nKerberos (KDC)\nGPO, SYSVOL", color=INK, fs=8)
clients = [("Клиент 1", "учётка домена", 40), ("Клиент 2", "учётка домена", 60), ("Сервер", "service account", 80)]
for name, desc, xx in clients:
    box(ax, xx - 8, 38, 16, 22, PALETEAL, ec=TEAL, lw=1.5)
    txt(ax, xx, 55, name, color=TEAL, fs=8, bold=True)
    txt(ax, xx, 45, desc, color=GRAY, fs=7)
    arrow(ax, xx - 8.3, 49, 34.5, 52, color=LGRAY, lw=1.2, ms=10)
txt(ax, 50, 14, "Домен = централизованное управление учётками и политиками. Компрометация одной учётки — шаг к компрометации домена.", color=GRAY, fs=8.5, italic=True)
title(ax, "Active Directory: звезда с DC в центре")
save(fig, "ch05_ad.png")

# 5.2 Kerberos
fig, ax = newfig(9.5, 4.8)
steps = [
    ("1. AS-REQ", "клиент → KDC:\n«запрос TGT»", BLUE),
    ("2. AS-REP", "KDC → клиент:\nTGT + билет TGS", TEAL),
    ("3. TGS-REQ", "клиент → KDC:\n«дай билет к сервису»", AMBER),
    ("4. Service", "клиент → сервис:\nпредъявляет билет", GREEN),
]
x = 3
for name, desc, col in steps:
    box(ax, x, 34, 21, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10.5, 70, name, color=col, fs=9, bold=True)
    txt(ax, x + 10.5, 50, desc, color=INK, fs=7.8)
    if x < 78:
        arrow(ax, x + 21.5, 57, x + 23.5, 57, color=GRAY, lw=1.8, ms=13)
    x += 24.5
txt(ax, 50, 16, "Пароль по сети НЕ летит: всё на BilEтах и симметричных ключах. Слабый SPN-пароль → Kerberoasting.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch05_kerberos.png")

# 5.3 Структура AD (лес→домен→OU→объекты)
fig, ax = newfig(9.5, 4.4)
levels = [
    ("Лес (forest)", "корень все́й структуры AD", BLUE),
    ("Домен (domain)", "contoso.local — граница аутентификации", TEAL),
    ("OU (organizational unit)", "отделы: Sales, IT, HR", AMBER),
    ("Объекты", "users, groups, computers, GPO", PURPLE),
]
y = 82
for name, desc, col in levels:
    w = 40 + (3 - y // 20) * 0
    box(ax, 8, y - 7, 60, 12, WHITE, ec=col, lw=1.6)
    txt(ax, 10, y, name, color=col, fs=9, bold=True, ha="left")
    txt(ax, 72, y, desc, color=GRAY, fs=8, ha="left", italic=True)
    y -= 17
txt(ax, 50, 8, "LDAP — протокол запросов к AD. Distinguished Name (DN) — полный путь к объекту: CN=user,OU=IT,DC=contoso,DC=local", color=GRAY, fs=8.3, italic=True)
title(ax, "Active Directory: иерархия объектов")
save(fig, "ch05_adtree.png")

# 5.4 Атаки на AD и детект
fig, ax = newfig(9.5, 4.6)
attacks = [
    ("Kerberoasting", "TGS-req для SPN,\nвзлом хэша оффлайн", "4769", RED),
    ("Pass-the-Hash", " NTLM-хэш как «пароль»", "4624/4625", AMBER),
    ("LLMNR poison", "Responder перехватывает\nимена сервисов", "4768/4771", PURPLE),
    ("DCSync", "репликация хэшей\nкак «другой DC»", "4662", PINK),
]
x = 3
for name, desc, evid, col in attacks:
    box(ax, x, 36, 21, 44, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10.5, 70, name, color=col, fs=8.8, bold=True)
    txt(ax, x + 10.5, 52, desc, color=INK, fs=7.6)
    box(ax, x + 3, 39, 15, 8, PALEBLUE)
    txt(ax, x + 10.5, 43, "Event " + evid, color=BLUE, fs=7.5, bold=True)
    x += 24.5
txt(ax, 50, 16, "Защита: LAPS, Credential Guard, SMB signing, отключение LLMNR/NBT-NS, мониторинг 4768/4769/4625.", color=GREEN, fs=8.8, bold=True)
title(ax, "Типовые атаки на AD → Event ID для детекта")
save(fig, "ch05_adattacks.png")

# ============================================================
print("== Глава 6: криптография ==")

# 6.1 Симметричное vs асимметричное
fig, ax = newfig(9.5, 4.4)
box(ax, 3, 30, 45, 52, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 25.5, 74, "Симметричное (AES)", color=BLUE, fs=10.5, bold=True)
txt(ax, 25.5, 56, "один ключ: шифрует=расшифровывает", color=INK, fs=8.5)
txt(ax, 25.5, 40, "быстрое, для больших объёмов.\nПроблема: как передать ключ?", color=GRAY, fs=8, italic=True)
box(ax, 52, 30, 45, 52, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 74.5, 74, "Асимметричное (RSA/ECC)", color=TEAL, fs=10.5, bold=True)
txt(ax, 74.5, 56, "пара ключей: публичный — зашифруй,\nприватный — расшифруй", color=INK, fs=8.5)
txt(ax, 74.5, 40, "медленное, для ключей/подписей.\nРешает проблему передачи", color=GRAY, fs=8, italic=True)
txt(ax, 50, 14, "TLS комбинирует: асимметрика — для согласования ключей, симметрика (AES-GCM) — для данных.", color=NAVY, fs=9, bold=True)
save(fig, "ch06_sym.png")

# 6.2 Хэши паролей
fig, ax = newfig(9.5, 4.4)
methods = [
    ("MD5", "быстрый, мёртв\nrainbow tables", RED),
    ("NTLM (MD4)", "Windows legacy\nPass-the-Hash", AMBER),
    ("bcrypt", "медленный, соль,\nитерации", TEAL),
    ("argon2", "память-затратный,\nсовременный стандарт", GREEN),
]
x = 3
for name, desc, col in methods:
    box(ax, x, 34, 21, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10.5, 70, name, color=col, fs=9.5, bold=True)
    txt(ax, x + 10.5, 50, desc, color=INK, fs=8)
    x += 24.5
arrow(ax, 4, 26, 96, 26, color=LGRAY, lw=1.5, style="-|>")
txt(ax, 50, 18, "← эволюция: от «быстро и небезопасно» к «медленно и безопасно» (защита от brute force)", color=GRAY, fs=8.5, italic=True)
title(ax, "Как хранят пароли: от MD5 до argon2")
save(fig, "ch06_hashes.png")

# 6.3 PKI цепочка доверия
fig, ax = newfig(9.5, 4.8)
chain = [
    ("Root CA", "корневой сертификат\n(в ОС/браузере)", BLUE),
    ("Intermediate CA", "промежуточный\n(для root-защиты)", TEAL),
    ("Серверный (leaf)", "твой сайт:\npubkey + подпись CA", AMBER),
    ("Клиент/браузер", "проверяет цепочку\nдо верификации", GREEN),
]
x = 3
for name, desc, col in chain:
    box(ax, x, 36, 21, 44, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10.5, 70, name, color=col, fs=9, bold=True)
    txt(ax, x + 10.5, 50, desc, color=INK, fs=7.8)
    if x < 78:
        arrow(ax, x + 21.5, 58, x + 23.5, 58, color=GRAY, lw=1.8, ms=13)
    x += 24.5
txt(ax, 50, 16, "CRL/OCSP — отзыв сертификатов. Let's Encrypt — автоматические бесплатные сертификаты (90 дней).", color=GRAY, fs=8.5, italic=True)
title(ax, "PKI: цепочка доверия")
save(fig, "ch06_pki.png")

# 6.4 TLS handshake
fig, ax = newfig(9.5, 4.6)
box(ax, 4, 34, 36, 46, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 22, 72, "Клиент", color=BLUE, fs=11, bold=True)
box(ax, 60, 34, 36, 46, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 78, 72, "Сервер", color=TEAL, fs=11, bold=True)
hs = [("1. ClientHello", "версии, cipher suites, SNI", BLUE),
      ("2. ServerHello + cert", "выбор шифра, сертификат", TEAL),
      ("3. Проверка цепочки", "CA доверен? CRL/OCSP?", AMBER),
      ("4. Ключи сессии", "(EC)DHE → PFS, дальше AES-GCM", GREEN)]
y = 88
for name, desc, col in hs:
    arrow(ax, 40.5, y, 59.5, y, color=col, lw=1.8, ms=13)
    txt(ax, 50, y + 4, name, color=col, fs=8, bold=True)
    y -= 11
txt(ax, 50, 14, "TLS 1.3: только PFS-шифры, быстрее (1-RTT), шифрует payload; SNI виден без ECH.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch06_tls.png")

# ============================================================
print("== Глава 7: веб / OWASP ==")

# 7.1 Путь веб-запроса
fig, ax = newfig(9.5, 4.2)
stages = [("Браузер", "DNS →\nTCP/TLS", BLUE), ("CDN/WAF", "фильтрация,\nкэш", TEAL), ("Балансировщик", "распределение\nнагрузки", AMBER), ("Веб-сервер", "nginx/apache:\nстатика, proxy", PURPLE), ("Backend", "приложение:\nлогика, auth", PINK), ("БД", "данные:\nзапросы", GRAY)]
x = 2
for name, desc, col in stages:
    box(ax, x, 34, 14.5, 44, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 7.25, 66, name, color=col, fs=8.3, bold=True)
    txt(ax, x + 7.25, 48, desc, color=INK, fs=7.3)
    if x < 82:
        arrow(ax, x + 14.8, 56, x + 16.8, 56, color=GRAY, lw=1.6, ms=11)
    x += 16.9
txt(ax, 50, 14, "Безопасность ломается на каждом стыке: WAF → auth → ввод → БД. Знай, где чужая зона, а твоя.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch07_webpath.png")

# 7.2 OWASP Top 10
fig, ax = newfig(9.5, 5.2)
items = [
    ("A01", "Broken Access Control", "IDOR, эскалация прав", RED),
    ("A02", "Cryptographic Failures", "нет TLS, слабые шифры", AMBER),
    ("A03", "Injection", "SQLi, XSS, command", ORANGE),
    ("A04", "Insecure Design", "архитектурные дыры", PURPLE),
    ("A05", "Security Misconfiguration", "дефолты, открытые порты", BLUE),
    ("A06", "Vulnerable Components", "старые зависимости", TEAL),
    ("A07", "Auth Failures", "слабый вход, нет MFA", PINK),
    ("A08", "Integrity Failures", "нет подписи артефактов", GREEN),
    ("A09", "Logging Failures", "не видно атак", GRAY),
    ("A10", "SSRF", "сервер как прокси атакующего", CYAN),
]
cols = 2
for i, (code, name, desc, col) in enumerate(items):
    cx = 3 + (i % cols) * 48
    cy = 88 - (i // cols) * 17.5
    box(ax, cx, cy - 7, 45, 13.5, WHITE, ec=col, lw=1.6, r=0.06)
    badge(ax, cx + 5, cy, 3.4, code.split()[0], col, fs=7.5)
    txt(ax, cx + 12, cy + 2.5, name, color=col, fs=8.5, bold=True, ha="left")
    txt(ax, cx + 12, cy - 3.5, desc, color=GRAY, fs=7.8, ha="left")
title(ax, "OWASP Top 10 (2021) — десерт веб-уязвимостей", y=98)
save(fig, "ch07_owasp.png")

# 7.3 SQL-инъекция: анатомия
fig, ax = newfig(9.5, 4.6)
box(ax, 3, 26, 94, 56, "#0B1120", r=0.03)
rows = [
    ("Запрос:", "SELECT * FROM users WHERE login='$input' AND pass='$2'", SKY),
    ("Ввод:", "' OR '1'='1' -- ", RED),
    ("Итог:", "SELECT * FROM users WHERE login='' OR '1'='1' --' AND pass='...'", RED),
    ("Защита:", "prepared statements / параметризованные запросы", GREEN),
]
y = 74
for label, code, col in rows:
    txt(ax, 8, y, label, color="#94A3B8", fs=8.5, bold=True, ha="left")
    txt(ax, 24, y, code, color=col, fs=8.8, ha="left")
    y -= 12
txt(ax, 50, 12, "Суть: данные стали кодом. Параметризация отделяет данные от запроса — инъекция невозможна.", color=GRAY, fs=8.8, italic=True)
title(ax, "SQL-инъекция: как данные становятся кодом")
save(fig, "ch07_sqli.png")

# 7.4 XSS типы
fig, ax = newfig(9.5, 4.2)
types = [
    ("Reflected", "payload в URL →\nмгновенное выполнение", AMBER),
    ("Stored", "payload в БД (комментарий) →\nу всех жертв", RED),
    ("DOM-based", "payload в JS-контексте\nбез сервера", PURPLE),
]
x = 4
for name, desc, col in types:
    box(ax, x, 34, 28, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 14, 70, name, color=col, fs=10, bold=True)
    txt(ax, x + 14, 50, desc, color=INK, fs=8)
    x += 32
txt(ax, 50, 16, "Защита: экранирование вывода, CSP, HttpOnly cookies. XSS ≠ CSRF: разные атаки, разная защита.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch07_xss.png")

# 7.5 JWT структура
fig, ax = newfig(9.5, 4.0)
parts = [("header", "alg, typ\nbase64", BLUE), (".", "", GRAY), ("payload", "claims: sub, exp, role\nbase64 (НЕ шифровано!)", TEAL), (".", "", GRAY), ("signature", "подпись (HS256/RS256)\nзащита от подмены", GREEN)]
x = 4
for name, desc, col in parts:
    if name == ".":
        txt(ax, x + 2, 56, ".", color=GRAY, fs=16, bold=True)
        x += 4
        continue
    w = 26 if name != "." else 4
    box(ax, x, 34, w, 44, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + w / 2, 68, name, color=col, fs=9.5, bold=True)
    txt(ax, x + w / 2, 48, desc, color=INK, fs=7.8)
    x += w + 2
txt(ax, 50, 16, "Payload читается любым (base64 decode!). Подпись защищает от подмены, НО: alg=none, слабый секрет, нет проверки exp.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch07_jwt.png")

# ============================================================
print("== Глава 8: разведка и сканирование ==")

# 8.1 Методология пентеста
fig, ax = newfig(9.5, 4.0)
stages = [("Разведка", "OSINT, passive", BLUE), ("Сканирование", "nmap, порты", TEAL), ("Enumeration", "сервисы, учётки", AMBER), ("Эксплуатация", "уязвимость → доступ", RED), ("Пост-эксплуатация", "persistence, lateral", PURPLE), ("Отчёт", "риски, фиксы", GREEN)]
x = 2
for name, desc, col in stages:
    box(ax, x, 36, 14.5, 42, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 7.25, 66, name, color=col, fs=8, bold=True)
    txt(ax, x + 7.25, 48, desc, color=GRAY, fs=7.2)
    if x < 82:
        arrow(ax, x + 14.8, 57, x + 16.8, 57, color=GRAY, lw=1.6, ms=11)
    x += 16.9
txt(ax, 50, 14, "PTES / OSSTMM / Cyber Kill Chain. Методология = воспроизводимость + легальность + отчёт.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch08_methodology.png")

# 8.2 OSINT источники
fig, ax = newfig(9.5, 4.4)
sources = [
    ("whois / dig", "владелец домена, NS, MX", BLUE),
    ("crt.sh", "cert transparency →\nподдомены", TEAL),
    ("Shodan / Censys", "открытые порты,\nбаннеры", AMBER),
    ("HaveIBeenPwned", "утечки паролей", PURPLE),
    ("Google dorking", "site: inurl: filetype:", PINK),
    ("LinkedIn / job-сайты", "стек, люди компании", GRAY),
]
x = 3
for i, (name, desc, col) in enumerate(sources):
    cx = 3 + (i % 3) * 32.5
    cy = 84 - (i // 3) * 30
    box(ax, cx, cy - 10, 29, 20, WHITE, ec=col, lw=1.6, r=0.06)
    txt(ax, cx + 14.5, cy + 3, name, color=col, fs=8.5, bold=True)
    txt(ax, cx + 14.5, cy - 5, desc, color=GRAY, fs=7.5)
title(ax, "OSINT: шесть источников разведки", y=98)
save(fig, "ch08_osint.png")

# 8.3 nmap: техники
fig, ax = newfig(9.5, 4.4)
techs = [
    ("-sS SYN", "полуоткрытый,\nбыстрый, «тише»", BLUE),
    ("-sT connect", "полный TCP connect,\nвиден в логах", TEAL),
    ("-sU UDP", "медленный, для\nDNS/SNMP/NetBIOS", AMBER),
    ("-sV + -sC", "версии сервисов,\nNSE-скрипты", PURPLE),
    ("-A", "агрессивно: OS,\ntracert, скрипты", RED),
]
x = 3
for name, desc, col in techs:
    box(ax, x, 34, 17.5, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 8.75, 70, name, color=col, fs=8.8, bold=True)
    txt(ax, x + 8.75, 50, desc, color=INK, fs=7.8)
    x += 19.6
txt(ax, 50, 14, "Firewall/IDS увидят скан при любой технике. «Тише» ≠ «незаметно». Только свои цели/разрешённые.", color=GRAY, fs=8.5, italic=True)
title(ax, "nmap: основные техники сканирования")
save(fig, "ch08_nmap.png")

# 8.4 Пассивно vs активно
fig, ax = newfig(9.5, 4.2)
box(ax, 4, 30, 44, 52, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 26, 74, "Пассивная разведка", color=BLUE, fs=10.5, bold=True)
txt(ax, 26, 56, "Shodan, Censys, crt.sh,\nDNS-пассив, соцсети", color=INK, fs=8.5)
txt(ax, 26, 40, "цель не видит,\nследов нет", color=GRAY, fs=8.3, italic=True)
box(ax, 52, 30, 44, 52, PALERED, ec=RED, lw=2, r=0.04)
txt(ax, 74, 74, "Активная разведка", color=RED, fs=10.5, bold=True)
txt(ax, 74, 56, "nmap, enum4linux,\nbrute, сканеры", color=INK, fs=8.5)
txt(ax, 74, 40, "следы в логах,\nIDS алертит,\nнужно разрешение", color=GRAY, fs=8.3, italic=True)
txt(ax, 50, 14, "Пассивно → активно: сначала собери всё открытое, потом сканируй целенаправленно.", color=NAVY, fs=9, bold=True)
save(fig, "ch08_passive.png")

print("Часть 2 готова")