#!/usr/bin/env python3
"""Rebuild the DL past-quiz PDFs and Markdown from the sanitized question bank.

Dependencies: reportlab, matplotlib, pillow, pypdf.
Run from any directory: python scripts/build_dl_quiz_pdfs.py
No browser, login, network access, or original review HTML is required.
"""
import csv
import hashlib
import html
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
from matplotlib import font_manager, mathtext
from PIL import Image as PILImage
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, KeepTogether, CondPageBreak, Preformatted,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '05_Exam_Prep/Past_Assessments'
TMP = ROOT / 'tmp/pdfs/dl_quiz_build'
TMP.mkdir(parents=True, exist_ok=True)
DATA = json.loads((OUT/'quiz_bank.json').read_text())
NAVY = colors.HexColor('#16324f')
TEAL = colors.HexColor('#087b70')
INK = colors.HexColor('#243447')
MUTED = colors.HexColor('#536577')
RULE = colors.HexColor('#dce4ec')
PAGE_W, PAGE_H = A4
BODY_W = PAGE_W - 92

for name, weight in [('Study','normal'), ('StudyBold','bold')]:
    prop=font_manager.FontProperties(family='DejaVu Sans',weight=weight)
    pdfmetrics.registerFont(TTFont(name,font_manager.findfont(prop)))
pdfmetrics.registerFontFamily('Study',normal='Study',bold='StudyBold',italic='Study',boldItalic='StudyBold')
pdfmetrics.registerFont(TTFont('StudyMono',font_manager.findfont(font_manager.FontProperties(family='DejaVu Sans Mono'))))

S={
 'title':ParagraphStyle('title',fontName='StudyBold',fontSize=22,leading=28,textColor=NAVY,spaceAfter=12),
 'subtitle':ParagraphStyle('subtitle',fontName='Study',fontSize=10.5,leading=16,textColor=MUTED,spaceAfter=12),
 'body':ParagraphStyle('body',fontName='Study',fontSize=10,leading=15,textColor=INK,spaceAfter=7),
 'small':ParagraphStyle('small',fontName='Study',fontSize=8,leading=12,textColor=MUTED,spaceAfter=7),
 'question':ParagraphStyle('question',fontName='StudyBold',fontSize=12,leading=17,textColor=NAVY,spaceBefore=15,spaceAfter=10,keepWithNext=True),
 'label':ParagraphStyle('label',fontName='StudyBold',fontSize=9,leading=13,textColor=TEAL,spaceBefore=8,spaceAfter=5,keepWithNext=True),
 'option':ParagraphStyle('option',fontName='Study',fontSize=9.2,leading=13.7,textColor=INK,spaceAfter=3,leftIndent=18,firstLineIndent=-18),
 'correct':ParagraphStyle('correct',fontName='StudyBold',fontSize=9.2,leading=13.7,textColor=TEAL,spaceAfter=3,leftIndent=18,firstLineIndent=-18),
 'explanation':ParagraphStyle('explanation',fontName='Study',fontSize=8.9,leading=13.4,textColor=INK,spaceAfter=7),
 'note':ParagraphStyle('note',fontName='Study',fontSize=8.5,leading=13,textColor=colors.HexColor('#67451d'),spaceAfter=8,borderColor=colors.HexColor('#e4cea7'),borderWidth=.6,borderPadding=8,backColor=colors.HexColor('#fff8eb')),
 'cell':ParagraphStyle('cell',fontName='Study',fontSize=8.3,leading=12,textColor=INK),
 'code':ParagraphStyle('code',fontName='StudyMono',fontSize=8.5,leading=12,textColor=INK,spaceBefore=5,spaceAfter=12,leftIndent=8),
}

def clean(t):
    for a,b in {'\u2011':'-','\u2013':'-','\u2014':' - ','\u2212':'-','\u200b':'','\u2018':"'",'\u2019':"'",'\u201c':'"','\u201d':'"'}.items():t=t.replace(a,b)
    return t

def formula(tex):
    tex=tex.replace('\\text{','\\mathrm{').replace('\\boldsymbol{','\\mathbf{')
    digest=hashlib.sha256(tex.encode()).hexdigest()[:20]
    path=TMP/(digest+'.png')
    if not path.exists():
        mathtext.math_to_image('$'+tex+'$',str(path),dpi=220,prop=font_manager.FontProperties(size=10),color='#243447')
    with PILImage.open(path) as im:w,h=im.size
    w*=72/220;h*=72/220
    scale=min(1,(BODY_W-22)/w)
    return f'<img src="{path}" width="{w*scale:.2f}" height="{h*scale:.2f}" valign="middle"/>'

