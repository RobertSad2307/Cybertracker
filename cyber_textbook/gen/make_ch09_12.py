# -*- coding: utf-8 -*-
"""Иллюстрации учебника — часть 3: главы 9–12."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *

# ============================================================
print("== Глава 9: эксплуатация и пост-эксплуатация ==")

# 9.1 Путь атаки: от скана до SYSTEM
fig, ax = newfig(9.5, 4.4)
stages = [("Разведка", "nmap,\nOSINT", BLUE), ("Эксплуатация", "уязвимость →\nпервый доступ", TEAL), ("Privesc", "получение\nпривилегий", AMBER), ("Lateral", "движение по\nсети", PURPLE), ("Persistence", "закрепление\nдоступа", PINK), ("Exfil", "вынос\nданных", RED)]
x = 2
for name, desc, col in stages:
    box(ax, x, 34, 14.5, 46, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 7.25, 68, name, color=col, fs=8.3, bold=True)
    txt(ax, x + 7.25, 48, desc, color=GRAY, fs=7.3)
    if x < 82:
        arrow(ax, x + 14.8, 57, x + 16.8, 57, color=GRAY, lw=1.6, ms=11)
    x += 16.9
txt(ax, 50, 14, "Каждый шаг оставляет следы в логах. Задача защитника — разорвать цепочку как можно раньше.", color=GRAY, fs=8.8, italic=True)
title(ax, "Kill chain атакующего: 6 шагов")
save(fig, "ch09_attackpath.png")

# 9.2 Privesc Linux: векторы
fig, ax = newfig(9.5, 4.4)
vecs = [
    ("SUID-файлы", "find / -perm -4000\n→ root-бинарь с дырой", RED),
    ("sudo misconfig", "sudo -l →\n(CMD) без пароля", AMBER),
    ("cron jobs", "writeable скрипт\nв root-cron", PURPLE),
    ("capabilities", "getcap → cap_setuid\n= эскалация", TEAL),
    ("docker group", "docker run -v /\n→ root на хосте", BLUE),
]
x = 3
for name, desc, col in vecs:
    box(ax, x, 34, 17.5, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 8.75, 70, name, color=col, fs=8.5, bold=True)
    txt(ax, x + 8.75, 50, desc, color=INK, fs=7.6)
    x += 19.6
txt(ax, 50, 14, "Автоматизация: LinPEAS, LinEnum. Ручной анализ важнее: понимания, Почему это работает.", color=GRAY, fs=8.5, italic=True)
title(ax, "Привилегированная эскалация в Linux: 5 векторов")
save(fig, "ch09_privesc.png")

# 9.3 Pass-the-Hash / латеральное движение
fig, ax = newfig(9.5, 4.4)
box(ax, 4, 36, 26, 44, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 17, 70, "Жертва 1", color=BLUE, fs=9.5, bold=True)
txt(ax, 17, 52, " NTLM-хэш\nв памяти (LSASS)", color=INK, fs=8)
box(ax, 38, 36, 26, 44, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 51, 70, "Жертва 2", color=TEAL, fs=9.5, bold=True)
txt(ax, 51, 52, "тот же хэш\n→ тот же вход", color=INK, fs=8)
box(ax, 72, 36, 24, 44, PALERED, ec=RED, lw=2, r=0.04)
txt(ax, 84, 70, "DC", color=RED, fs=9.5, bold=True)
txt(ax, 84, 52, "хэши всех\nучёток", color=INK, fs=8)
arrow(ax, 30.5, 58, 37.5, 58, color=GRAY, lw=2, ms=14)
arrow(ax, 64.5, 58, 71.5, 58, color=GRAY, lw=2, ms=14)
txt(ax, 34, 64, "PtH", color=RED, fs=8, bold=True)
txt(ax, 68, 64, "PtH", color=RED, fs=8, bold=True)
txt(ax, 50, 16, "Защита: разные локальные админ-пароли (LAPS), Credential Guard, ограничение logon rights, tier model.", color=GREEN, fs=8.8, bold=True)
save(fig, "ch09_pth.png")

# 9.4 Persistence: точки закрепления
fig, ax = newfig(9.5, 4.2)
spots = [
    ("cron / systemd", "таймер, юнит,\nавтозапуск", BLUE),
    ("SSH authorized_keys", "свой ключ →\nвход без пароля", TEAL),
    ("Registry Run", "HKLM\\...\\Run,\nсервис", AMBER),
    ("Golden Ticket", "поддельный TGT →\nвласть в домене", PURPLE),
]
x = 3
for name, desc, col in spots:
    box(ax, x, 34, 21, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 10.5, 70, name, color=col, fs=8.8, bold=True)
    txt(ax, x + 10.5, 50, desc, color=INK, fs=7.8)
    x += 24.5
txt(ax, 50, 14, "Detection: autoruns, chkrootkit, мониторинг новых сервисов/ключей/записей Run.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch09_persistence.png")

# ============================================================
print("== Глава 10: реверс-инженерия ==")

# 10.1 Компиляция: исходник → бинарь
fig, ax = newfig(9.5, 4.0)
stages = [("исходник\n.c", "человек\nчитает", BLUE), ("компилятор", "gcc:\nоптимизации", TEAL), ("объектный\n.o", "машинный код,\nрелокации", AMBER), ("исполняемый\nELF/PE", "секции .text/.data,\nимпорты", PURPLE), ("процесс\nв памяти", "стек, куча,\nзагрузки", GREEN)]
x = 3
for i, (name, desc, col) in enumerate(stages):
    box(ax, x, 34, 17, 46, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 8.5, 68, name, color=col, fs=8.5, bold=True)
    txt(ax, x + 8.5, 48, desc, color=GRAY, fs=7.5)
    if i < 4:
        arrow(ax, x + 17.3, 57, x + 19.3, 57, color=GRAY, lw=1.6, ms=11)
    x += 19.7
txt(ax, 50, 14, "Реверс = обратный ход: бинарь → ассемблер → псевдо-C (Ghidra). Исходника нет — восстанавливай логику.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch10_compile.png")

# 10.2 ELF/PE структура
fig, ax = newfig(9.5, 4.4)
box(ax, 4, 30, 44, 54, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 26, 76, "ELF (Linux)", color=BLUE, fs=10.5, bold=True)
elf = [".text — код", ".data/.bss — данные", ".dynamic — импорты", "ELF header — точки входа"]
y = 60
for s in elf:
    txt(ax, 10, y, s, color=INK, fs=8, ha="left")
    y -= 8
box(ax, 52, 30, 44, 54, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 74, 76, "PE (Windows)", color=TEAL, fs=10.5, bold=True)
pe = [".text — код", ".rdata — константы", ".idata — импорты", "DOS/NT header"]
y = 60
for s in pe:
    txt(ax, 58, y, s, color=INK, fs=8, ha="left")
    y -= 8
txt(ax, 50, 14, "Импорты палит malware: VirtualAllocEx, WriteProcessMemory, CreateRemoteThread → injection.", color=RED, fs=8.8, bold=True)
save(fig, "ch10_binaries.png")

# 10.3 Инструменты ревера
fig, ax = newfig(9.5, 4.2)
tools = [
    ("Ghidra", "декомпилятор\nв псевдо-C", BLUE),
    ("GDB / pwndbg", "отладка,\nпамять, регистры", TEAL),
    ("x64dbg", "отладка Windows,\nbreakpoints", AMBER),
    ("radare2 / rizin", "командный реверс,\nскрипты", PURPLE),
    ("strings / objdump", "быстрый триаж:\nстроки, секции", GREEN),
]
x = 3
for name, desc, col in tools:
    box(ax, x, 34, 17.5, 46, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x + 8.75, 70, name, color=col, fs=8.5, bold=True)
    txt(ax, x + 8.75, 50, desc, color=GRAY, fs=7.6)
    x += 19.6
txt(ax, 50, 14, "Порядок работы: strings → импорты → main → crypto-константы → отладка в действии.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch10_tools.png")

# 10.4 YARA правило
fig, ax = newfig(9.5, 4.2)
box(ax, 4, 30, 92, 54, "#0B1120", r=0.03)
yara = [
    ("rule TrojanExample", GREEN),
    ("{", GRAY),
    ("    strings:", SKY),
    ("        $s1 = \"cmd.exe\"  $s2 = \"http://c2.evil\" ", AMBER),
    ("    condition:", SKY),
    ("        $s1 and $s2", TEAL),
    ("}", GRAY),
]
y = 76
for line, col in yara:
    txt(ax, 10, y, line, color=col, fs=9, ha="left")
    y -= 8
txt(ax, 50, 14, "yara -r rules/ samples/ — поиск malware по строкам/байтам. YARA ловит паттерны, не поведение.", color=GRAY, fs=8.5, italic=True)
title(ax, "YARA: правило детекта")
save(fig, "ch10_yara.png")

# ============================================================
print("== Глава 11: защита инфраструктуры ==")

# 11.1 Defense in depth
fig, ax = newfig(9.5, 4.6)
layers = [
    ("Physical", "замки, биометрия, ЦОД", BLUE),
    ("Network", "фаервол, сегментация, IDS", TEAL),
    ("Host", "hardening, EDR, патчи", AMBER),
    ("Application", "auth, input validation, WAF", PURPLE),
    ("Data", "шифрование, DLP, бэкапы", GREEN),
]
y = 84
for i, (name, desc, col) in enumerate(layers):
    w = 84 - i * 12
    x = 8 + i * 6
    box(ax, x, y - 7, w, 12, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 3, y, name, color=col, fs=8.8, bold=True, ha="left")
    txt(ax, x + w - 3, y, desc, color=GRAY, fs=7.8, ha="right")
    y -= 15.5
txt(ax, 50, 8, "Каждый уровень компенсирует слабости другого. «Один фаервол» ≠ «безопасно».", color=GRAY, fs=8.8, italic=True)
title(ax, "Defense in Depth: многоуровневая защита")
save(fig, "ch11_diD.png")

# 11.2 Фаервол: stateful vs stateless
fig, ax = newfig(9.5, 4.2)
box(ax, 4, 30, 44, 52, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 26, 74, "Stateless", color=BLUE, fs=10.5, bold=True)
txt(ax, 26, 56, "каждый пакет\nотдельно", color=INK, fs=8.5)
txt(ax, 26, 40, "нет состояния соединения;\nнужны правила на обе стороны", color=GRAY, fs=8, italic=True)
box(ax, 52, 30, 44, 52, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 74, 74, "Stateful", color=TEAL, fs=10.5, bold=True)
txt(ax, 74, 56, "отслеживает сессии\n(соединения)", color=INK, fs=8.5)
txt(ax, 74, 40, "return-трафик разрешён\nавтоматически", color=GRAY, fs=8, italic=True)
txt(ax, 50, 14, "Правила: default deny, least privilege, logging. DMZ + VLAN-сегментация — база.", color=NAVY, fs=9, bold=True)
save(fig, "ch11_firewall.png")

# 11.3 SIEM пайплайн
fig, ax = newfig(9.5, 4.0)
stages = [("Агенты", "syslog,\nwinlogbeat", BLUE), ("Сбор", "Logstash/\nfilebeat", TEAL), ("Хранилище", "Elasticsearch/\nWazuh indexer", AMBER), ("Корреляция", "правила,\nSIGMA", PURPLE), ("Дашборд/алерт", "Kibana,\nSOC-экран", GREEN)]
x = 3
for i, (name, desc, col) in enumerate(stages):
    box(ax, x, 34, 17, 46, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 8.5, 68, name, color=col, fs=8.5, bold=True)
    txt(ax, x + 8.5, 48, desc, color=GRAY, fs=7.5)
    if i < 4:
        arrow(ax, x + 17.3, 57, x + 19.3, 57, color=GRAY, lw=1.6, ms=11)
    x += 19.7
txt(ax, 50, 14, "SIEM ≠ хранилище логов. Ценность — в правилах корреляции: 5×4625 за минуту → алерт.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch11_siem.png")

# 11.4 Incident response цикл
fig, ax = newfig(9.5, 4.2)
steps = [("Preparation", "подготовка,\nplaybooks", BLUE), ("Identification", "детект,\nтриаж", TEAL), ("Containment", "изоляция,\nблокировка", AMBER), ("Eradication", "удаление\nmalware", PURPLE), ("Recovery", "восстановление\nсервисов", GREEN), ("Lessons", "post-mortem,\nулучшение", PINK)]
x = 2
for i, (name, desc, col) in enumerate(steps):
    box(ax, x, 36, 14.5, 44, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 7.25, 68, name, color=col, fs=7.8, bold=True)
    txt(ax, x + 7.25, 50, desc, color=GRAY, fs=7.2)
    if i < 5:
        arrow(ax, x + 14.8, 58, x + 16.8, 58, color=GRAY, lw=1.6, ms=11)
    x += 16.9
arrow(ax, 96, 46, 96, 30, color=LGRAY, lw=1.4, ls="--")
arrow(ax, 96, 30, 6, 30, color=LGRAY, lw=1.4, ls="--")
arrow(ax, 6, 30, 6, 46, color=LGRAY, lw=1.4, ls="--")
txt(ax, 50, 14, "PICERLO: цикл Zamкается — chaque инцидент делает защиту лучше.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch11_picerlo.png")

# ============================================================
print("== Глава 12: облака и контейнеры ==")

# 12.1 Shared responsibility
fig, ax = newfig(9.5, 4.4)
box(ax, 4, 30, 44, 52, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 26, 74, "Провайдер", color=BLUE, fs=10.5, bold=True)
txt(ax, 26, 56, "Security OF the cloud:\nфизика, hypervisor,\nрегионы", color=INK, fs=8.5)
box(ax, 52, 30, 44, 52, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 74, 74, "Ты", color=TEAL, fs=10.5, bold=True)
txt(ax, 74, 56, "Security IN the cloud:\nIAM, сети, данные,\nприложения", color=INK, fs=8.5)
txt(ax, 50, 14, "Утечка из публичного S3-bucket — косяк пользователя, не AWS. Разграничение ответственности — база.", color=NAVY, fs=9, bold=True)
save(fig, "ch12_sharedresp.png")

# 12.2 Docker изоляция
fig, ax = newfig(9.5, 4.4)
box(ax, 4, 30, 92, 52, WHITE, ec=NAVY, lw=1.6, r=0.03)
txt(ax, 50, 76, "Хост (ядро)", color=NAVY, fs=9.5, bold=True)
boxes = [("Container A", "namespace:\nPID, NET, MNT", BLUE), ("Container B", "cgroups:\nlimits", TEAL), ("Container C", "seccomp:\nsyscalls", AMBER)]
x = 8
for name, desc, col in boxes:
    box(ax, x, 38, 26, 30, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x + 13, 60, name, color=col, fs=8.5, bold=True)
    txt(ax, x + 13, 46, desc, color=GRAY, fs=7.5)
    x += 30
txt(ax, 50, 14, "Контейнер ≠ ВМ: общее ядро. Escape (privileged, docker.sock) → доступ к хосту.", color=RED, fs=8.8, bold=True)
save(fig, "ch12_docker.png")

# 12.3 Kubernetes архитектура
fig, ax = newfig(9.5, 4.6)
box(ax, 4, 46, 44, 36, PALEBLUE, ec=BLUE, lw=2, r=0.04)
txt(ax, 26, 74, "Control plane", color=BLUE, fs=9.5, bold=True)
txt(ax, 26, 58, "API server · etcd\nscheduler · controller", color=INK, fs=8)
box(ax, 52, 46, 44, 36, PALETEAL, ec=TEAL, lw=2, r=0.04)
txt(ax, 74, 74, "Nodes", color=TEAL, fs=9.5, bold=True)
txt(ax, 74, 58, "kubelet · kube-proxy\npods", color=INK, fs=8)
pods = ["pod 1", "pod 2", "pod 3"]
x = 56
for p in pods:
    box(ax, x, 30, 12, 10, WHITE, ec=GREEN, lw=1.4)
    txt(ax, x + 6, 35, p, color=GREEN, fs=7.5)
    x += 13.5
txt(ax, 50, 14, "RBAC: кто что может. NetworkPolicy: egress/ingress. Secrets: шифрование в etcd.", color=GRAY, fs=8.5, italic=True)
save(fig, "ch12_k8s.png")

# 12.4 DevSecOps pipeline
fig, ax = newfig(9.5, 4.0)
stages = [("commit", "git", GRAY), ("SAST", "semgrep,\nCodeQL", BLUE), ("SCA", "deps,\nDependabot", TEAL), ("secrets", "trufflehog,\ngitleaks", AMBER), ("build", "image,\nsigning", PURPLE), ("DAST", "OWASP ZAP", PINK), ("deploy", "prod,\nmonitor", GREEN)]
x = 1.5
for i, (name, desc, col) in enumerate(stages):
    box(ax, x, 36, 12.5, 42, WHITE, ec=col if col != GRAY else LGRAY, lw=1.6, r=0.06)
    txt(ax, x + 6.25, 66, name, color=col if col != GRAY else NAVY, fs=7.6, bold=True)
    txt(ax, x + 6.25, 48, desc, color=GRAY, fs=6.8)
    if i < 6:
        arrow(ax, x + 12.8, 57, x + 14.2, 57, color=GRAY, lw=1.4, ms=10)
    x += 14.3
txt(ax, 50, 14, "Shift-left: безопасность на каждом этапе CI/CD. Пайплайн = автоматический gate.", color=GRAY, fs=8.8, italic=True)
save(fig, "ch12_devsecops.png")

print("Часть 3 готова")