# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

# Palette
NAVY="#1B2A4A"; BLUE="#2E6FB7"; TEAL="#0E7C7B"; AMBER="#D9822B"; RED="#B5423A"
GREEN="#3E7C4F"; GRAY="#6B7280"; LGRAY="#E8EBF0"; PAPER="#FFFFFF"; LIGHTBLUE="#DCE9F7"

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.edgecolor":LGRAY})

def box(ax,x,y,w,h,text,fc,tc="white",fs=10,bold=False,r=0.02,ec="none"):
    p=FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",
                     fc=fc,ec=ec,lw=1.2,mutation_aspect=1)
    ax.add_patch(p)
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,
            fontweight="bold" if bold else "normal",wrap=True)
    return p

def arrow(ax,x1,y1,x2,y2,color=GRAY,style="-|>",lw=1.6,ls="-"):
    a=FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=14,
                      color=color,lw=lw,linestyle=ls,shrinkA=2,shrinkB=2)
    ax.add_patch(a)

def newfig(w,h):
    fig,ax=plt.subplots(figsize=(w,h))
    ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
    fig.patch.set_facecolor("white")
    return fig,ax

def save(fig,name):
    fig.savefig(os.path.join(OUT,name),dpi=170,bbox_inches="tight",
                facecolor="white",pad_inches=0.12)
    plt.close(fig)
    print("saved",name)

# ---------- 1. OSI model ----------
fig,ax=newfig(7.2,7.6)
layers=[("7–6  Прикладной","HTTP, DNS, SMTP, TLS","L7",BLUE),
        ("5  Сеансовый","Сессии, RPC, NetBIOS","",BLUE),
        ("4  Транспортный","TCP / UDP, порты, 3-way handshake","",TEAL),
        ("3  Сетевой","IP, маршрутизация, ICMP","",TEAL),
        ("2  Канальный","Ethernet, MAC, ARP, коммутаторы","",AMBER),
        ("1  Физический","Би-биты, кабели, радиосигнал","",AMBER)]
y=92
for i,(name,desc,_,c) in enumerate(layers):
    box(ax,4,y,60,11.5,f"{name}",c,bold=True,fs=10.5)
    ax.text(67,y+5.75,desc,ha="left",va="center",color=NAVY,fontsize=9.5)
    y-=13.5
# arrows both ways on left
arrow(ax,1.8,6,1.8,94,color=GRAY,lw=2)
arrow(ax,1.8,94,1.8,6,color=GRAY,lw=2)
ax.text(0.4,50,"Данные вниз /\nДанные наверх",rotation=90,ha="center",va="center",fontsize=8.5,color=GRAY)
ax.text(34,97.5,"Модель OSI: 7 уровней сетевой передачи данных",ha="center",fontsize=12,fontweight="bold",color=NAVY)
save(fig,"osi.png")

# ---------- 2. TCP/IP stack ----------
fig,ax=newfig(7.0,6.4)
stack=[("Прикладной  (HTTP, SSH, DNS)",BLUE),("Транспортный  (TCP, UDP)",TEAL),
       ("Межсетевой  (IP, ICMP)",AMBER),("Сетевого доступа  (Ethernet, Wi-Fi)",GREEN)]
y=80
for name,c in stack:
    box(ax,8,y,84,13,name,c,bold=True,fs=11)
    y-=17
ax.text(50,96,"Стек TCP/IP — 4 уровня (реальная основа интернета)",ha="center",fontsize=12,fontweight="bold",color=NAVY)
save(fig,"tcpip.png")

