# -*- coding: utf-8 -*-
"""Схема главы учебника и загрузка данных из content_part*."""
import sys, os
PLAN = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "cyber_plan")
sys.path.insert(0, PLAN)
import content_part1 as P1
import content_part2 as P2
import content_part3 as P3

LESSONS = {}
for i, mod in enumerate([P1, P2, P3], start=1):
    for n in range(1, 7):
        attr = "LESSON_%d" % ((i-1)*6 + n)
        if hasattr(mod, attr):
            LESSONS[(i-1)*6 + n] = getattr(mod, attr)

SOFT_SKILLS = P3.SOFT_SKILLS
CHEAT_MASTER = P3.CHEAT_MASTER
GLOSSARY = P3.GLOSSARY

def lesson(n):
    return LESSONS[n]
