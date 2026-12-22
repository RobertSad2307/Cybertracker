# -*- coding: utf-8 -*-
"""Иллюстрации v2. Часть 2: схемы для уроков 3–16. Запуск на хосте."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Polygon, Rectangle, Wedge, Arc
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

# ============================================================
# Урок 3: Программирование / Python
# ============================================================
print("== Уроки 3–6 ==")

# 3.1 Путь программиста: от кода к процессу
fig,ax=newfig(10,3.4)
steps=[("Исходный код\n.py","человек читает",BLUE,PALEBLUE),
       ("Компиляция /\nинтерпретация","перевод в байткод",TEAL,PALETEAL),
       ("Байткод /\nмашинные команды","CPU исполняет",AMBER,PALEAMBER),
       ("Процесс в памяти","ОС выделяет ресурсы",PURPLE,PALEPURPLE)]
x=2
for i,(t1,t2,accent,pale) in enumerate(steps):
    box(ax,x,35,20,40,pale,ec=accent,lw=2,r=0.05)
    txt(ax,x+10,62,t1,color=NAVY,fs=9,bold=True)
    txt(ax,x+10,45,t2,color=GRAY,fs=8,italic=True)
    if i<3: arrow(ax,x+20.3,55,x+22.4,55,color=GRAY,lw=2.2,ms=16)
    x+=22.7
txt(ax,50,15,"Python = интерпретируемый: код не компилируется заранее, а исполняется построчно интерпретатором.",color=GRAY,fs=8.5,italic=True)
save(fig,"py_flow.png")

# 3.2 Переменные и типы данных — визуальная полка
fig,ax=newfig(9,3.6)
shelf=[("int","42",BLUE),("float","3.14",TEAL),("str","'привет'",GREEN),("bool","True",AMBER),("list","[1, 2, 3]",PURPLE),("dict","{'a': 1}",PINK)]
x=2
for i,(name,val,accent) in enumerate(shelf):
    box(ax,x,40,14,32,WHITE,ec=accent,lw=2,r=0.06)
    box(ax,x,62,14,10,accent,r=0.06)
    txt(ax,x+7,67,name.upper(),color=WHITE,fs=9,bold=True)
    txt(ax,x+7,50,val,color=INK,fs=10)
    x+=16.2
txt(ax,50,20,"Каждая переменная — коробочка с ярлыком: тип определяет, что можно делать с содержимым.",color=GRAY,fs=8.5,italic=True)
save(fig,"py_types.png")

# 4.1 Симметрия vs асимметрия шифрования
fig,ax=newfig(9.5,4.8)
# Симметричное
box(ax,2,20,44,62,PALEBLUE,ec=BLUE,lw=2,r=0.05)
txt(ax,24,76,"Симметричное (AES)",color=BLUE,fs=11,bold=True)
box(ax,8,52,10,12,BLUE); txt(ax,13,58,"A",color=WHITE,fs=12,bold=True)
box(ax,36,52,10,12,BLUE); txt(ax,41,58,"A",color=WHITE,fs=12,bold=True)
txt(ax,24,58,"K",color=INK,fs=16)
arrow(ax,19,58,35,58,color=BLUE,lw=2,style="<|-|>")
txt(ax,24,38,"один ключ для шифрования\nи расшифрования · быстрый",color=GRAY,fs=8.5)
txt(ax,24,26,"проблема: как безопасно\nпередать ключ?",color=AMBER,fs=8.5,bold=True)
# Асимметричное
box(ax,54,20,44,62,PALETEAL,ec=TEAL,lw=2,r=0.05)
txt(ax,76,76,"Асимметричное (RSA/ECC)",color=TEAL,fs=11,bold=True)
box(ax,60,52,10,12,TEAL); txt(ax,65,58,"open",color=WHITE,fs=13)
box(ax,88,52,10,12,PURPLE); txt(ax,93,58,"lock",color=WHITE,fs=13)
arrow(ax,71,61,88,61,color=TEAL,lw=2,style="-|>")
arrow(ax,88,55,71,55,color=PURPLE,lw=2,style="-|>")
txt(ax,76,38,"открытый ключ → зашифровать\nзакрытый ключ → расшифровать",color=GRAY,fs=8.5)
txt(ax,76,26,"медленнее, но ключи не передаются\nв открытую · Основа TLS, SSH, подписей",color=GREEN,fs=8.5,bold=True)
save(fig,"crypto_sym.png")

# 4.2 Хэширование паролей: открытый текст -> hash
fig,ax=newfig(9.5,3.2)
rows=[("Пароль","hunter2","plain","БД утекла — все пароли прочитаны",PALERED,RED),
      ("MD5","hunter2","5d41402abc4b2a76","! устарел: быстрый, бьётся за секунды",PALEAMBER,AMBER),
      ("bcrypt/argon2","hunter2","$2b$12$Xk9mF…","+ медленно + соль: брутфорс нерентабелен",PALEGREEN,GREEN)]
y=76
for label,pw,hashval,note,pale,accent in rows:
    box(ax,2,y,20,12,pale,ec=accent,lw=1.5)
    txt(ax,12,y+6,label,color=NAVY,fs=9,bold=True)
    arrow(ax,22.5,y+6,27,y+6,color=GRAY,lw=1.8,ms=12)
    txt(ax,38,y+6,pw if label=="Пароль" else "•••••••",color=GRAY,fs=9,ha="center")
    arrow(ax,50,y+6,54,y+6,color=GRAY,lw=1.8,ms=12)
    txt(ax,72,y+6,hashval,color=INK,fs=8.5,ha="center")
    txt(ax,99,y+6,note,color=accent,fs=8,ha="right")
    y-=24
title(ax,"Хэширование паролей: здесь медленнее = безопаснее","Обратная операция невозможна — поэтому база хэшей «не читается» при утечке",y=98)
save(fig,"hash_passwords.png")

# 5.1 Архитектура лабораторной сети
fig,ax=newfig(9.5,4.6)
# Host-only network cloud
box(ax,25,8,50,58,PALEBLUE,ec=BLUE,lw=2,r=0.06,alpha=0.4)
txt(ax,50,62,"Изолированная сеть хоста (Host-Only / NAT)",color=BLUE,fs=9.5,bold=True)
# Attacker VM
box(ax,30,20,16,26,PALERED,ec=RED,lw=2,r=0.06)
txt(ax,38,42,"KALI",color=INK,fs=16)
txt(ax,38,34,"Kali Linux",color=NAVY,fs=8.5,bold=True)
txt(ax,38,27,"атакующая ВМ\nnmap · Burp · sqlmap",color=GRAY,fs=7)
# Server VM
box(ax,54,20,16,26,PALETEAL,ec=TEAL,lw=2,r=0.06)
txt(ax,62,42,"SRV",color=INK,fs=16)
txt(ax,62,34,"Ubuntu Server",color=NAVY,fs=8.5,bold=True)
txt(ax,62,27,"сервисы: SSH, HTTP,\nMySQL — цель атак",color=GRAY,fs=7)
# Victim VM
box(ax,42,4,16,14,PALEAMBER,ec=AMBER,lw=2,r=0.06)
txt(ax,50,14,"WIN",color=INK,fs=12)
txt(ax,50,7.5,"Windows «жертва»\n(Metasploitable)",color=NAVY,fs=7.5,bold=True)
# arrows between
arrow(ax,46.5,33,53.5,33,color=RED,lw=2,style="-|>")
txt(ax,50,36,"атаки",color=RED,fs=7.5,bold=True)
arrow(ax,38,19.5,48,10,color=RED,lw=1.5,ls="--",style="-|>")
arrow(ax,62,19.5,54,10,color=RED,lw=1.5,ls="--",style="-|>")
# Monitor outside
box(ax,80,20,18,26,PALEGREEN,ec=GREEN,lw=2,r=0.06)
txt(ax,89,40,"SOC",color=INK,fs=14)
txt(ax,89,31,"Wazuh/SIEM",color=NAVY,fs=8,bold=True)
txt(ax,89,24,"ловит то, что\nты делаешь",color=GRAY,fs=7)
arrow(ax,70.5,33,79.5,33,color=GREEN,lw=1.5,ls="--",style="-|>")
title(ax,"Твоя лаборатория — полигон, где можно ломать всё легально","Атакующая ВМ бьёт по серверной и «жертве»; SIEM параллельно учит тебя видеть атаки защитными глазами",y=98)
save(fig,"lab.png")

print("часть 2 готова")