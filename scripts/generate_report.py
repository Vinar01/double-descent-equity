#!/usr/bin/env python3
"""Turn the checked Markdown source into a typeset, linked research PDF.

Requires ReportLab, Pillow and DejaVu fonts. First run render_equations.py
with the numerical Python environment. Export never invents report content.
"""
import argparse
import html
import json
import os
from pathlib import Path
import re
from xml.sax.saxutils import escape
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,
    PageBreak,KeepTogether,HRFlowable)

def find_fonts(explicit=None):
    candidates=[Path(explicit)] if explicit else []
    candidates += [Path('/usr/share/fonts/truetype/dejavu')]
    candidates += list((Path.home()/'Library/Python').glob('*/lib/python/site-packages/matplotlib/mpl-data/fonts/ttf'))
    try:
        import matplotlib
        candidates.append(Path(matplotlib.get_data_path())/'fonts/ttf')
    except ImportError:pass
    for p in candidates:
        if (p/'DejaVuSans.ttf').exists():return p
    raise RuntimeError('DejaVu fonts missing: supply --font-dir from your Matplotlib installation')

def build(source,output,font_dir=None):
    font=find_fonts(font_dir)
    for name,file in [('Body','DejaVuSerif.ttf'),('BodyBold','DejaVuSerif-Bold.ttf'),('BodyItalic','DejaVuSerif-Italic.ttf'),
                      ('Sans','DejaVuSans.ttf'),('SansBold','DejaVuSans-Bold.ttf'),('Mono','DejaVuSansMono.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(font/file)))
    pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBold')
    pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='SansBold',italic='Sans',boldItalic='SansBold')
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='ResearchBody',fontName='Body',fontSize=9.5,leading=14.5,spaceAfter=7,allowWidows=0,allowOrphans=0))
    styles.add(ParagraphStyle(name='ResearchH1',fontName='SansBold',fontSize=15,leading=20,spaceBefore=16,spaceAfter=9,keepWithNext=True,textColor=colors.HexColor('#234d75')))
    styles.add(ParagraphStyle(name='ResearchH2',fontName='SansBold',fontSize=11,leading=15,spaceBefore=11,spaceAfter=6,keepWithNext=True))
    styles.add(ParagraphStyle(name='ResearchH3',fontName='SansBold',fontSize=10,leading=14,spaceBefore=8,spaceAfter=5,keepWithNext=True))
    styles.add(ParagraphStyle(name='ResearchCaption',fontName='Sans',fontSize=8,leading=11,spaceAfter=10,textColor=colors.HexColor('#47515b')))
    styles.add(ParagraphStyle(name='ResearchTable',fontName='Sans',fontSize=7.1,leading=9.5,spaceAfter=0))
    styles.add(ParagraphStyle(name='ResearchCode',fontName='Mono',fontSize=7,leading=10,spaceAfter=7,backColor=colors.HexColor('#f3f5f6')))
    eq=json.loads(Path('artifacts/report_math/manifest.json').read_text())
    def inline(text):
        # Escape content before introducing ReportLab's limited rich-text tags.
        text=text.replace('\u2011','-').replace('\u2013','-').replace('\u2014',' - ')
        placeholders={}
        def math_repl(m):
            key=f'ZZMATH{len(placeholders)}ZZ'
            item=eq[' '.join(m.group(1).strip().split())];path=item['path'];w,h=PILImage.open(path).size
            scale=9.5/16*72/200
            height=h*scale;width=w*scale;depth=item['depth_pixels']*scale
            placeholders[key]=f'<img src="{escape(path)}" width="{width:.2f}" height="{height:.2f}" valign="{-depth:.2f}"/>'
            return key
        text=re.sub(r'(?<!\$)\$([^$\n]+)\$(?!\$)',math_repl,text)
        text=escape(text)
        text=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:f'<link href="{m.group(2)}" color="#234d75">{m.group(1)}</link>',text)
        text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',text)
        text=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',text)
        text=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',text)
        text=re.sub(r'`([^`]+)`',r'<font name="Mono" size="8">\1</font>',text)
        for k,v in placeholders.items():text=text.replace(k,v)
        return text
    lines=source.read_text().splitlines();story=[];i=0;W=468
    # A deliberate cover keeps the long title readable and the status visible.
    story += [Spacer(1,54),Paragraph('INDEPENDENT RESEARCH STUDY',styles['ResearchCaption']),Spacer(1,20),
        Paragraph('Double Descent and Benign Overfitting in Equity Return Prediction',ParagraphStyle('CoverTitle',fontName='SansBold',fontSize=27,leading=35,textColor=colors.HexColor('#234d75'))),
        Spacer(1,18),Paragraph('When does model complexity create genuine predictive value?',ParagraphStyle('CoverSub',fontName='Body',fontSize=16,leading=23)),Spacer(1,35),
        HRFlowable(width='100%',thickness=1,color=colors.HexColor('#247f75')),Spacer(1,18),
        Paragraph('18 November 2026 · Reproducible computational learning theory and aggregate market-timing experiments',styles['ResearchBody']),
        Paragraph('<b>Status:</b> Independently executed synthetic experiments and a reduced historical methodological reproduction. Full Paper C review and full paper-scale Monte Carlo replication remain incomplete.',styles['ResearchBody']),
        Paragraph('Original evidence, numerical derivations and explicit uncertainty. No stock-level alpha claim.',styles['ResearchCaption']),PageBreak()]
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line.startswith('# '):i+=1;continue
        if line=='$$':
            start=i+1;i+=1
            while i<len(lines) and lines[i].strip()!='$$':i+=1
            expression=' '.join('\n'.join(lines[start:i]).strip().split());path=eq[expression]['path']
            w,h=PILImage.open(path).size;scale=min(W/w,12/16*72/200)
            story.extend([Spacer(1,4),Image(path,width=w*scale,height=h*scale),Spacer(1,9)]);i+=1;continue
        if line.startswith('$$') and line.endswith('$$'):
            expression=' '.join(line[2:-2].strip().split());path=eq[expression]['path'];w,h=PILImage.open(path).size;scale=min(W/w,12/16*72/200)
            story.extend([Image(path,width=w*scale,height=h*scale),Spacer(1,9)]);i+=1;continue
        m=re.match(r'!\[([^\]]*)\]\(([^)]+)\)',line)
        if m:
            path=(source.parent/m.group(2)).resolve()
            if not path.exists():raise FileNotFoundError(path)
            w,h=PILImage.open(path).size;scale=min(W/w,335/h)
            story.extend([Spacer(1,8),Image(str(path),width=w*scale,height=h*scale),Paragraph(inline(m.group(1)),styles['ResearchCaption'])]);i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                row=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',x) for x in row):rows.append(row)
                i+=1
            cols=max(map(len,rows));cells=[[Paragraph(inline(x),styles['ResearchTable']) for x in row]+['']*(cols-len(row)) for row in rows]
            table=Table(cells,colWidths=[W/cols]*cols,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eff3')),('VALIGN',(0,0),(-1,-1),'TOP'),
                ('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#234d75')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#d9e0e5')),
                ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
            story.extend([table,Spacer(1,12)]);continue
        if line.startswith('```'):
            i+=1;code=[]
            while i<len(lines) and not lines[i].strip().startswith('```'):code.append(lines[i]);i+=1
            for l in code:story.append(Paragraph(escape(l).replace(' ','&nbsp;'),styles['ResearchCode']))
            i+=1;continue
        if line.startswith('## '):story.append(Paragraph(inline(line[3:]),styles['ResearchH1']));i+=1;continue
        if line.startswith('### '):story.append(Paragraph(inline(line[4:]),styles['ResearchH2']));i+=1;continue
        if line.startswith('#### '):story.append(Paragraph(inline(line[5:]),styles['ResearchH3']));i+=1;continue
        if line.startswith('- '):story.append(Paragraph('• '+inline(line[2:]),styles['ResearchBody']));i+=1;continue
        paragraph=[line];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||!\[|\$\$|```|- )',lines[i].strip()):
            paragraph.append(lines[i].strip());i+=1
        story.append(Paragraph(inline(' '.join(paragraph)),styles['ResearchBody']))
    def footer(canvas,doc):
        canvas.saveState();canvas.setStrokeColor(colors.HexColor('#d9e0e5'));canvas.line(54,42,558,42)
        canvas.setFont('Sans',7);canvas.setFillColor(colors.HexColor('#67717b'))
        canvas.drawString(54,29,'DOUBLE DESCENT EQUITY  /  INDEPENDENT COMPUTATIONAL STUDY')
        canvas.drawRightString(558,29,str(doc.page));canvas.restoreState()
    output.parent.mkdir(parents=True,exist_ok=True)
    doc=SimpleDocTemplate(str(output),pagesize=(612,792),rightMargin=72,leftMargin=72,topMargin=55,bottomMargin=58,
        title='Double Descent and Benign Overfitting in Equity Return Prediction',author='Double Descent Equity project contributors')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(output)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',default='reports/research_report.md');p.add_argument('--output',default='output/pdf/research_report.pdf');p.add_argument('--font-dir');a=p.parse_args();build(Path(a.source),Path(a.output),a.font_dir)
