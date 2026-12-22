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

print("== Уроки 7–12 ==")

# 7.1 Путь HTTP-запроса
fig,ax=newfig(10.5,3.6)
chain=[("Браузер","ты нажимаешь\nEnter",BLUE,PALEBLUE),
       ("DNS","имя → IP",SKY,PALEBLUE),
       ("CDN/WAF","фильтрует\nмусор",AMBER,PALEAMBER),
       ("Веб-сервер","nginx/apache",TEAL,PALETEAL),
       ("Backend","твой код\n(logic)",GREEN,PALEGREEN),
       ("БД","SELECT …",PURPLE,PALEPURPLE)]
x=1.5
for i,(t1,t2,accent,pale) in enumerate(chain):
    box(ax,x,38,14.5,36,pale,ec=accent,lw=2,r=0.06)
    txt(ax,x+7.25,64,t1,color=NAVY,fs=8.5,bold=True)
    txt(ax,x+7.25,50,t2,color=GRAY,fs=7)
    if i<5: arrow(ax,x+14.7,56,x+16.4,56,color=GRAY,lw=1.8,ms=12)
    x+=16.7
# response arrow back
arrow(ax,92,32,8,32,color=GREEN,lw=1.8,ls="--",style="-|>")
txt(ax,50,27,"← ответ: HTML/JSON летит обратно тем же путём",color=GREEN,fs=8,italic=True)
txt(ax,50,12,"Где ломается безопасность? На КАЖДОМ звене. Атакующий входит в любой точке, где ты «доверяешь вводу».",color=AMBER,fs=8.5,bold=True)
title(ax,"Анатомия веб-запроса: 6 остановок от клика до базы данных")
save(fig,"web_request.png")

# 7.2 OWASP Top 10 колесо
fig,ax=newfig(7.5,7.0)
owasp=[("A01","Access Control",BLUE),("A02","Crypto Failures",TEAL),
       ("A03","Injection",RED),("A04","Insecure Design",PURPLE),
       ("A05","Misconfiguration",AMBER),("A06","Vulnerable Components",ORANGE),
       ("A07","Auth Failures",PINK),("A08","Integrity Failures",CYAN),
       ("A09","Logging Failures",GREEN),("A10","SSRF",SKY)]
cx,cy,R=50,50,40
for i,(code,name,accent) in enumerate(owasp):
    ang=math.radians(90 - i*36)
    x=cx+R*math.cos(ang); y=cy+R*math.sin(ang)*0.92
    box(ax,x-9,y-5.5,18,11,WHITE,ec=accent,lw=2,r=0.08)
    txt(ax,x,y+2.2,code,color=accent,fs=9,bold=True)
    txt(ax,x,y-2.6,name,color=INK,fs=6.3,bold=True)
txt(ax,cx,cy,"OWASP\nTop 10",color=NAVY,fs=14,bold=True)
txt(ax,cx,cy-9,"десерт уязвимостей\nвеба (2021)",color=GRAY,fs=8,italic=True)
save(fig,"owasp.png")

# 8.1 Методология пентеста (цикл)
fig,ax=newfig(8.6,7.4)
phases=[("Разведка",BLUE),("Сканирование",CYAN),("Enumeration",TEAL),
        ("Эксплуатация",RED),("Поддержание",AMBER),("Отчёт",GREEN)]
cx,cy,R=50,54,28
positions=[]
for i,(name,accent) in enumerate(phases):
    ang=math.radians(90 - i*60)
    x=cx+R*math.cos(ang); y=cy+R*math.sin(ang)*0.95
    positions.append((x,y))
    badge(ax,x,y,9.2,"",accent)
    # подпись фазы СНАРУЖИ круга, по радиалы
    ox=(x-cx)/R; oy=(y-cy)/R
    lx=cx+ox*(R+16.5); ly=cy+oy*(R+11.0)
    ha="center"
    if abs(ox)>0.9: ha="left" if ox>0 else "right"
    elif abs(oy)>0.9: ha="center"
    txt(ax,lx,ly,name,color=accent,fs=7.8,bold=True,ha=ha)
for i in range(6):
    x1,y1=positions[i]; x2,y2=positions[(i+1)%6]
    dx,dy=x2-x1,y2-y1
    dist=math.hypot(dx,dy); ux,uy=dx/dist,dy/dist
    arrow(ax,x1+ux*9.8,y1+uy*9.8,x2-ux*9.8,y2-uy*9.8,color=LGRAY,lw=1.8,ms=13)
txt(ax,cx,cy+3,"PTES/\nметодология",color=NAVY,fs=9,bold=True)
txt(ax,cx,cy-49,"После отчёта — цикл повторяется на следующем периметре",color=GRAY,fs=8,italic=True)
save(fig,"pentest_cycle.png")

# 9.1 Стек защиты defense-in-depth
fig,ax=newfig(8.5,5.0)
# Onion-like layers as arcs
layers=[("Пользователи","пароли · MFA · обучение",PALEBLUE,BLUE),
        ("Приложения","валидация · WAF · шифрование",PALETEAL,TEAL),
        ("Хосты","EDR · патчи · least privilege",PALEAMBER,AMBER),
        ("Сеть","файрволы · сегментация · IDS/IPS",PALERED,RED),
        ("Физика","СКУД · замки · сейфы",PALEPURPLE,PURPLE)]
y=84
for i,(name,desc,pale,accent) in enumerate(layers):
    w=90-i*14
    box(ax,(100-w)/2,y,w,10.5,pale,ec=accent,lw=1.8,r=0.05)
    txt(ax,50,y+5.25,f"{name} — {desc}",color=NAVY,fs=8.8)
    y-=14