def markup(text):
    text=clean(text)
    parts=re.split(r'(\$[^$]+\$)',text)
    out=[]
    for p in parts:
        if p.startswith('$') and p.endswith('$'):
            out.append(formula(p[1:-1]))
        else:out.append(html.escape(p).replace('\n','<br/>'))
    return ''.join(out)

def para(text,style='body'):
    return Paragraph(markup(text),S[style])

def block_flows(blocks,style='body'):
    out=[]
    for b in blocks:
        if b['type']=='text':out.append(para(b['text'],style))
        elif b['type']=='code':out.append(Preformatted(b['text'],S['code']))
        elif b['type']=='image':
            path=OUT/b['path']
            with PILImage.open(path) as im:w,h=im.size
            scale=min(BODY_W/w,230/h,1)
            out.extend([Image(str(path),width=w*scale,height=h*scale,hAlign='CENTER'),Spacer(1,9)])
        elif b['type']=='table':
            rows=b['rows'];cols=max(map(len,rows))
            # Empty columns in the source are visual spacers, not data.
            keep=[i for i in range(cols) if any(i<len(r) and r[i].strip() for r in rows)]
            cells=[[para(r[i] if i<len(r) else '', 'cell') for i in keep] for r in rows]
            tab=Table(cells,colWidths=[BODY_W/len(keep)]*len(keep),hAlign='LEFT',repeatRows=1)
            tab.setStyle(TableStyle([
                ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf3f7')),
                ('VALIGN',(0,0),(-1,-1),'TOP'),
                ('LINEBELOW',(0,0),(-1,0),.7,RULE),
                ('LINEBELOW',(0,1),(-1,-1),.3,RULE),
                ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
                ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),
            ]))
            out.extend([tab,Spacer(1,9)])
        else:raise ValueError(b)
    return out

def footer(canvas,doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE);canvas.setLineWidth(.6)
    canvas.line(46,PAGE_H-34,PAGE_W-46,PAGE_H-34)
    canvas.setFont('StudyBold',7.4);canvas.setFillColor(NAVY)
    canvas.drawString(46,PAGE_H-25,'DEEP LEARNING  /  PAST QUIZ ARCHIVE')
    canvas.setFont('Study',7.2);canvas.setFillColor(MUTED)
    canvas.drawString(46,27,'Newton School of Technology | Questions, official keys and study notes')
    canvas.drawRightString(PAGE_W-46,27,f'{doc.page}')
    canvas.restoreState()

class StudyDoc(SimpleDocTemplate):
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and f.style.name=='question':
            title=f.getPlainText();tag='q'+str(self.seq.nextf('question'))
            self.canv.bookmarkPage(tag)
            self.canv.addOutlineEntry(title,tag,level=0)

def key_table(paper):
    qs=paper['questions'];cols=5
    cells=[]
    for start in range(0,len(qs),cols):
        row=[]
        for q in qs[start:start+cols]:
            flag=' *' if 'editorial_note' in q else ''
            row.append(para(f"Q{q['number']:02d}  {q['official_answer']}{flag}",'cell'))
        cells.append(row+['']*(cols-len(row)))
    t=Table(cells,colWidths=[BODY_W/cols]*cols)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#f0f5f8')),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,-1),.4,colors.white)]))
    return t

def question_flows(q):
    title=f"Question {q['number']} | {q['topic']}"
    out=[Paragraph(html.escape(title),S['question']),para(f"{q['xp']} raw XP | Official answer: {q['official_answer']}",'small')]
    out+=block_flows(q['question'])
    for i,op in enumerate(q['options']):
        letter=chr(65+i)
        correct=letter==q['official_answer']
        out.append(para(f"{letter}. {op}"+('  [OFFICIAL KEY]' if correct else ''),'correct' if correct else 'option'))
    out.append(para('Explanation','label'))
    if q['source_explanation']:out+=block_flows(q['source_explanation'],'explanation')
    elif not q.get('worked_supplement'):out.append(para('No explanation was provided in the source review.','explanation'))
    if q.get('worked_supplement'):out.append(para(q['worked_supplement'],'explanation'))
    if q.get('editorial_note'):out.append(para('Study note: '+q['editorial_note'],'note'))
    return out

