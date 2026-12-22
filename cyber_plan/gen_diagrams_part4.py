# -*- coding: utf-8 -*-
"""Иллюстрации v2. Часть 3: уроки 7–16. Запуск на хосте."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Polygon, Rectangle
import matplotlib.patches as mpatches
import os, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets2")
os.makedirs(OUT, exist_ok=True)

NAVY="#0F172A"; BLUE="#2563EB"; SKY="#60A5FA"; PALEBLUE="#DBEAFE"
TEAL="#0D9488"; PALETEAL="#CCFBF1"; CYAN="#06B6D4"; PALECYAN="#CFFAFE"
AMBER="#D97706"; PALEAMBER="#FEF3C7"; ORANGE="#EA580C"; PALEORANGE="#FFEDD5"
RED="#DC2626"; PALERED="#FEE2E2"; GREEN="#059669"; PALEGREEN="#D1FAE5"
PURPLE="#7C3AED"; PALEPURPLE="#EDE9FE"; PINK="#DB2777"; PALEPINK="#FCE7F3"
GRAY="#64748B"; LGRAY="#E2E8F0"; INK="#1E293B"; WHITE="#FFFFFF"; CREAM="#FFFBEB"

import matplotlib.font_manager as _fm
_fams = {f.name for f in _fm.fontManager.ttflist}
plt.rcParams.update({"font.family":"Arial" if "Arial" in _fams else "DejaVu Sans","font.size":10})

def newfig(w,h,bg=WHITE):
    fig,ax=plt.subplots(figsize=(w,h))
    ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
    fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
    return fig,ax

def box(ax,x,y,w,h,fc,ec="none",lw=1.5,r=0.03,alpha=1.0,ls="-"):
    p=FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=lw,alpha=alpha,linestyle=ls)
    ax.add_patch(p); return p

def txt(ax,x,y,s,color=INK,fs=10,bold=False,ha="center",va="center",rot=0,italic=False):
    ax.text(x,y,s,ha=ha,va=va,color=color,fontsize=fs,fontweight="bold" if bold else "normal",
            style="italic" if italic else "normal",rotation=rot)

def arrow(ax,x1,y1,x2,y2,color=GRAY,lw=2.0,ls="-",style="-|>",alpha=1.0,ms=16):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=ms,
                                 color=color,lw=lw,linestyle=ls,alpha=alpha,shrinkA=2,shrinkB=2))

def badge(ax,x,y,r,s,fc,tc=WHITE,fs=10):
    ax.add_patch(Circle((x,y),r,fc=fc,ec="none",zorder=6))
    ax.text(x,y,s,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold",zorder=7)

def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=180,bbox_inches="tight",facecolor=fig.get_facecolor(),pad_inches=0.12)
    plt.close(fig); print("  saved:",name)

def title(ax,s,sub=None,y=97):
    txt(ax,50,y,s,color=NAVY,fs=13,bold=True)
    if sub: txt(ax,50,y-4.5,sub,color=GRAY,fs=9,italic=True)
print("== Уроки 13–16 + финалы ==")

# 13.1 MITRE ATT&CK: тактики в 3 ряда по 4 (читабельно)
fig,ax=newfig(9,5.8)
tactics=[("Initial Access",BLUE),("Execution",SKY),("Persistence",CYAN),("Privilege Escalation",TEAL),
         ("Defense Evasion",GREEN),("Credential Access",AMBER),("Discovery",ORANGE),("Lateral Movement",RED),
         ("Collection",PINK),("Exfiltration",PURPLE),("Command & Control",GRAY),("Impact",NAVY)]
cols=4; cw=23.0; gapx=1.8; gapy=2.0
x0=2.5; ytop=92
for i,(t,accent) in enumerate(tactics):
    r_=i//cols; c_=i%cols
    x=x0+c_*(cw+gapx); y=ytop-14-r_*(14+gapy)
    box(ax,x,y,cw,14,WHITE,ec=accent,lw=2,r=0.06)
    box(ax,x,y+10,cw,4,accent,r=0)
    txt(ax,x+cw/2,y+5.5,t,color=NAVY,fs=7.4,bold=True)
    for j in range(2):
        ax.add_patch(Circle((x+cw/2-2.5+j*5,y+2.5),0.8,fc=accent,alpha=0.65))
txt(ax,50,9,"Матрица ATT&CK: 14 тактик → сотни техник (T-коды). Твоя задача — покрыть детектом как можно больше.",color=GRAY,fs=8.5,italic=True)
txt(ax,50,3,"Старт защиты: логирование + детект по T-кодам, которых ты ещё не покрыл.",color=BLUE,fs=8,bold=True)
title(ax,"MITRE ATT&CK — карта того, как атакуют реально",y=99)
save(fig,"mitre.png")

# 14.1 Bug bounty lifecycle
fig,ax=newfig(9.5,4.2)
steps=[("1. Scope","что можно\nтестировать",BLUE),("2. Recon","собираешь\nассеты",SKY),
       ("3. Hunting","ищешь баги",RED),("4. Report","пишешь отчёт",TEAL),
       ("5. Triage","платформа\nпроверяет",AMBER),("6. Payout","оплата $",GREEN)]
x=1.5; cw=15.2
for i,(t,s,accent) in enumerate(steps):
    box(ax,x,38,cw,36,WHITE,ec=accent,lw=2,r=0.05)
    box(ax,x,66,cw,8,accent,r=0.05)
    txt(ax,x+cw/2,70,t,color=WHITE,fs=7.4,bold=True)
    txt(ax,x+cw/2,52,s,color=INK,fs=7)
    if i<5: arrow(ax,x+cw+0.15,56,x+cw+0.95,56,color=GRAY,lw=1.8,ms=11)
    x+=cw+1.15
txt(ax,50,24,"Дисциплина scope = репутация. Скан чужого без разрешения = бан и ст. 272–274 УК РФ.",color=AMBER,fs=8.5,bold=True)
title(ax,"Жизненный цикл баунти-охоты",y=99)
save(fig,"bounty_flow.png")

# 15.1 DevSecOps: конвейер-лента
fig,ax=newfig(9.5,4.2)
stages=[("Plan",BLUE),("Code",SKY),("Build",TEAL),("Test",GREEN),("Release",AMBER),("Deploy",ORANGE),("Monitor",RED),("Ops",PURPLE)]
x=1.0; cw=11.4
for i,(name,accent) in enumerate(stages):
    box(ax,x,40,cw,26,WHITE,ec=accent,lw=2,r=0.06)
    box(ax,x,58,cw,8,accent,r=0.06)
    txt(ax,x+cw/2,62,name,color=WHITE,fs=7.2,bold=True)
    if i<7: arrow(ax,x+cw+0.05,53,x+cw+1.0,53,color=GRAY,lw=1.8,ms=11)
    x+=cw+1.15
checks=[("SAST","sast",PALEBLUE,BLUE),("SCA","sca",PALETEAL,TEAL),("secret-scan","secret\nscan",PALEBLUE,BLUE),
        ("DAST","dast",PALETEAL,TEAL),("IaC","IaC\nscan",PALEBLUE,BLUE),("runtime","runtime\nзащита",PALETEAL,TEAL),
        ("logs","логи +\nSIEM",PALEBLUE,BLUE),("alerts","алерты\non-call",PALETEAL,TEAL)]
x=1.0; cw=11.4
for i,(lab,k,pale,accent) in enumerate(checks):
    box(ax,x,12,cw,16,pale,ec=accent,lw=1.2,r=0.06)
    txt(ax,x+cw/2,20,lab,color=INK,fs=6.6)
    x+=cw+1.15
txt(ax,50,4,"Безопасность — не этап в конце, а часть конвейера: SAST · DAST · SCA · secret scanning",color=GRAY,fs=8.5,italic=True)
title(ax,"DevSecOps: безопасность в каждом .commit",y=99)
save(fig,"devsecops.png")

# 16.1 Карьерная развилка
fig,ax=newfig(9.5,6.4)
box(ax,40,80,20,13,NAVY,r=0.08)
txt(ax,50,86.5,"ТЫ ПОСЛЕ",color=WHITE,fs=8,bold=True)
txt(ax,50,82.5,"КУРСА",color=WHITE,fs=8,bold=True)
branches=[("Blue Team / SOC",BLUE,1.5,["аналитик L1 → L3","threat hunting","IR-команда"]),
          ("Offense / Pentest",RED,38.0,["пентестер","баунти-охотник","red team"]),
          ("AppSec / DevSecOps",TEAL,74.5,["secure-код ревью","CI/CD safety","cloud security"])]
bw=24.0
for name,accent,x,items in branches:
    box(ax,x,36,bw,30,WHITE,ec=accent,lw=2,r=0.05)
    box(ax,x,58,bw,8,accent,r=0.05)
    txt(ax,x+bw/2,62,name,color=WHITE,fs=7.8,bold=True)
    y=51
    for it in items:
        txt(ax,x+bw/2,y,"· "+it,color=INK,fs=7.6)
        y-=5.2
    arrow(ax,50,80.5,x+bw/2,66.5,color=LGRAY,lw=1.5,style="-|>",ms=12)
txt(ax,50,28,"Все три ветки растут из одного фундамента. Выбор — к 8–10 месяцу, когда уже что-то умеешь руками.",color=GRAY,fs=8.5,italic=True)
txt(ax,50,16,"Зарплаты и спрос (ориентир РФ 2026): SOC L1 80–150к · Pentest 120–250к · AppSec/DevSecOps 150–300к+",color=AMBER,fs=8,bold=True)
txt(ax,50,9,"Удалёнка = мировые ставки.",color=AMBER,fs=8,bold=True)
title(ax,"Куда расти после фундамента",y=99)
save(fig,"career.png")

# Сквозное: ритм недели
fig,ax=newfig(9.5,3.6)
days=["ПН","ВТ","СР","ЧТ","ПТ","СБ","ВС"]
x=2; cw=12.8
for i,d in enumerate(days):
    box(ax,x,42,cw,30,PALEBLUE if i<5 else PALEAMBER,ec=BLUE if i<5 else AMBER,lw=1.5,r=0.06)
    box(ax,x,64,cw,8,BLUE if i<5 else AMBER,r=0.06)
    txt(ax,x+cw/2,68,d,color=WHITE,fs=9,bold=True)
    txt(ax,x+cw/2,52,"теория 1ч\n+ практика 1ч" if i<5 else "лаборатория\n2–3ч",color=INK,fs=6.8)
    x+=cw+0.9
txt(ax,50,30,"Ритм недели: 5 дней × 2 часа + 1–2 часа на выходных = 8–12 ч/нед.",color=GRAY,fs=8.5,italic=True)
box(ax,2,10,96,12,CREAM,ec=AMBER,lw=1.2,r=0.05)
txt(ax,50,16,"Ежедневно 15 минут: слепая печать (keybr.com) + Anki-повторение вчерашнего",color=AMBER,fs=9,bold=True)
title(ax,"Как выглядит неделя ученика",y=99)
save(fig,"week_rhythm.png")

# Финал: портфолио
fig,ax=newfig(8.5,4.8)
items=[("GitHub","код инструментов\nwriteups",BLUE,"10+ репо"),
       ("CTF-профиль","TryHackMe/HTB\nранги",TEAL,"топ-5%"),
       ("Блог/статьи","habr, свой блог\nразборы",AMBER,"3+ статьи"),
       ("Сертификаты","eJPT/SEC+/OSCP",PURPLE,"1–2 к финалу")]
x=1.5; cw=22.5
for i,(t,desc,accent,num) in enumerate(items):
    box(ax,x,30,cw,44,WHITE,ec=accent,lw=2,r=0.05)
    box(ax,x,66,cw,8,accent,r=0.05)
    txt(ax,x+cw/2,70,t,color=WHITE,fs=8.4,bold=True)
    txt(ax,x+cw/2,52,desc,color=INK,fs=7.6)
    badge(ax,x+cw/2,39,4.6,num,accent,fs=6.2)
    x+=cw+1.7
txt(ax,50,20,"Портфолио = твоё настоящее резюме. Работодатель гуглит тебя до собеседования.",color=GRAY,fs=9,italic=True)
title(ax,"Четыре столпа портфолио",y=99)
save(fig,"portfolio.png")

print("часть 4 готова")