# ---------- 3. Packet flow ----------
fig,ax=newfig(8.6,4.6)
box(ax,2,58,20,18,"Отправитель\n(ваш ПК)",BLUE,bold=True)
box(ax,40,58,20,18,"Маршрутизатор\n(роутер)",AMBER,bold=True)
box(ax,78,58,20,18,"Сервер\n(получатель)",TEAL,bold=True)
arrow(ax,22,67,40,67,color=NAVY,lw=2)
arrow(ax,60,67,78,67,color=NAVY,lw=2)
# encapsulation below
labels=["Заголовок + данные","Заголовок IP + TCP/UDP","MAC-кадр на линке"]
xs=[2,40,78]
for x,l in zip(xs,labels):
    ax.text(x+10,52,l,ha="center",va="top",fontsize=8.5,color=GRAY)
ax.text(50,92,"Инкапсуляция: данные «упаковываются» на каждом уровне",ha="center",fontsize=12,fontweight="bold",color=NAVY)
# packet schematic
y0=14
parts=[("L2",AMBER),("L3",TEAL),("L4",BLUE),("Данные",GREEN)]
x=2
for name,c in parts:
    box(ax,x,y0,22,12,name,c,bold=True,fs=9.5)
    x+=24
ax.text(50,32,"Кадр на канальном уровне: [MAC][IP][TCP][Полезная нагрузка]",ha="center",fontsize=9,color=GRAY)
save(fig,"packet.png")

# ---------- 4. CIA triad ----------
fig,ax=newfig(7.4,5.6)
circ=[(30,62,"Конфиденциальность\nConfidentiality","Шифрование, права доступа, MFA",BLUE),
      (70,62,"Целостность\nIntegrity","Хэши, подписи, контроль версий",TEAL),
      (50,22,"Доступность\nAvailability","Резервные копии, DDoS-защита, мониторинг",AMBER)]
for cx,cy,t,d,c in circ:
    ax.add_patch(plt.Circle((cx,cy),15.5,fc=c,ec="white",lw=2,zorder=2))
    ax.text(cx,cy+2.5,t,ha="center",va="center",color="white",fontsize=9.5,fontweight="bold",zorder=3)
    ax.text(cx,cy-13.5,d,ha="center",va="center",color=NAVY,fontsize=8,zorder=3)
ax.text(50,95,"Триада CIA — базовая модель безопасности",ha="center",fontsize=12.5,fontweight="bold",color=NAVY)
ax.text(50,47.5,"Баланс трёх свойств =\nбезопасная система",ha="center",va="center",fontsize=9,color=GRAY)
save(fig,"cia.png")

# ---------- 5. Kill chain ----------
fig,ax=newfig(9.6,4.2)
stages=["Разведка","Оружие\nWeaponization","Доставка\nDelivery","Эксплуатация\nExploitation",
        "Установка\nInstallation","Командный\nканал C2","Действия\nна цели"]
cols=[BLUE,BLUE,TEAL,TEAL,AMBER,AMBER,RED]
x=1.5
w=12.6
for i,(s,c) in enumerate(zip(stages,cols)):
    box(ax,x,40,w,26,s,c,bold=True,fs=8.5)
    if i<len(stages)-1:
        arrow(ax,x+w+0.3,53,x+w+1.5,53,color=GRAY,lw=1.8)
    x+=w+1.8
ax.text(50,88,"Cyber Kill Chain — этапы атаки (по Lockheed Martin)",ha="center",fontsize=12,fontweight="bold",color=NAVY)
ax.text(50,22,"Задача защитника: разорвать цепочку на любом этапе,\nчем раньше — тем дешевле инцидент",ha="center",fontsize=9,color=GRAY)
save(fig,"killchain.png")

# ----

