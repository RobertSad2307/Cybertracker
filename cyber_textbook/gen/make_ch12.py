# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diag_lib import *
print("== Глава 12 ==")

fig, ax = newfig(9.5, 4.2)
models = [("SaaS","готовое приложение\n(Gmail, Salesforce)","провайдер: всё",BLUE),("PaaS","платформа\n(App Service, RDS)","ты: код+данные",TEAL),("IaaS","инфраструктура\n(EC2, VM, VPC)","ты: почти всё",AMBER),("On-prem","свой ЦОД","твоя ответственность",PURPLE)]
x = 2
for name, desc, resp, col in models:
    box(ax, x, 30, 21.5, 56, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+10.75, 74, name, color=col, fs=10, bold=True)
    txt(ax, x+10.75, 58, desc, color=INK, fs=7.6)
    txt(ax, x+10.75, 40, resp, color=GRAY, fs=7.4, italic=True)
    x += 24.3
txt(ax, 50, 10, "Shared responsibility: чем выше модель, тем меньше твоя зона, но она не нулевая.", color=GRAY, fs=8.8, italic=True)
title(ax, "Модели облака и разделение ответственности")
save(fig, "ch12_cloud.png")

fig, ax = newfig(9.5, 4.4)
box(ax, 4, 14, 92, 74, WHITE, ec=GRAY, lw=1.5, r=0.03)
txt(ax, 50, 82, "Хост (общее ядро Linux)", color=NAVY, fs=10, bold=True)
for i,(name, desc, col) in enumerate([("Container A","app + libs,\nread-only rootfs",BLUE),("Container B","app + libs,\ncap-drop ALL",TEAL),("Container C","app + libs,\nnon-root user",GREEN)]):
    x = 8 + i*30
    box(ax, x, 24, 26, 48, WHITE, ec=col, lw=2, r=0.05)
    txt(ax, x+13, 62, name, color=col, fs=9, bold=True)
    txt(ax, x+13, 44, desc, color=INK, fs=7.6)
    txt(ax, x+13, 30, "namespaces:\ncgroups:\nseccomp:", color=GRAY, fs=7)
box(ax, 8, 8, 84, 8, PALEBLUE, r=0.03)
txt(ax, 50, 12, "Kernel хоста: изоляция процессов, сети, файловых систем", color=BLUE, fs=8.6, bold=True)
txt(ax, 50, 3, "Ошибка в конфиге контейнера может дать выход на хост — контейнер не равен ВМ", color=GRAY, fs=8.5, italic=True)
title(ax, "Docker: контейнеры делят ядро хоста")
save(fig, "ch12_docker.png")

fig, ax = newfig(9.5, 4.2)
box(ax, 4, 52, 92, 34, WHITE, ec=PURPLE, lw=2, r=0.04)
txt(ax, 50, 78, "Control plane", color=PURPLE, fs=10, bold=True)
comps = [("API Server","единые ворота\nкластера",BLUE),("etcd","состояние\nкластера",TEAL),("Scheduler","куда ставить\nподы",AMBER)]
x = 8
for name, desc, col in comps:
    box(ax, x, 56, 26, 18, WHITE, ec=col, lw=1.8, r=0.05)
    txt(ax, x+13, 68, name, color=col, fs=8.6, bold=True)
    txt(ax, x+13, 60, desc, color=GRAY, fs=7.2)
    x += 31
box(ax, 4, 8, 92, 36, WHITE, ec=GREEN, lw=2, r=0.04)
txt(ax, 50, 36, "Ноды (workers)", color=GREEN, fs=10, bold=True)
for i,(name, desc) in enumerate([("kubelet","агент ноды,\nзапуск подов"),("runtime","containerd,\nDocker"),("Pods","приложения +\nsidecars")]):
    x = 10 + i*30
    box(ax, x, 12, 26, 18, WHITE, ec=TEAL, lw=1.8, r=0.05)
    txt(ax, x+13, 24, name, color=TEAL, fs=8.6, bold=True)
    txt(ax, x+13, 16, desc, color=GRAY, fs=7.2)
txt(ax, 50, 3, "Безопасность K8s: RBAC, сетевые политики, секреты, audit", color=GRAY, fs=8.6, italic=True)
title(ax, "Kubernetes: control plane и ноды")
save(fig, "ch12_k8s.png")

fig, ax = newfig(9.5, 4.0)
box(ax, 4, 34, 26, 40, WHITE, ec=BLUE, lw=2, r=0.05)
txt(ax, 17, 62, "Principal", color=BLUE, fs=9.5, bold=True)
txt(ax, 17, 48, "роль, юзер,\nсервис, политика", color=GRAY, fs=7.6)
box(ax, 37, 34, 26, 40, WHITE, ec=AMBER, lw=2, r=0.05)
txt(ax, 50, 62, "Action", color=AMBER, fs=9.5, bold=True)
txt(ax, 50, 48, "s3:GetObject,\niam:CreateUser", color=GRAY, fs=7.6)
box(ax, 70, 34, 26, 40, WHITE, ec=GREEN, lw=2, r=0.05)
txt(ax, 83, 62, "Resource", color=GREEN, fs=9.5, bold=True)
txt(ax, 83, 48, "bucket/obj,\ninstance, role", color=GRAY, fs=7.6)
arrow(ax, 30, 54, 37, 54, color=GRAY, lw=2)
arrow(ax, 63, 54, 70, 54, color=GRAY, lw=2)
txt(ax, 50, 14, "Политика = «кто может что над чем». Наименьшие привилегии: начинай с deny-all.", color=GRAY, fs=8.8, italic=True)
title(ax, "IAM: анатомия политики")
save(fig, "ch12_iam.png")
print("DONE 12")