txt(ax,50,8,"Многослойность: прорвался один слой — остальные держат.",color=GRAY,fs=9,italic=True)
title(ax,"Defense in Depth — эшелонированная защита","Ни один механизм не даёт 100%: цель — замедлить и усложнить атакующему",y=99)
save(fig,"defense_in_depth.png")

# 10.1 Cloud: shared responsibility
fig,ax=newfig(9,4.8)
models=[("On-premise","вся зона — твоя",BLUE,["сервера","сеть","ОС","приложение","данные"],5),
        ("IaaS","провайдер: железо",TEAL,["ОС","приложение","данные","доступы"],4),
        ("PaaS","провайдер: + рантайм",AMBER,["приложение","данные","доступы"],3),
        ("SaaS","провайдер: всё",GREEN,["данные","доступы"],2)]
x=1.5
for i,(name,sub,accent,rest,n) in enumerate(models):
    box(ax,x,20,22,52,WHITE,ec=accent,lw=2,r=0.05)
    box(ax,x,62,22,10,accent,r=0.05)
    txt(ax,x+11,67,name,color=WHITE,fs=10,bold=True)
    txt(ax,x+11,55,sub,color=accent,fs=8,bold=True)
    y=46
    for item in rest:
        box(ax,x+2,y-3.5,18,6.5,PALEBLUE if accent==BLUE else (PALETEAL if accent==TEAL else (PALEAMBER if accent==AMBER else PALEGREEN)),r=0.06)
        txt(ax,x+11,y,item,color=INK,fs=7)
        y-=8.5
    x+=24.6
txt(ax,50,12,"Разная доля ответственности: чем выше модель — тем меньше твоя зона, но данные и доступы ВСЕГДА твои.",color=GRAY,fs=8.5,italic=True)
title(ax,"Облачные модели: кто за что отвечает",y=98)
save(fig,"cloud_models.png")

# 11.1 Zero trust
fig,ax=newfig(8.5,8.0)
# perimeter model
box(ax,3,25,42,55,PALEBLUE,ec=BLUE,lw=1.5,ls="--",r=0.06)
txt(ax,24,88,"Периметр (legacy)",color=BLUE,fs=10,bold=True)
box(ax,10,58,10,12,GREEN); txt(ax,15,64,"OK",color=WHITE,fs=8.5,bold=True)
box(ax,28,58,10,12,GREEN); txt(ax,33,64,"OK",color=WHITE,fs=8.5,bold=True)
txt(ax,24,46,"«свой внутри = доверяем»",color=GRAY,fs=7.8,italic=True)
box(ax,8,30,32,11,PALERED,ec=RED,r=0.05)
txt(ax,24,37.5,"прорвался периметр\n→ всё открыто",color=RED,fs=7.3,bold=True)
# zero trust
box(ax,55,25,42,55,PALEGREEN,ec=GREEN,lw=1.5,ls="--",r=0.06)
txt(ax,76,88,"Zero Trust",color=GREEN,fs=10,bold=True)
pts=[(63,62),(76,64),(89,62),(63,48),(76,50),(89,48)]
for x,y in pts:
    box(ax,x-4.5,y-4,9,8,WHITE,ec=GREEN,lw=1.5,r=0.08)
    txt(ax,x,y,"",color=INK,fs=9)
txt(ax,76,40,"каждый запрос проверяется:\nкто? что просит?\nкакой контекст?",color=GRAY,fs=7.8,italic=True)
box(ax,58,30,36,7,PALEGREEN,ec=GREEN,r=0.05)
txt(ax,76,33.5,"никогда не доверяй — всегда проверяй",color=GREEN,fs=7.3,bold=True)
arrow(ax,45.5,50,54.5,50,color=GRAY,lw=2.5,style="-|>",ms=20)
title(ax,"Смена парадигмы: от периметра к Zero Trust",y=98)
save(fig,"zero_trust.png")

# 12.1 SOC процесс
fig,ax=newfig(9.5,4.0)
flow=[("Событие","лог/алерт",SKY,PALEBLUE),
      ("Triage","фильтрация\nTier 1",BLUE,PALEBLUE),
      ("Расследование","корреляция\nTier 2",TEAL,PALETEAL),
      ("Реагирование","изоляция\nblocking",AMBER,PALEAMBER),
      ("Lessons","rules update\nhardening",GREEN,PALEGREEN)]
x=1.5; cw=16.6; gap=2.6
for i,(t1,t2,accent,pale) in enumerate(flow):
    box(ax,x,40,cw,36,pale,ec=accent,lw=2,r=0.05)
    box(ax,x,68,cw,8,accent,r=0.05)
    txt(ax,x+cw/2,72,t1,color=WHITE,fs=8.2,bold=True)
    txt(ax,x+cw/2,55,t2,color=INK,fs=7.0)
    if i<4: arrow(ax,x+cw+0.3,58,x+cw+gap-0.3,58,color=GRAY,lw=2,ms=12)
    x+=cw+gap
# feedback loop
arrow(ax,96,34,4,34,color=GREEN,lw=1.5,ls="--",style="-|>")
txt(ax,50,28,"обучение: каждое правило рождается из разбора инцидента",color=GREEN,fs=8,italic=True)
txt(ax,50,12,"MTTD/MTTR — главные метрики SOC: скорость обнаружения и реакции.",color=GRAY,fs=8.5,italic=True)
title(ax,"Жизненный цикл алерта в SOC",y=99)
save(fig,"soc_flow.png")

print("часть 3 готова")