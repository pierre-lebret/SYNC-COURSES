from pathlib import Path
import re, json, copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'claude-result'
prs = Presentation(ROOT / 'template.pptx')
# Retain actual template slides, including its closing/attribution slide.
keep = [0, 5, 17, 23]
for i in reversed(range(len(prs.slides))):
    if i not in keep:
        sid = prs.slides._sldIdLst[i]
        prs.part.drop_rel(sid.rId)
        prs.slides._sldIdLst.remove(sid)

INK='263238'; BLUE='4864C0'; MID='5899DD'; PALE='C7E7F9'; LIGHT='F1F7FC'; GRAY='52616A'; WHITE='FFFFFF'
FONT='Arial'
def rgb(v): return RGBColor.from_string(v)
def remove(sh): sh._element.getparent().remove(sh._element)
def rect(s,x,y,w,h,fill=LIGHT,radius=False,line=None):
    q=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    q.fill.solid(); q.fill.fore_color.rgb=rgb(fill)
    q.line.fill.background() if not line else None
    if line: q.line.color.rgb=rgb(line)
    if radius: q.adjustments[0]=0.12
    # Override the template's default shape shadow for a cleaner academic layout.
    q._element.spPr.append(OxmlElement('a:effectLst'))
    return q
def txt(s,x,y,w,h,text,size=15,color=INK,bold=False,align=None,font=FONT):
    q=s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf=q.text_frame; tf.clear(); tf.word_wrap=True
    tf.margin_left=tf.margin_right=0; tf.margin_top=tf.margin_bottom=0
    for i,line in enumerate(text.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.text=line; p.font.name=font; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=rgb(color)
        p.space_before=Pt(0);p.space_after=Pt(0);p.line_spacing=1.08
        if align is not None:p.alignment=align
    return q
def link(q,url):
    for p in q.text_frame.paragraphs:
        for r in p.runs:r.hyperlink.address=url
def footer(s,n,label):
    txt(s,.79,5.28,8,.16,label,8.2,GRAY)
    txt(s,9.0,5.22,.25,.22,f'{n:02}',10,BLUE,True,PP_ALIGN.RIGHT)
def header(s,title,kicker):
    # The rounded blue title band and curved corner remain from the template layout.
    txt(s,.79,.32,8.5,.22,kicker.upper(),9,BLUE,True)
    txt(s,.79,.65,8.5,.55,title,27,INK,True)
def clear(s):
    for sh in list(s.shapes): remove(sh)

notes = [
"""I am in the fourth year of EDHEC’s four-year International BBA, specialising in Data Analysis and AI Strategy. My proposed thesis is about Shadow AI. I want to understand whether employees who feel more pressure at work also report more use of unapproved generative AI tools. This is a research proposal. I have not collected any data yet.""",
"""The management issue is a practical tension. Employees may see AI as a way to finish work faster, while organisations need to manage data and output risks.

For this study, I define Shadow AI as using generative AI for work without organisational approval. Hiding AI use is a separate behaviour. An approved tool used in a prohibited way is also different. A personal account is not automatically unapproved, and undisclosed use is not automatically a rule violation.

My question is: how is perceived workplace performance pressure associated with employees’ use of unapproved generative AI tools?

I will study deadline pressure and quantitative workload, meaning the amount of work. I will measure expected time savings separately as a possible motivation.

I propose focusing on adult employees in office roles in France, including users and non-users. This keeps the tasks and national context manageable. I will focus on general-purpose tools and exclude clinical decisions and custom AI systems.""",
"""Three sources help me build the question. Silic and colleagues describe a gap between employees’ AI practices and organisational governance. The accessible abstract presents productivity as an attraction, but it does not demonstrate a pressure effect.

Ogedengbe and colleagues report a positive association between workload and Shadow IT use among 345 employees in Nigeria. This supports studying work demands. However, the survey covers unofficial IT more broadly, and its findings cannot be transferred directly to generative AI or France.

Dong and colleagues study concealed AI use in job-application experiments. Their preprint suggests that negative social judgement can encourage concealment. This is useful for my interviews, but it concerns hiding use, rather than organisational tool approval.

Together, these sources suggest examining work demands, access to approved tools and social judgement. They do not establish that pressure causes Shadow AI.

My five next readings cover clinical workarounds, informal AI learning, workload measurement, productivity and workaround theory. I will compare their definitions and methods before finalising my measures. I am not claiming that this relationship has never been studied.""",
"""I propose a survey followed by interviews. The questionnaire will provide a snapshot of reported associations. Interviews will explore practical decisions behind those patterns.

I will first pilot the questionnaire with ten eligible employees. I aim for 120 to 150 responses through alumni and professional networks. This is a practical target, not a representative sample or a guarantee of statistical power.

I will measure deadline pressure, workload, expected time savings and unapproved use over the past thirty days. I will review Spector and Jex’s workload measure before adapting it. Approval uncertainty will remain a separate response. I will also ask about approved alternatives and AI experience.

I propose eight to ten confidential interviews, using a separate sign-up form that cannot be linked to survey answers. I will ask about recent decisions, alternatives and reasons for avoiding AI too.

I will compare survey associations with interview themes. Participation will be voluntary. I will avoid employer names and identifying details. A single survey cannot establish causation, and self-reporting may hide sensitive use. Today, I would like to agree on the scope, access and method with my supervisor."""
]
times=[30,80,95,95]

# 1 — Keep the original editable robot illustration and template background.
s=prs.slides[0]
for sh in list(s.shapes):
    if sh.shape_type==6:
        sh.left=Inches(5.75);sh.top=Inches(.73);sh.width=Inches(3.8);sh.height=Inches(3.65)
    else: remove(sh)
txt(s,.79,.96,5.6,.25,'BACHELOR’S THESIS  /  PRELIMINARY PROPOSAL',9.5,BLUE,True)
rect(s,.79,1.91,3.4,.2,PALE,True)
txt(s,.79,1.3,5.5,.8,'Shadow AI',43,INK,True)
txt(s,.79,2.17,5.0,1.15,'Employee initiative or\norganisational risk?',27,INK,True)
txt(s,.79,3.53,4.8,.7,'Performance pressure and the use of\nunapproved generative AI tools',17,GRAY)
rect(s,.79,4.57,.045,.46,BLUE)
txt(s,.96,4.56,7.5,.45,'EDHEC International BBA · Year 4 of 4\nData Analysis & AI Strategy',11.5,GRAY)
footer(s,1,'RESEARCH PROPOSAL · No data collected')

# 2 — Define the outcome and retain the question as the visual focus.
s=prs.slides[1];clear(s)
header(s,'When work pressure meets AI access','01 / Introduction & research question')
txt(s,.79,1.40,8.25,.48,'• Employees may seek faster work; organisations must manage data and output risks.\n  (Silic et al., 2025)',13,GRAY)
txt(s,.79,2.02,8.4,.48,'• Shadow AI here: generative AI used for work without organisational approval.',16,INK,True)
txt(s,.96,2.55,8.0,.53,'Concealment = hiding use. Prohibited use of an approved tool = a separate behaviour.\nPersonal accounts and undisclosed use are not automatically unauthorised.',11.8,GRAY)
cards=[('DEADLINE PRESSURE','Too little time',.79,2.65),('QUANTITATIVE WORKLOAD','Too much work',3.57,2.65),('EXPECTED TIME SAVINGS','A possible motivation',6.35,2.85)]
for title,body,x,w in cards:
    rect(s,x,3.26,w,.67,LIGHT,True)
    txt(s,x+.13,3.35,w-.26,.16,title,9.1,BLUE,True)
    txt(s,x+.13,3.58,w-.26,.22,body,13,INK)
rect(s,.79,4.15,8.42,.86,BLUE,True)
txt(s,.96,4.25,8.02,.65,'How is perceived workplace performance pressure associated\nwith employees’ use of unapproved generative AI tools?',18,WHITE,True)
footer(s,2,'PROPOSED SCOPE · Adult office employees in France · General-purpose generative AI')

# 3 — Three short syntheses plus five identifiable next readings.
s=prs.slides[2];clear(s)
header(s,'What the literature suggests','02 / Evidence & next readings')
txt(s,.79,1.4,4.0,.25,'THREE STARTING POINTS',10,BLUE,True)
txt(s,5.23,1.4,4.0,.25,'FIVE PAPERS I WOULD READ NEXT',10,BLUE,True)
core=[
('Silic et al. (2025)', '• Productivity appeals to employees; governance\n  can lag behind use.', 'Mixed methods · Abstract only', 'https://doi.org/10.1002/jsc.2682'),
('Ogedengbe et al. (2025)', '• Workload is positively associated with Shadow IT.\n  The study does not test generative AI.', 'Survey · 345 employees in Nigeria', 'https://doi.org/10.1590/1678-6971/eRAMR250152'),
('Dong et al. (2025)', '• Negative social judgement can encourage\n  concealment; approval is a different issue.', 'Experimental preprint · Job applications', 'https://doi.org/10.2139/ssrn.5410403')]
for i,(author,body,status,url) in enumerate(core):
    y=1.85+i*.94
    q=txt(s,.79,y,4.15,.24,author,14,INK,True);link(q,url)
    txt(s,.79,y+.29,4.16,.43,body,12.1,INK)
    txt(s,.93,y+.74,4,.16,status,9.1,GRAY)
nexts=[
('Petersson et al. (2026)','Shadow AI in Swedish Health Care…','Halmstad · Qualitative study','https://doi.org/10.2196/93484'),
('Sposato (2026)','Shadow AI learning in organisations…','Zayed · Conceptual paper','https://zuscholars.zu.ac.ae/works/8168/'),
('Spector & Jex (1998)','Development of four self-report measures…','South Florida · Workload measurement','https://digitalcommons.usf.edu/psy_facpub/664/'),
('Noy & Zhang (2023)','Experimental evidence on the productivity\neffects of generative artificial intelligence','Stanford record · Experiment','https://scale.stanford.edu/publications/experimental-evidence-productivity-effects-generative-artificial-intelligence'),
('Alter (2014)','Theory of Workarounds','San Francisco · Theory paper','https://repository.usfca.edu/at/40/')]
for i,(author,title,why,url) in enumerate(nexts):
    y=1.79+i*.57
    rect(s,5.17,y,4.05,.54,LIGHT if i%2==0 else WHITE)
    q=txt(s,5.29,y+.025,3.8,.17,author,10,BLUE,True);link(q,url)
    txt(s,5.29,y+.205,3.8,.36 if i==3 else .29,title,10.2,INK)
    # Source/status is included in a narrow line only when the title is one line.
    if i != 3:txt(s,5.29,y+.38,3.8,.13,why,7.9,GRAY)
rect(s,.79,4.84,8.42,.27,PALE,True)
txt(s,.94,4.885,8.1,.16,'SYNTHESIS: work demands, tool access and social judgement may matter; causation remains untested.',10,INK,True)
footer(s,3,'Titles shortened where marked (…) · Full references, university links and access notes supplied separately')

# 4 — Rework the template’s Thanks slide as the method and closing slide.
s=prs.slides[3];clear(s)
# Keep the original attribution text and hyperlinks, moved to the bottom of its layout.
for sh in list(s.slide_layout.shapes):
    if sh.has_text_frame and 'CREDITS:' in sh.text:
        sh.left=Inches(.79);sh.top=Inches(5.29);sh.width=Inches(8.1);sh.height=Inches(.24)
        sh.text_frame.margin_left=sh.text_frame.margin_top=sh.text_frame.margin_bottom=0
        for p in sh.text_frame.paragraphs:
            p.space_after=Pt(0);p.space_before=Pt(0)
            for r in p.runs:r.font.name=FONT;r.font.size=Pt(6.5);r.font.color.rgb=rgb(GRAY)
    elif sh.shape_type != 14: remove(sh)
rect(s,.79,.92,6.32,.18,PALE,True)
header(s,'A feasible study of associations','03 / Proposed method')
txt(s,.79,1.39,8.4,.25,'Cross-sectional questionnaire → confidential semi-structured interviews',14.5,INK,True)
columns=[
(.79,'01','SURVEY','Pilot with 10 employees;\naim for 120–150 responses.\n\nDeadline pressure, workload,\nexpected time savings;\nunapproved use in 30 days.\n\nKeep “approval unknown”\nseparate. Include non-users.'),
(3.67,'02','INTERVIEWS','Aim for 8–10 employees.\nSeparate, unlinked sign-up.\n\nExplore recent decisions,\napproved alternatives,\nrisks and reasons not to use AI.\n\nUse a common interview guide;\ncompare contrasting cases.'),
(6.55,'03','ANALYSIS','Describe use; examine\nassociations with pressure.\n\nConsider AI experience\nand access to approved tools.\n\nCode interview themes;\ncompare them with survey\npatterns and exceptions.')]
for x,num,title,body in columns:
    rect(s,x,1.93,2.65,2.57,LIGHT,True)
    txt(s,x+.15,2.07,.35,.25,num,15,BLUE,True)
    txt(s,x+.62,2.1,1.88,.25,title,12,BLUE,True)
    txt(s,x+.15,2.54,2.36,1.82,body,11.6,INK)
txt(s,.79,4.57,8.4,.23,'Voluntary participation · Anonymous survey · No employer names · Association ≠ causation',10.5,GRAY)
txt(s,.79,4.91,8.4,.23,'Thank you — discussion: agree on scope, access and measures.',14,BLUE,True)
txt(s,.79,5.14,8.6,.14,'EDHEC, 2025–2026, pp. 5–7; EDHEC, 2026, Sessions 3–4 · Workload: Spector & Jex (1998)',7.8,GRAY)
txt(s,9.0,5.27,.25,.2,'04',10,BLUE,True)

for i,s in enumerate(prs.slides):
    s.notes_slide.notes_text_frame.text=notes[i]
    # Timings are suggestions for rehearsal, not automatic slide advances.
    s._element.set('show','1')
prs.core_properties.title='Shadow AI: Employee initiative or organisational risk?'
prs.core_properties.subject='Bachelor’s thesis preliminary research proposal — EDHEC International BBA'
prs.core_properties.author='EDHEC International BBA — research proposal'
prs.core_properties.keywords='Shadow AI, performance pressure, workload, research proposal'
prs.save(OUT/'Shadow_AI_Research_Proposal.pptx')
wordcounts=[len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b",n)) for n in notes]
print('NOTES WORD COUNTS',wordcounts,'TOTAL',sum(wordcounts))
(OUT/'Speaker_Notes.md').write_text('# Speaker notes — five-minute proposal\n\n'+ '\n\n'.join(f'## Slide {i+1} — {times[i]} seconds\n\n{n}' for i,n in enumerate(notes))+f'\n\nTotal: 5:00. Spoken script: {sum(wordcounts)} words.\n',encoding='utf-8')
contents=[]
for i,s in enumerate(prs.slides):
    items=[sh.text for sh in s.shapes if sh.has_text_frame and sh.text]
    contents.append({'slide':i+1,'seconds':times[i],'text':items,'notes_words':wordcounts[i]})
(OUT/'work/content.json').write_text(json.dumps(contents,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'Slide_Text_and_Timing.md').write_text('# Slide text and timing\n\nExactly four slides, as confirmed. Total speaking time: 5:00.\n\n'+'\n\n'.join(f'## Slide {c["slide"]} — {c["seconds"]} seconds\n\n'+'\n\n'.join(c['text']) for c in contents),encoding='utf-8')
