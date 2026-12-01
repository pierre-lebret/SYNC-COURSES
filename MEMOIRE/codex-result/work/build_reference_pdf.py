from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT
import re
ROOT=Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Italic','C:/Windows/Fonts/ariali.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-Bold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleA',fontName='Arial-Bold',fontSize=20,leading=25,textColor=HexColor('#263238'),spaceAfter=15))
styles.add(ParagraphStyle(name='SubA',fontName='Arial-Bold',fontSize=12,leading=16,textColor=HexColor('#4864C0'),spaceAfter=10))
styles.add(ParagraphStyle(name='BodyA',fontName='Arial',fontSize=10,leading=15,spaceAfter=12,textColor=HexColor('#263238')))
styles.add(ParagraphStyle(name='RefA',fontName='Arial',fontSize=10,leading=16,leftIndent=18,firstLineIndent=-18,spaceAfter=17,textColor=HexColor('#263238')))
def format_md(s):
    s=s.replace('&','&amp;')
    s=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',s)
    s=re.sub(r'(https://[^\s]+)',r'<link href="\1" color="#4864C0">\1</link>',s)
    return s
def page(c,d):
    c.setStrokeColor(HexColor('#C7E7F9'));c.setLineWidth(2);c.line(45,53,550,53)
    c.setFont('Arial',8);c.setFillColor(HexColor('#52616A'))
    c.drawString(45,37,'SHADOW AI · Research proposal · References verified 10 November 2026')
    c.drawRightString(550,37,str(d.page))
story=[]
for fname,title,desc in [
 ('APA7_Five_Next_Readings.md','Five papers to read next','APA 7 reference list · The five further readings named on slide 3'),
 ('APA7_Three_Core_Sources.md','Three starting sources','APA 7 reference list · The three sources synthesised on slide 3')]:
    if story:story.append(PageBreak())
    story.append(Paragraph(title,styles['TitleA']));story.append(Paragraph(desc,styles['SubA']))
    text=(ROOT/fname).read_text(encoding='utf-8').split('\n## ')[0]
    paras=text.split('\n\n')[2:]
    for p in paras:
        if 'https://' in p:story.append(Paragraph(format_md(p),styles['RefA']))
    if 'Five' in fname:
        msg='University access routes and version notes are provided in APA7_Five_Next_Readings.md. Sposato is a conceptual paper; its propositions are not tested findings. Spector and Jex’s complete measure must be reviewed before fieldwork.'
    else:
        msg='Access limits: Silic et al. — abstract only; Ogedengbe et al. — methods and results checked in full text; Dong et al. — preprint abstract and Max Planck summary only. A preprint is not evidence of peer review. Detailed verification notes are in APA7_Three_Core_Sources.md.'
    story.append(Spacer(1,8));story.append(Paragraph(msg,styles['BodyA']))
SimpleDocTemplate(str(ROOT/'APA7_References.pdf'),pagesize=(595.28,841.89),leftMargin=45,rightMargin=45,topMargin=48,bottomMargin=70,title='Shadow AI — APA 7 References',author='EDHEC International BBA — research proposal').build(story,onFirstPage=page,onLaterPages=page)
print('Created APA7_References.pdf')
