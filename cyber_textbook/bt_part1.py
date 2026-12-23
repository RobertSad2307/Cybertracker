# -*- coding: utf-8 -*-
"""Сборщик учебника — часть 1: настройка, стили, хелперы."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "chapters"))

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak, NextPageTemplate, HRFlowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

FDIR = "C:/Windows/Fonts"
pdfmetrics.registerFont(TTFont("Arial", FDIR + "/arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", FDIR + "/arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", FDIR + "/ariali.ttf"))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", FDIR + "/arialbi.ttf"))
pdfmetrics.registerFont(TTFont("Consolas", FDIR + "/consola.ttf"))
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-BoldItalic")
registerFontFamily("Consolas", normal="Consolas", bold="Consolas", italic="Consolas", boldItalic="Consolas")

NAVY=HexColor("#0F172A"); INK=HexColor("#1E293B")
BLUE=HexColor("#2563EB"); SKY=HexColor("#60A5FA"); PALEBLUE=HexColor("#DBEAFE")
TEAL=HexColor("#0D9488"); PALETEAL=HexColor("#CCFBF1")
AMBER=HexColor("#D97706"); PALEAMBER=HexColor("#FEF3C7")
RED=HexColor("#DC2626"); PALERED=HexColor("#FEE2E2")
GREEN=HexColor("#059669"); PALEGREEN=HexColor("#D1FAE5")
PURPLE=HexColor("#7C3AED"); PALEPURPLE=HexColor("#EDE9FE")
GRAY=HexColor("#64748B"); LGRAY=HexColor("#E2E8F0"); WHITE=white; CREAM=HexColor("#FFFBEB")
PAGEBG=HexColor("#F8FAFC")
ACCENTS={"blue":(BLUE,PALEBLUE),"teal":(TEAL,PALETEAL),"amber":(AMBER,PALEAMBER),
         "green":(GREEN,PALEGREEN),"purple":(PURPLE,PALEPURPLE),"red":(RED,PALERED)}

def S(**kw):
    return ParagraphStyle(**kw)

body=S(name="body",fontName="Arial",fontSize=9.5,leading=14,textColor=INK,alignment=TA_LEFT,spaceAfter=4)
bodyJ=S(name="bodyJ",parent=body,alignment=TA_JUSTIFY)
small=S(name="small",parent=body,fontSize=8,leading=11,textColor=GRAY)
cap=S(name="cap",parent=body,fontSize=8,leading=10.5,textColor=GRAY,alignment=TA_CENTER)
h1=S(name="h1",parent=body,fontName="Arial-Bold",fontSize=21,leading=26,textColor=NAVY,spaceBefore=4,spaceAfter=8)
h2=S(name="h2",parent=body,fontName="Arial-Bold",fontSize=14,leading=18,textColor=NAVY,spaceBefore=8,spaceAfter=5)
code=S(name="code",parent=body,fontName="Consolas",fontSize=8.3,leading=11.5,textColor=INK)

PW,PH=A4; LM=RM=17*mm; TM=22*mm; BM=17*mm; CW=PW-LM-RM
ACCENT=[BLUE]

def on_page(canvas,doc):
    canvas.saveState()
    canvas.setFillColor(PAGEBG)
    canvas.rect(0,PH-14*mm,PW,14*mm,fill=1,stroke=0)
    canvas.setStrokeColor(LGRAY); canvas.setLineWidth(0.5)
    canvas.line(LM,PH-14*mm,PW-RM,PH-14*mm)
    canvas.setFont("Arial",7.5); canvas.setFillColor(GRAY)
    canvas.drawString(LM,PH-9.5*mm,"Учебник кибербезопасности - от нуля до специалиста")
    canvas.drawRightString(PW-RM,PH-9.5*mm,"стр. %d"%canvas.getPageNumber())
    canvas.setStrokeColor(ACCENT[0]); canvas.setLineWidth(1.2)
    canvas.line(LM,12*mm,PW-RM,12*mm)
    canvas.restoreState()

def cover_page(canvas,doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0,0,PW,PH,fill=1,stroke=0)
    canvas.setFillColor(HexColor("#1E293B"))
    for yy in range(20,int(PH),28):
        for xx in range(20,int(PW),28):
            canvas.circle(xx,yy,1.1,fill=1,stroke=0)
    canvas.setFillColor(BLUE)
    canvas.rect(0,PH-6*mm,PW,6*mm,fill=1,stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0,0,PW,6*mm,fill=1,stroke=0)
    canvas.restoreState()

def esc(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def P(text,style=body):
    return Paragraph(text,style)

ASSETS=os.path.join(HERE,"assets")
def img(name,max_w=None,caption=None):
    els=[]
    path=os.path.join(ASSETS,name)
    if not os.path.exists(path):
        els.append(P("<i>[нет изображения: %s]</i>"%name,cap)); return els
    from PIL import Image as PILImage
    w0,h0=PILImage.open(path).size
    max_w=max_w or CW
    target_w=min(max_w,w0/(180.0/72.0))
    scale=target_w/w0
    f=Image(path,width=w0*scale,height=h0*scale); f.hAlign="CENTER"
    els.append(f)
    if caption:
        els.append(Spacer(1,2)); els.append(P(caption,cap))
    els.append(Spacer(1,6))
    return els

def code_block(text,accent=GRAY):
    t=Table([[Paragraph(esc(text).replace("\n","<br/>"),code)]],colWidths=[CW])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HexColor("#F1F5F9")),
        ("BOX",(0,0),(-1,-1),0.8,accent),("LEFTPADDING",(0,0),(-1,-1),8),
        ("RIGHTPADDING",(0,0),(-1,-1),8),("TOPPADDING",(0,0),(-1,-1),6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    return [t,Spacer(1,6)]

def callout(ctype,text,accent,pale):
    labels={"remember":("ЗАПОМНИ",accent,pale),"warn":("ОСТОРОЖНО",RED,PALERED),
            "practice":("ПРАКТИКА",GREEN,PALEGREEN),"example":("ПРИМЕР",PURPLE,PALEPURPLE)}
    lbl,ac,bg=labels.get(ctype,("ЗАПОМНИ",accent,pale))
    inner=Table([[Paragraph("<b>%s</b>"%lbl,S(name="cot",fontName="Arial-Bold",fontSize=8.5,leading=11,textColor=ac))],
                 [Paragraph(text,S(name="cob",fontName="Arial",fontSize=8.8,leading=12,textColor=INK))]],
                colWidths=[CW-8])
    inner.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),bg),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("LINEBEFORE",(0,0),(0,-1),3,ac)]))
    wrap=Table([[inner]],colWidths=[CW])
    wrap.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
        ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    return wrap

def quiz_table(quiz):
    rows=[[Paragraph("<b>Вопрос</b>",S(name="q1",fontName="Arial-Bold",fontSize=9,textColor=WHITE)),
           Paragraph("<b>Правильный ответ и разбор</b>",S(name="q2",fontName="Arial-Bold",fontSize=9,textColor=WHITE))]]
    for i,q in enumerate(quiz,1):
        if isinstance(q, dict):
            stmt, verdict, expl = q.get("statement",""), q.get("verdict",""), q.get("explanation","")
        elif isinstance(q, (list, tuple)) and len(q) >= 3:
            stmt, verdict, expl = q[0], q[1], q[2]
        elif isinstance(q, (list, tuple)) and len(q) == 2:
            stmt, verdict = q[0], q[1]; expl = ""
        elif isinstance(q, str):
            stmt, verdict, expl = q, "", ""
        else:
            stmt, verdict, expl = str(q), "", ""
        rows.append([Paragraph("<b>%d.</b> %s"%(i,esc(stmt)),S(name="qs",fontName="Arial",fontSize=8.8,leading=12)),
                     Paragraph("<b>Ответ:</b> %s<br/><i>%s</i>"%(esc(verdict),esc(expl)),S(name="qa",fontName="Arial",fontSize=8.5,leading=11.5,textColor=INK))])
    t=Table(rows,colWidths=[CW*0.42,CW*0.58])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("GRID",(0,0),(-1,-1),0.5,LGRAY),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[WHITE,HexColor("#F8FAFC")]),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    return t

def two_col_table(rows,pale,accent,widths=(0.30,0.70),fs=8.6):
    data=[]
    for r in rows:
        if isinstance(r, dict):
            k, v = r.get("key",""), r.get("val","")
        elif isinstance(r, (list, tuple)) and len(r) >= 2:
            k, v = r[0], r[1]
        elif isinstance(r, str):
            k, v = "", r
        else:
            k, v = "", str(r)
        data.append([Paragraph("<b>%s</b>"%esc(str(k)),S(name="k",fontName="Arial",fontSize=fs,leading=11.5,textColor=NAVY)),
                     Paragraph(esc(str(v)),S(name="v",fontName="Arial",fontSize=fs,leading=11.5,textColor=INK))])
    t=Table(data,colWidths=[CW*widths[0],CW*widths[1]])
    t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),
        ("GRID",(0,0),(-1,-1),0.5,LGRAY),
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[WHITE,pale]),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    return t

def h2banner(text,accent):
    t=Table([[Paragraph("<b>%s</b>"%text,S(name="hb",fontName="Arial-Bold",fontSize=13,leading=17,textColor=WHITE))]],colWidths=[CW])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),accent),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
    return [t,Spacer(1,6)]