def build_pdf(p):
    story=[para(p['title'],'title'),para('Complete questions, all options, official answers and worked explanations','subtitle')]
    story.append(para(f"Test date: {p['date']}\nQuestions: {p['question_count']} | Raw question XP total: {p['raw_total_xp']}\nArchived: {DATA['retrieved']}",'body'))
    story.append(Paragraph(f'<link href="{html.escape(p["source_url"],quote=True)}" color="#087b70">Open original Newton School assessment</link>',S['small']))
    if p['key']=='contest2':
        story.append(para('Archive scope: this request-created revision entry exposes one question. The course card says 22 November 2026 and 2 XP; the detail page says 27 November 2026 and the question shows 1 raw XP. This file records the exposed content only.','note'))
    story.append(para('Original question order and option order are retained. Correct choices are labeled OFFICIAL KEY. Study notes identify caveats and source contradictions; they are separate from the official key. Personal attempt scores are omitted.','small'))
    story.append(para('Quick answer key','label'));story.append(key_table(p))
    story.append(para('* A study note accompanies this question. In particular, do not treat a contradictory official key as a technically valid answer.','small'))
    story.append(PageBreak() if p['question_count'] > 1 else Spacer(1,12))
    for q in p['questions']:
        flows=question_flows(q)
        # Keep a question together when it fits; long questions may continue.
        heights=sum(f.wrap(BODY_W,PAGE_H)[1]+getattr(f,'spaceBefore',0)+getattr(f,'spaceAfter',0) for f in flows)
        if heights < PAGE_H-105:story.append(KeepTogether(flows))
        else:story.extend([CondPageBreak(130),*flows])
    dest=OUT/(p['filename']+'.pdf')
    doc=StudyDoc(str(dest),pagesize=A4,leftMargin=46,rightMargin=46,topMargin=49,bottomMargin=45,title=p['title'],author='DL Notes',subject='Past quiz questions, official keys, worked solutions and editorial caveats',pageCompression=1)
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(dest.name,len(PdfReader(dest).pages),'pages')
    return dest

def md_blocks(blocks):
    out=[]
    for b in blocks:
        if b['type']=='text':out.append(b['text'])
        elif b['type']=='code':out.append('```python\n'+b['text']+'\n```')
        elif b['type']=='image':out.append(f"![Original question diagram]({b['path']})")
        elif b['type']=='table':
            rows=b['rows'];n=max(map(len,rows))
            r=['| '+' | '.join(c.replace('|','\\|').replace('\n','<br>') for c in row+['']*(n-len(row)))+' |' for row in rows]
            out.append('\n'.join([r[0],'| '+' | '.join(['---']*n)+' |',*r[1:]]))
    return '\n\n'.join(out)

def build_md(p):
    out=[f"# {p['title']}",f"Test date: {p['date']}  \nQuestions: {p['question_count']} | Raw question XP total: {p['raw_total_xp']}  \nArchived: {DATA['retrieved']}",f"[Original assessment]({p['source_url']}) · [PDF]({p['filename']}.pdf)",'Question and option order are preserved. **Official answer** records the platform key. **Study note** gives a separate clarification or correction. Personal attempt scores are omitted.']
    if p['key']=='contest2':out.append('Only one question is exposed in this request-created revision entry. The course card says 22 November 2026 / 2 XP, while assessment detail says 27 November 2026 / 1 raw question XP.')
    out+=['## Quick answer key','| Question | Official answer | Topic |\n| --- | --- | --- |\n'+'\n'.join(f"| [Q{q['number']}](#question-{q['number']}) | {q['official_answer']} | {q['topic']} |" for q in p['questions'])]
    for q in p['questions']:
        out.extend([f"<a id=\"question-{q['number']}\"></a>\n\n## Question {q['number']}",f"**{q['topic']} · {q['xp']} raw XP**",md_blocks(q['question'])])
        out.append('\n\n'.join(f"**{chr(65+i)}.** {op}" for i,op in enumerate(q['options'])))
        out.append('**Official answer: '+q['official_answer']+'**')
        if q['source_explanation']:out.append('**Source explanation:**\n\n'+md_blocks(q['source_explanation']))
        if q.get('worked_supplement'):out.append('**Worked supplement:** '+q['worked_supplement'])
        if q.get('editorial_note'):out.append('> **Study note:** '+q['editorial_note'])
    (OUT/(p['filename']+'.md')).write_text('\n\n'.join(out)+'\n')

def main():
    pdfs=[]
    for p in DATA['papers']:
        assert [q['number'] for q in p['questions']]==list(range(1,p['question_count']+1))
        assert all(len(q['options'])==4 and q['official_answer'] in 'ABCD' for q in p['questions'])
        build_md(p);pdfs.append((p,build_pdf(p)))
    writer=PdfWriter()
    for p,path in pdfs:writer.append(str(path),outline_item=p['title'])
    writer.add_metadata({'/Title':'DL - All Past Quiz Questions and Solutions','/Author':'DL Notes'})
    with (OUT/'All_DL_Quiz_Solutions.pdf').open('wb') as f:writer.write(f)
    with (OUT/'Answer_Key.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['Paper','Question','Topic','Raw_XP','Official_Answer','Has_Study_Note'])
        for p in DATA['papers']:
            for q in p['questions']:w.writerow([p['title'],q['number'],q['topic'],q['xp'],q['official_answer'],bool(q.get('editorial_note'))])

if __name__=='__main__':main()
