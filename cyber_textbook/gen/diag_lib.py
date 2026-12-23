# -*- coding: utf-8 -*-
"""Общая библиотека для генерации иллюстраций учебника."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Polygon, Rectangle

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(OUT, exist_ok=True)

NAVY = "#0F172A"; DEEP = "#1E293B"; INK = "#1E293B"
BLUE = "#2563EB"; SKY = "#60A5FA"; PALEBLUE = "#DBEAFE"
TEAL = "#0D9488"; PALETEAL = "#CCFBF1"
CYAN = "#06B6D4"; PALECYAN = "#CFFAFE"
AMBER = "#D97706"; PALEAMBER = "#FEF3C7"
ORANGE = "#EA580C"; PALEORANGE = "#FFEDD5"
RED = "#DC2626"; PALERED = "#FEE2E2"
GREEN = "#059669"; PALEGREEN = "#D1FAE5"
PURPLE = "#7C3AED"; PALEPURPLE = "#EDE9FE"
PINK = "#DB2777"; PALEPINK = "#FCE7F3"
GRAY = "#64748B"; LGRAY = "#E2E8F0"; WHITE = "#FFFFFF"; CREAM = "#FFFBEB"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
import matplotlib.font_manager as _fm
if "Arial" in {f.name for f in _fm.fontManager.ttflist}:
    plt.rcParams["font.family"] = "Arial"


def newfig(w, h, bg=WHITE):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    return fig, ax


def box(ax, x, y, w, h, fc, ec="none", lw=1.5, r=0.03, alpha=1.0, ls="-"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                       fc=fc, ec=ec, lw=lw, alpha=alpha, linestyle=ls, mutation_aspect=1)
    ax.add_patch(p)
    return p


def txt(ax, x, y, s, color=INK, fs=10, bold=False, ha="center", va="center",
        rot=0, italic=False, zorder=5):
    ax.text(x, y, s, ha=ha, va=va, color=color, fontsize=fs,
            fontweight="bold" if bold else "normal",
            style="italic" if italic else "normal", rotation=rot, zorder=zorder)


def arrow(ax, x1, y1, x2, y2, color=GRAY, lw=2.0, ls="-", style="-|>",
          alpha=1.0, con=None, ms=16):
    kw = dict(arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
              linestyle=ls, alpha=alpha, shrinkA=2, shrinkB=2)
    if con:
        kw["connectionstyle"] = con
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), **kw))


def badge(ax, x, y, r, s, fc, tc=WHITE, fs=10):
    ax.add_patch(Circle((x, y), r, fc=fc, ec="none", zorder=6))
    ax.text(x, y, s, ha="center", va="center", color=tc, fontsize=fs,
            fontweight="bold", zorder=7)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=180, bbox_inches="tight",
                facecolor=fig.get_facecolor(), pad_inches=0.12)
    plt.close(fig)
    print("  saved:", name)


def title(ax, s, sub=None, y=97):
    txt(ax, 50, y, s, color=NAVY, fs=13, bold=True)
    if sub:
        txt(ax, 50, y - 4.2, sub, color=GRAY, fs=9, italic=True)