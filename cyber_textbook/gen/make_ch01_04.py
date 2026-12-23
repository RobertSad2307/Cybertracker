# -*- coding: utf-8 -*-
"""Иллюстрации учебника — часть 1: главы 1–4 (фундамент)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *

# ============================================================
print("== Глава 1: компьютер, ОС, процессы, память, ФС ==")

# 1.1 Архитектура фон Неймана
fig, ax = newfig(10.0, 4.6)
comps = [
    ("CPU", "процессор\nисполняет инструкции", BLUE, PALEBLUE),
    ("RAM", "оперативная память\nактивные данные", TEAL, PALETEAL),
    ("SSD/HDD", "постоянная память\nфайлы и программы", AMBER, PALEAMBER),
    ("I/O", "устройства ввода-вывода\nсеть, диск, экран", PURPLE, PALEPURPLE),
]
x = 2
for name, desc, accent, pale in comps:
    box(ax, x, 34, 21, 46, pale, ec=accent, lw=2, r=0.05)
    box(ax, x, 68, 21, 12, accent, r=0.05)
    txt(ax, x + 10.5, 74, name, color=WHITE, fs=11, bold=True)
    txt(ax, x + 10.5, 50, desc, color=INK, fs=8.5)
    x += 24.5
# bus
box(ax, 2, 22, 95.5, 5, LGRAY, r=0.03)
txt(ax, 50, 24.5, "шина (data / address / control)", color=NAVY, fs=8.5, bold=True)
for xx in (12.5, 37, 61.5, 86):
    arrow(ax, xx, 34, xx, 27.5, color=GRAY, lw=1.6, style="<|-|>", ms=12)
txt(ax, 50, 12, "fetch → decode → execute: CPU берёт инструкции из RAM и выполняет по одной", color=GRAY, fs=9, italic=True)
title(ax, "Архитектура фон Неймана", "Программа — это данные в памяти; всё связано шиной", y=96)
save(fig, "ch01_neumann.png")

# 1.2 Ядро ОС и уровни
fig, ax = newfig(8.0, 6.0)
layers = [
    ("Пользовательские программы", "браузер, игры, твой Python-сканер", BLUE, PALEBLUE),
    ("Оболочка (shell / GUI)", "cmd, PowerShell, bash — интерфейс к ядру", TEAL, PALETEAL),
    ("Ядро (kernel)", "процессы · память · файлы · устройства · драйверы", AMBER, PALEAMBER),
    ("Железо", "CPU · RAM · диск · сеть", GRAY, LGRAY),
]
y = 78
for name, desc, accent, pale in layers:
    box(ax, 8, y, 84, 15, pale, ec=accent, lw=1.8)
    txt(ax, 50, y + 9.5, name, color=NAVY, fs=10.5, bold=True)
    txt(ax, 50, y + 3.5, desc, color=GRAY, fs=8.5)
    if y > 20:
        arrow(ax, 50, y - 0.3, 50, y - 2.2, color=GRAY, lw=1.8, ms=13)
    y -= 20
txt(ax, 50, 6, "Системный вызов — единственная «дверь» программы в ядро. Всё, что делает программа, идёт через ОС.", color=GRAY, fs=8.5, italic=True)
title(ax, "Уровни ОС: от пользователя до железа")
save(fig, "ch01_kernel.png")

# 1.3 Процессы: программа vs процесс
fig, ax = newfig(9.5, 4.4)
box(ax, 4, 30, 42, 52, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 25, 72, "ПРОГРАММА", color=BLUE, fs=12, bold=True)
txt(ax, 25, 58, "пассивный файл на диске\nchrome.exe · nginx · scan.py", color=INK, fs=8.8)
txt(ax, 25, 40, "одна программа →\nмного процессов", color=GRAY, fs=8.5, italic=True)
box(ax, 54, 30, 42, 52, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 75, 72, "ПРОЦЕСС", color=TEAL, fs=12, bold=True)
txt(ax, 75, 58, "исполняемый экземпляр:\nPID · память · потоки · дескрипторы", color=INK, fs=8.8)
txt(ax, 75, 40, "изолированное адресное\nпространство", color=GRAY, fs=8.5, italic=True)
arrow(ax, 46.5, 56, 53.5, 56, color=GRAY, lw=2.5, ms=18)
txt(ax, 50, 62, "запуск", color=GRAY, fs=8.5)
txt(ax, 50, 16, "Родительский процесс создаёт дочерние (fork/CreateProcess). PID — идентификатор; kill/Stop-Process убивает процесс, а не программу.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch01_process.png")

# 1.4 Стек и куча + виртуальная память
fig, ax = newfig(9.5, 5.0)
# process address space
box(ax, 6, 12, 56, 76, WHITE, ec=NAVY, lw=1.6, r=0.03)
txt(ax, 34, 92, "Адресное пространство процесса", color=NAVY, fs=9.5, bold=True)
box(ax, 10, 70, 48, 12, PALEBLUE, ec=BLUE, lw=1.2)
txt(ax, 34, 76, "код (text) — инструкции", color=INK, fs=8)
box(ax, 10, 56, 48, 11, PALETEAL, ec=TEAL, lw=1.2)
txt(ax, 34, 61.5, "данные (data/bss) — глобальные", color=INK, fs=8)
box(ax, 10, 38, 48, 15, PALEAMBER, ec=AMBER, lw=1.2)
txt(ax, 34, 48, "куча (heap) →\nmalloc/new, растёт вверх", color=INK, fs=8)
box(ax, 10, 20, 48, 15, PALERED, ec=RED, lw=1.2)
txt(ax, 34, 27, "стек (stack) ←\nкадры функций, растёт вниз", color=INK, fs=8)
arrow(ax, 34, 38.5, 34, 35.5, color=GRAY, lw=1.4, style="<|-|>", ms=10)
txt(ax, 66, 76, "Виртуальная память:", color=NAVY, fs=9.5, bold=True, ha="left")
txt(ax, 66, 62, "каждому процессу ОС показывает\n«своё» непрерывное адресное\nпространство. Физически страницы\nмогут лежать вразброс или в swap.", color=INK, fs=8.5, ha="left")
txt(ax, 66, 34, "Изоляция = фундамент\nбезопасности: процесс\nне видит чужую память\nбез системного вызова.", color=TEAL, fs=9, bold=True, ha="left")
txt(ax, 66, 16, "Переполнение буфера в стеке →\nперезапись адреса возврата →\nклассический эксплойт (урок 10).", color=RED, fs=8.5, ha="left")
save(fig, "ch01_memory.png")

# 1.5 Файловая система и пути
fig, ax = newfig(9.5, 4.8)
# tree
root = (50, 88)
rows = [
    [("/ (корень)", NAVY), ("C:\\ (Windows)", BLUE), ("/home/user", TEAL)],
    [("C:\\Users", BLUE), ("C:\\Windows", AMBER), ("/etc", PURPLE)],
    [("Documents", GRAY), ("System32", GRAY), ("/var/log", GRAY)],
]
xs = [16, 50, 84]
for r, row in enumerate(rows):
    for c, ((label, col), xx) in enumerate(zip(row, xs)):
        y = 70 - r * 26
        box(ax, xx - 13, y - 7, 26, 13, WHITE if r else PALEBLUE, ec=col, lw=1.6)
        txt(ax, xx, y, label, color=col, fs=8.5, bold=(r == 0))
        if r == 0 and c == 0:
            pass
# connectors
for c in range(3):
    arrow(ax, xs[c], 81, xs[c], 76.5, color=LGRAY, lw=1.4, ms=10)
for r in range(1):
    for c in range(3):
        arrow(ax, xs[c], 63, xs[c], 58.5, color=LGRAY, lw=1.2, ms=10)
txt(ax, 50, 8, "Абсолютный путь — от корня (/ или C:\\). Относительный — от текущей папки (.), ..", color=GRAY, fs=8.8, italic=True)
txt(ax, 12, 92, "Права файла:\nrwx (Linux) / ACL (Windows)", color=AMBER, fs=8.5, bold=True, ha="left")
title(ax, "Файловая система — дерево; файл = данные + метаданные")
save(fig, "ch01_fs.png")

# 1.6 Терминал: GUI vs CLI
fig, ax = newfig(9.0, 4.2)
box(ax, 4, 26, 44, 56, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 26, 74, "GUI", color=BLUE, fs=13, bold=True)
txt(ax, 26, 60, "кнопки, окна, мышь", color=INK, fs=9)
txt(ax, 26, 44, "удобно для человека,\nно не автоматизируется", color=GRAY, fs=8.3, italic=True)
box(ax, 52, 26, 44, 56, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 74, 74, "CLI (терминал)", color=TEAL, fs=13, bold=True)
txt(ax, 74, 60, "команды, пайпы, скрипты", color=INK, fs=9)
txt(ax, 74, 44, "точно, повторяемо,\nавтоматизируемо", color=GRAY, fs=8.3, italic=True)
txt(ax, 50, 14, "Инженер по ИБ говорит на CLI: 100 машин, 1000 логов, 1 скан — только командой.", color=NAVY, fs=9.5, bold=True)
save(fig, "ch01_cli.png")

# ============================================================
print("== Глава 2: сети ==")

# 2.1 OSI + TCP/IP (адаптировано, своё)
fig, ax = newfig(8.4, 8.0)
layers = [
    ("7-6", "ПРИКЛАДНОЙ", "HTTP · DNS · SMTP · SSH", BLUE, PALEBLUE, "сообщения приложений"),
    ("5", "СЕАНСОВЫЙ", "сессии, RPC", SKY, PALEBLUE, "начало/конец разговора"),
    ("4", "ТРАНСПОРТНЫЙ", "TCP · UDP · порты", TEAL, PALETEAL, "доставка между хостами"),
    ("3", "СЕТЕВОЙ", "IP · ICMP", CYAN, PALECYAN, "адресация и маршруты"),
    ("2", "КАНАЛЬНЫЙ", "Ethernet · MAC · ARP", AMBER, PALEAMBER, "доставка в сегменте"),
    ("1", "ФИЗИЧЕСКИЙ", "биты, кабели, радиосигналы", ORANGE, PALEORANGE, "физика"),
]
y = 80
for num, name, proto, accent, pale, note in layers:
    box(ax, 6, y, 52, 10.5, pale, ec=accent, lw=1.4)
    box(ax, 6, y, 1.6, 10.5, accent, r=0)
    badge(ax, 2.8, y + 5.25, 3.6, num, accent, fs=9.5)
    txt(ax, 10, y + 5.25, name, color=NAVY, fs=10, bold=True, ha="left")
    txt(ax, 31.5, y + 5.25, proto, color=accent, fs=7.8, ha="left")
    txt(ax, 61, y + 5.25, note, color=GRAY, fs=7.6, ha="left", italic=True)
    y -= 13.8
txt(ax, 25, 4, "TCP/IP-стек (4 уровня) — то, что реально работает в интернете", color=GRAY, fs=8, italic=True)
title(ax, "Модель OSI — язык всей ИБ", "Выучи наизусть: на нём говорят фаерволы, IDS, аналитики", y=99)
save(fig, "ch02_osi.png")

# 2.2 Инкапсуляция
fig, ax = newfig(9.5, 4.6)
packets = [
    ("Данные приложения", "T", PURPLE),
    ("+ TCP:\nпорты, порядок, окно", "сегмент", TEAL),
    ("+ IP:\nадреса src/dst", "пакет", CYAN),
    ("+ Ethernet:\nMAC src/dst", "кадр", AMBER),
    ("биты 0101…", "сигнал", ORANGE),
]
x = 2
for i, (label, name, accent) in enumerate(packets):
    w = 17.5 if i == 0 else 18.5
    box(ax, x, 30, w, 42, WHITE, ec=accent, lw=2, r=0.04)
    if i > 0:
        txt(ax, x + w / 2, 62, "обёртка уровня", color=accent, fs=8, bold=True)
    txt(ax, x + w / 2, 50, label, color=INK, fs=8.3)
    txt(ax, x + w / 2, 36, name.upper(), color=accent, fs=8, bold=True)
    if i < 4:
        arrow(ax, x + w + 0.3, 51, x + w + 2.2, 51, color=GRAY, lw=2, ms=14)
    x += w + 2.6
txt(ax, 50, 82, "Отправитель заворачивает слой за слоем, получатель разворачивает", color=NAVY, fs=10.5, bold=True)
txt(ax, 50, 14, "Каждый заголовок — данные для соответствующего уровня. Это то, что ты видишь в Wireshark.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch02_encapsulation.png")

# 2.3 IP-адресация: публичные/приватные, NAT, маска
fig, ax = newfig(9.5, 4.6)
box(ax, 3, 30, 44, 52, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 25, 74, "Приватные адреса (NAT)", color=BLUE, fs=10.5, bold=True)
txt(ax, 25, 60, "10.0.0.0/8\n172.16.0.0/12\n192.168.0.0/16", color=INK, fs=9)
txt(ax, 25, 40, "не маршрутизируются\nв интернете; твоя домашняя\nсеть — именно такая", color=GRAY, fs=8, italic=True)
box(ax, 53, 30, 44, 52, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 75, 74, "Публичные адреса", color=TEAL, fs=10.5, bold=True)
txt(ax, 75, 60, "уникальны в интернете\nмаршрутизируются", color=INK, fs=9)
txt(ax, 75, 40, "NAT превращает\n«приватный+порт»\nв «публичный:порт»", color=GRAY, fs=8, italic=True)
arrow(ax, 47.5, 56, 52.5, 56, color=GRAY, lw=2.2, ms=16)
txt(ax, 50, 16, "CIDR /24 = маска 255.255.255.0 = 256 адресов (254 для хостов). Маршрутизатор соединяет сети; TTL предотвращает петли.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch02_ip.png")

# 2.4 TCP handshake
fig, ax = newfig(9.5, 4.6)
box(ax, 4, 34, 36, 46, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 22, 72, "Клиент", color=BLUE, fs=11, bold=True)
txt(ax, 22, 56, " случайный\nseq=x", color=INK, fs=9)
box(ax, 60, 34, 36, 46, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 78, 72, "Сервер", color=TEAL, fs=11, bold=True)
txt(ax, 78, 56, "слушает порт\n(напр. 443)", color=INK, fs=9)
steps = [
    ("1. SYN →", "«хочу соединиться, мой seq=x»", BLUE),
    ("← 2. SYN-ACK", "«ок, мой seq=y, твой x+1 received»", TEAL),
    ("3. ACK →", "«принято, мой следующий seq=x+1»", GREEN),
]
y = 92
for i, (s, d, col) in enumerate(steps):
    yy = 84 - i * 12
    arrow(ax, 40.5, yy + 2, 59.5, yy + 2, color=col, lw=2, ms=14)
    txt(ax, 50, yy + 6.5, s, color=col, fs=9, bold=True)
txt(ax, 50, 20, "После handshake: двусторонняя передача с подтверждением, окном и повторами. UDP — без handshake (скорость важнее надёжности).", color=GRAY, fs=8.5, italic=True)
title(ax, "TCP 3-way handshake — установление соединения")
save(fig, "ch02_handshake.png")

# 2.5 DNS-резолвинг
fig, ax = newfig(9.5, 4.8)
nodes = [
    ("Браузер", "знает только\nимя ya.ru", BLUE, PALEBLUE, 8),
    ("Рекурсивный\nрезолвер (DNS)", "провайдер/8.8.8.8\nкэширует ответы", TEAL, PALETEAL, 38),
    ("Корневые\nсерверы", ". → NS для .ru", AMBER, PALEAMBER, 68),
    ("NS-сервер\nзоны ya.ru", "даёт A-запись → IP", GREEN, PALEGREEN, 90),
]
for i, (name, desc, accent, pale, xx) in enumerate(nodes):
    w = 22 if i in (1, 2) else 20
    box(ax, xx - w / 2, 44, w, 34, pale, ec=accent, lw=1.8, r=0.05)
    txt(ax, xx, 68, name, color=NAVY, fs=8.8, bold=True)
    txt(ax, xx, 52, desc, color=GRAY, fs=7.8)
    if i < 3:
        arrow(ax, xx + w / 2 + 0.5, 61, nodes[i + 1][4] - nodes[i + 1][3 + 1] / 2 - 0.5 if False else nodes[i+1][4] - (22 if i+1 in (1,2) else 20)/2 - 0.5, 61, color=GRAY, lw=1.8, ms=13)
txt(ax, 50, 24, "Типы записей: A (IPv4), AAAA (IPv6), CNAME (псевдоним), MX (почта), TXT (SPF/верификация), NS (сервер зоны).", color=INK, fs=8.8)
txt(ax, 50, 10, "DNS работает по UDP/53 (быстро). TCP/53 — для больших ответов и zone transfer. DoH/DoT шифруют DNS.", color=GRAY, fs=8.3, italic=True)
save(fig, "ch02_dns.png")

# 2.6 Wireshark: что видит аналитик
fig, ax = newfig(9.5, 4.4)
box(ax, 3, 24, 94, 56, "#0B1120", r=0.03)
txt(ax, 6, 74, "Wireshark: слои пакета", color=SKY, fs=9, bold=True, ha="left")
rows = [
    ("Frame", "физика: длина, время", GRAY),
    ("Ethernet II", "MAC src/dst, EtherType", AMBER),
    ("IP", "адрес 192.168.1.5 → 93.158.134.3, TTL, протокол", CYAN),
    ("TCP", "порт 52344 → 443, seq/ack, флаги SYN/ACK, окно", TEAL),
    ("TLS", "Client Hello (SNI: ya.ru), шифрованный payload", PURPLE),
]
y = 64
for proto, desc, col in rows:
    txt(ax, 10, y, proto, color=col, fs=8.5, bold=True, ha="left")
    txt(ax, 30, y, desc, color="#CBD5E1", fs=8, ha="left")
    y -= 9.5
txt(ax, 50, 12, "Фильтры: ip.addr==1.2.3.4 · tcp.port==443 · dns · tcp.flags.syn==1 · http.request.method==POST", color=GREEN, fs=8.5)
title(ax, "Как читать пакет в Wireshark")
save(fig, "ch02_wireshark.png")

# ============================================================
print("== Глава 3: кодинг ==")

# 3.1 Путь кода
fig, ax = newfig(9.5, 4.0)
steps = [("scan.py", "исходник\n(текст)", BLUE),
         ("интерпретатор", "компиляция в\nбайткод .pyc", TEAL),
         ("процесс в RAM", "объекты, память,\nстек и куча", AMBER),
         ("результат", "вывод, файл,\nсетевой пакет", GREEN)]
x = 4
for name, desc, col in steps:
    box(ax, x, 34, 20, 44, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10, 66, name, color=col, fs=9.5, bold=True)
    txt(ax, x + 10, 48, desc, color=INK, fs=8)
    if x < 80:
        arrow(ax, x + 20.5, 56, x + 23.5, 56, color=GRAY, lw=2, ms=14)
    x += 24
txt(ax, 50, 14, "Traceback читается снизу вверх: последняя строка — где упало, выше — путь вызова.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch03_pyflow.png")

# 3.2 Типы данных
fig, ax = newfig(9.5, 4.2)
types = [
    ("int / float", "числа", BLUE),
    ("str", "текст", TEAL),
    ("list [ ]", "упорядоченный,\nизменяемый", AMBER),
    ("dict {k:v}", "пары ключ-значение", PURPLE),
    ("set { }", "уникальные,\nбез порядка", PINK),
]
x = 3
for name, desc, col in types:
    box(ax, x, 34, 17.5, 42, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 8.75, 62, name, color=col, fs=9, bold=True)
    txt(ax, x + 8.75, 46, desc, color=INK, fs=8)
    x += 19.6
txt(ax, 50, 16, "Тип определяет поведение: len(), итерация, сравнение. Изменяемость (list vs tuple) влияет на использование в ключах dict.", color=GRAY, fs=8.5, italic=True)
title(ax, "Контейнеры Python — основные коробочки")
save(fig, "ch03_types.png")

# 3.3 Bash пайплайн
fig, ax = newfig(9.5, 4.0)
cmds = ["cat access.log", "grep ' 401 '", "awk '{print $1}'", "sort", "uniq -c", "sort -nr", "head"]
x = 1.5
for i, c in enumerate(cmds):
    w = 13.6
    box(ax, x, 42, w, 22, PALEBLUE if i % 2 == 0 else WHITE, ec=BLUE if i % 2 == 0 else LGRAY, lw=1.4, r=0.06)
    txt(ax, x + w / 2, 53, c, color=NAVY, fs=7.6, bold=(i == 1))
    if i < len(cmds) - 1:
        arrow(ax, x + w + 0.2, 53, x + w + 1.6, 53, color=GRAY, lw=1.6, ms=11)
    x += w + 1.9
txt(ax, 50, 26, "Пайплайн = конвейер: вывод каждого звена — вход следующего. Код возврата — последнего звена (set -o pipefail — для надёжности).", color=GRAY, fs=8.8, italic=True)
txt(ax, 50, 12, "Результат: топ IP-адресов, давших 401 — за одну строку.", color=GREEN, fs=9, bold=True)
save(fig, "ch03_pipeline.png")

# 3.4 Regex
fig, ax = newfig(9.5, 4.2)
box(ax, 3, 30, 94, 52, "#0B1120", r=0.03)
patterns = [
    (r"\d", "одна цифра", "127.0.0.1 → 1 2 7 0 0 1"),
    (r"\w+", "слово (буквы/цифры)", "admin → admin"),
    (r"(\d{1,3}\.){3}", "группа IP-октетов", "192.168."),
    (r"^ERROR", "якорь начала строки", "ERROR ..."),
    (r"[a-z]+@[a-z]+\.[a-z]+", "email-паттерн", "user@site.ru"),
]
y = 74
for pat, meaning, example in patterns:
    txt(ax, 8, y, pat, color=SKY, fs=9, bold=True, ha="left")
    txt(ax, 46, y, meaning, color="#CBD5E1", fs=8.3, ha="left")
    txt(ax, 92, y, example, color=GREEN, fs=8.3, ha="left")
    y -= 9.5
txt(ax, 50, 14, "regex101.com — визуализатор: вставляешь текст и паттерн, видишь совпадения. Обязателен к использованию.", color=GRAY, fs=8.8, italic=True)
title(ax, "Регулярные выражения — скалпель безопасника")
save(fig, "ch03_regex.png")

# 3.5 Git
fig, ax = newfig(9.5, 4.0)
stages = [("working\ndirectory", "правки\nв файлах", GRAY),
          ("staging\n(index)", "git add —\nподготовлено", AMBER),
          ("local repo\n(.git)", "git commit —\nсохранено", BLUE),
          ("remote\n(GitHub)", "git push —\nв облако", TEAL)]
x = 4
for i, (name, desc, col) in enumerate(stages):
    box(ax, x, 34, 20, 44, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10, 64, name, color=col, fs=9, bold=True)
    txt(ax, x + 10, 46, desc, color=INK, fs=8)
    if i < 3:
        arrow(ax, x + 20.5, 56, x + 23.5, 56, color=GRAY, lw=2, ms=14)
    x += 24
labels = ["git add", "", "git commit", "", "git push"]
txt(ax, 50, 14, "Каждый коммит — снимок проекта + сообщение. История = откат, аудит, портфолио.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch03_git.png")

# ============================================================
print("== Глава 4: Linux ==")

# 4.1 FHS
fig, ax = newfig(9.0, 5.0)
dirs = [
    ("/bin, /usr/bin", "исполняемые файлы", BLUE),
    ("/etc", "конфигурация системы", TEAL),
    ("/var/log", "журналы", AMBER),
    ("/home", "домашние папки", PURPLE),
    ("/proc, /dev", "процессы и устройства", PINK),
    ("/tmp", "временные файлы", GRAY),
]
y = 84
for name, desc, col in dirs:
    box(ax, 6, y - 6, 40, 11, WHITE, ec=col, lw=1.5)
    txt(ax, 26, y, name, color=col, fs=9, bold=True)
    txt(ax, 52, y, desc, color=INK, fs=8.5, ha="left")
    y -= 14
txt(ax, 78, 50, "Всё — файл,\nвключая устройства\nи процессы.\n\nКонфиги — текст:\nчитай, правь,\nвозвращайся.", color=GRAY, fs=8.5, italic=True, ha="left")
title(ax, "Иерархия FHS: где что лежит")
save(fig, "ch04_fhs.png")

# 4.2 Права rwx
fig, ax = newfig(9.5, 4.2)
box(ax, 4, 30, 92, 52, WHITE, ec=NAVY, lw=1.6, r=0.03)
txt(ax, 8, 76, "-rwxr-xr-x  1 root root  4.2K  scan.sh", color=GREEN, fs=10, bold=True, ha="left")
# highlight groups
txt(ax, 12.5, 66, "владелец\nrwx = 7", color=BLUE, fs=8.5, bold=True)
txt(ax, 33, 66, "группа\nr-x = 5", color=TEAL, fs=8.5, bold=True)
txt(ax, 53, 66, "остальные\nr-x = 5", color=AMBER, fs=8.5, bold=True)
txt(ax, 8, 48, "r=4  w=2  x=1 — сумма по каждой тройке. chmod 755 = rwxr-xr-x.", color=INK, fs=8.8, ha="left")
txt(ax, 8, 38, "setuid (rws у исполняемого): запуск от имени владельца файла → типичный вектор эскалации.", color=RED, fs=8.5, ha="left")
txt(ax, 50, 14, "Правило: минимально необходимые права. 777 — не «безопасно», а «открыто всем».", color=GRAY, fs=8.8, italic=True)
title(ax, "Права Linux: кто и что может")
save(fig, "ch04_perms.png")

# 4.3 systemd и юниты
fig, ax = newfig(9.5, 4.0)
box(ax, 4, 36, 28, 44, PALEBLUE, ec=BLUE, lw=2, r=0.05)
txt(ax, 18, 70, "systemd", color=BLUE, fs=11, bold=True)
txt(ax, 18, 52, "PID 1\nменеджер систем\nи сервисов", color=INK, fs=8.5)
units = [("nginx.service", "веб-сервер", TEAL), ("ssh.service", "удалённый доступ", AMBER), ("cron.timer", "по расписанию", PURPLE)]
y = 74
for name, desc, col in units:
    box(ax, 40, y - 6, 56, 11, WHITE, ec=col, lw=1.5)
    txt(ax, 44, y, name, color=col, fs=8.5, bold=True, ha="left")
    txt(ax, 92, y, desc, color=GRAY, fs=8, ha="right")
    arrow(ax, 32.5, y, 39.5, y, color=LGRAY, lw=1.4, ms=10)
    y -= 15
txt(ax, 50, 16, "systemctl start/stop/enable/status · journalctl -u X -f — смотри логи сервиса в реальном времени.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch04_systemd.png")

# 4.4 SSH: ключи
fig, ax = newfig(9.5, 4.4)
box(ax, 4, 34, 40, 48, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 24, 74, "Клиент", color=BLUE, fs=11, bold=True)
txt(ax, 24, 58, "приватный ключ\n~/.ssh/id_ed25519\n(никогда не покидает)", color=INK, fs=8.5)
box(ax, 56, 34, 40, 48, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 76, 74, "Сервер", color=TEAL, fs=11, bold=True)
txt(ax, 76, 58, "публичный ключ\n~/.ssh/authorized_keys\n+ sshd_config", color=INK, fs=8.5)
arrow(ax, 44.5, 62, 55.5, 62, color=GRAY, lw=2, ms=15)
txt(ax, 50, 68, "проверка ключом", color=GRAY, fs=8)
txt(ax, 50, 50, "Приватный ключ = подпись; сервер проверяет публичным.\nПароль по сети не летит. Потеря приватного файла = компрометация.", color=GRAY, fs=8.3, italic=True)
txt(ax, 50, 16, "Hardening: PasswordAuthentication no, key-only, fail2ban, Ed25519.", color=GREEN, fs=9, bold=True)
save(fig, "ch04_ssh.png")

# 4.5 Путь пакета в Linux (iptables)
fig, ax = newfig(9.5, 4.0)
stages = [("пакет\nвходит", GRAY), ("PREROUTING\n(mangle/nat)", BLUE), ("routing\nрешение", TEAL), ("INPUT\nfilter", AMBER), ("локальный\nпроцесс", GREEN), ("OUTPUT\nfilter", PURPLE), ("исходящий\nпакет", GRAY)]
x = 1.5
for i, (name, col) in enumerate(stages):
    if isinstance(col, str) and col.startswith("#"):
        col = GRAY
    box(ax, x, 40, 12.5, 28, WHITE, ec=col if col != GRAY else LGRAY, lw=1.8, r=0.06)
    txt(ax, x + 6.25, 54, name, color=col if col != GRAY else NAVY, fs=7.6, bold=True)
    if i < len(stages) - 1:
        arrow(ax, x + 12.8, 54, x + 14.2, 54, color=GRAY, lw=1.6, ms=11)
    x += 14.3
txt(ax, 50, 18, "Цепочки: PREROUTING → INPUT (входящие к тебе) → OUTPUT (исходящие) → POSTROUTING. Правило = цепочка + совпадение + действие (ACCEPT/DROP).", color=GRAY, fs=8.5, italic=True)
save(fig, "ch04_iptables.png")

print("Часть 1 готова:", len(os.listdir(OUT)), "файлов")