# ---------- 6. Network topology (home lab) ----------
fig,ax=newfig(8.8,5.4)
ax.add_patch(mpatches.Ellipse((50,90),26,14,fc=LGRAY,ec=GRAY,lw=1.2))
ax.text(50,90,"Интернет",ha="center",va="center",fontsize=10,color=NAVY,fontweight="bold")
box(ax,40,66,20,12,"Роутер /\nFirewall",AMBER,bold=True,fs=9.5)
arrow(ax,50,83,50,78,color=GRAY,lw=1.8)
box(ax,6,38,22,14,"Виктим-ВМ\n(Kali Linux)",RED,bold=True,fs=9.5)
box(ax,39,38,22,14,"Сервер-ВМ\n(Ubuntu + сервисы)",TEAL,bold=True,fs=9.5)
box(ax,72,38,22,14,"Виктим-ВМ\n(Win 10 + логи)",BLUE,bold=True,fs=9.5)
box(ax,6,10,88,14,"Изолированный виртуальный коммутатор (host-only / internal network)",LGRAY,tc=NAVY,fs=10)
arrow(ax,50,66,17,52,color=GRAY,lw=1.5)
arrow(ax,50,66,50,52,color=GRAY,lw=1.5)
arrow(ax,50,66,83,52,color=GRAY,lw=1.5)
for cx in (17,50,83):
    arrow(ax,cx,38,cx,24,color=GRAY,lw=1.3,ls="--")
ax.text(50,97,"Изолированная лаборатория: атака на свои ВМ",ha="center",fontsize=12,fontweight="bold",color=NAVY)
save(fig,"lab.png")

# ---------- 7. Auth flow ----------
fig,ax=newfig(8.6,5.0)
box(ax,4,60,26,16,"Пользователь\n(клиент)",BLUE,bold=True)
box(ax,37,60,26,16,"Сервер\n(ресурс)",TEAL,bold=True)
box(ax,70,60,26,16,"Каталог учёток\n(AD / БД)",AMBER,bold=True,fs=9.5)
arrow(ax,30,72,37,72,color=NAVY,lw=2)
ax.text(33.5,76.5,"1. логин+пароль\n   / токен / MFA",ha="center",fontsize=8,color=GRAY)
arrow(ax,63,72,70,72,color=NAVY,lw=2)
arrow(ax,70,64,63,64,color=NAVY,lw=2)
ax.text(66.5,57,"2. проверка учётных данных",ha="center",fontsize=8,color=GRAY)
box(ax,20,18,60,14,"Результат: АУТЕНТИФИКАЦИЯ (кто ты?) -> АВТОРИЗАЦИЯ (что можно?) -> СЕССИЯ",LGRAY,tc=NAVY,fs=9)
arrow(ax,50,60,50,32,color=GRAY,lw=1.5,ls="--")
ax.text(50,92,"Как работает доступ: аутентификация и авторизация",ha="center",fontsize=12,fontweight="bold",color=NAVY)
save(fig,"auth.png")

# ---------- 8. Learning roadmap ----------
fig,ax=newfig(9.2,5.8)
phases=[("Этап 0–1\nФундамент","ОС, сети, кодинг\n1–4 мес",BLUE),
        ("Этап 2\nИнфраструктура","Linux, Windows,\n virtualbox 4–6 мес",TEAL),
        ("Этап 3\nНаступление","Пентест, веб,\n реверс 7–10 мес",AMBER),
        ("Этап 4\nЗащита","SOC, Blue Team,\n DevSecOps 10–14 мес",GREEN),
        ("Этап 5\nПрофессия","Сертификации,\n портфолио, работа",RED)]
x=2
w=17.6
for i,(t,d,c) in enumerate(phases):
    box(ax,x,42,w,30,t+" \n"+d,c,bold=False,fs=8.5)
    if i<len(phases)-1:
        arrow(ax,x+w+0.2,57,x+w+1.0,57,color=GRAY,lw=1.8)
    x+=w+1.6
ax.text(50,90,"Дорожная карта: от нуля до специалиста (12–18 месяцев)",ha="center",fontsize=12.5,fontweight="bold",color=NAVY)
ax.text(50,26,"Параллельно на всём пути: слепая печать, английский,\n Git, чтение чужого кода, CTF-практика еженедельно",ha="center",fontsize=9,color=GRAY)
save(fig,"roadmap.png")

print("ALL DONE")
