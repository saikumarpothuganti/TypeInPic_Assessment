from pathlib import Path
import csv, json, re, html
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import RGBColor
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle, KeepTogether

root=Path(__file__).resolve().parents[1]
out=root/'10_Final_Report'
def read(p): return (root/p).read_text(encoding='utf-8-sig')
def write(p,s): (root/p).write_text(s,encoding='utf-8')
def csvwrite(p, rows):
    with (root/p).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

research=read('05_Competitor_Research/Research.md')
matrix=research.split('## Comparison matrix')[1].split('## Purchasing motivations')[0].strip()
lines=[l for l in matrix.splitlines() if l.startswith('|')]
headers=[x.strip() for x in lines[0].strip('|').split('|')]
records=[]
urls=['https://typeinpic.com/','https://photext.ai/','https://rewords.ai/pricing/','https://www.adobe.com/products/photoshop/plans.html','https://www.canva.com/pricing/','https://cleanup.pictures/','https://www.adobe.com/acrobat/plans.html']
for line,url in zip(lines[2:],urls):
    values=[x.strip() for x in line.strip('|').split('|')]
    records.append(dict(zip(headers,values)) | {'Official source':url,'Access date':'2026-12-17','Evidence type':'Published claims'})
csvwrite('05_Competitor_Research/Competitor_Comparison.csv',records)
bug={'Bug ID':'TIP-001','Title':'Credit unit terminology is inconsistent','Module':'Pricing and Studio','Environment':'Windows Edge and interactive browser','Preconditions':'Signed out','Steps':'Open Studio; open pricing; expand free-credit FAQ','Expected':'Consistent charge event and unit','Actual':'Upload credits, generations and per-image or PDF-page credits are all used','Severity':'Low','Priority':'P2','Evidence':'01-studio-gate.jpg; 09-pricing.jpg','Potential cause':'Separate page copy may use different terminology, unverified','Fix':'Centralize policy wording and give PDF example','Impact':'Possible cost confusion and support contacts','Classification':'Confirmed copy inconsistency'}
bug2=bug | {'Bug ID':'TIP-002','Title':'Longer replacement overlaps adjacent rotated text','Module':'Image editor preview','Environment':'Signed-in Studio, browser automation, 17 December 2026','Preconditions':'Existing rotated-cafe.png project with CAFÉ layer','Steps':'Open saved BISTRO edit or replace CAFÉ with BISTRO in a test copy; inspect canvas and export preview','Expected':'Fit replacement within available space or warn about overlap','Actual':'BISTRO crowds and overlaps adjacent NO in preview','Severity':'Medium','Priority':'P2','Evidence':'21-rotated-edit.jpg; 22-second-export-preview.jpg','Potential cause':'Replacement width exceeds space before adjacent region, hypothesis','Fix':'Measure replacement bounds and offer fit or overlap warning','Impact':'Overlapping words reduce preview readability and may require rework','Classification':'Confirmed preview usability defect'}
for item in [bug,bug2]:
    item['Evidence']='; '.join('../03_Screenshots/public/'+name for name in item['Evidence'].split('; '))
csvwrite('02_Bug_Reports/Bug_Report.csv',[bug,bug2])
# Preserve reviewed tables and performance summaries when private raw logs are absent.
if (root/'01_Product_Testing/browser-results.json').exists() and (root/'01_Product_Testing/lighthouse-home.json').exists():
    data=json.loads(read('01_Product_Testing/browser-results.json'))
    tests=[{'ID':'PW-'+str(i+1).zfill(2),'Area':r['id'],'Result':r['status'],'Evidence':str(r['detail']),'Elapsed ms':r['elapsedMs']} for i,r in enumerate(data['results'])]
    for area in ['Google OAuth','Registration submission','Credential login submission','Long-term session expiry','Account settings','Invalid file validation','JPEG, WEBP and PDF processing','Non-Latin OCR','Decorative font matching','Pixel-level restoration','Export pixel consistency','Failed operation refund','Promo code','Payment completion']:
        tests.append({'ID':'NT-'+str(len(tests)+1),'Area':area,'Result':'NOT TESTED','Evidence':'Requires authorized account or excluded transaction','Elapsed ms':''})
    for area,result,evidence in [
        ('Clean PNG OCR','PASS','All three source strings detected'),
        ('Rotated PNG OCR','PARTIAL','Four regions for two lines; visible characters present'),
        ('Text replacement','PARTIAL','70% OFF displayed; BISTRO overlaps adjacent NO'),
        ('Credit balance','PASS','2 to 1 to 0 after two uploads'),
        ('Export download','INCONCLUSIVE','First download event timed out; no file verified'),
        ('Sign out and reload','PASS','Studio returned to sign-in gate'),
        ('Purchase entry point','PASS','Buy 5 generations opened account dialog; checkout not reached')]:
        tests.append({'ID':'AUTH-'+str(len(tests)+1),'Area':area,'Result':result,'Evidence':evidence,'Elapsed ms':''})
    csvwrite('01_Product_Testing/Test_Cases.csv',tests)
    for name in ['home','studio']:
        d=json.loads(read('01_Product_Testing/lighthouse-'+name+'.json'))
        print(name,d.get('runtimeError',{}).get('code'),{k:v.get('score') for k,v in d['categories'].items()})
    perf=['# Performance report','', 'Date 17 December 2026. Windows Edge, headless Playwright. Timings are single navigation observations in one browser context. Cache state differs.','', '| Viewport | DOM content loaded ms | Load ms |','|---|---:|---:|']
    for r in data['results'][:3]:
        d=r['detail']
        perf.append(f"| {r['id']} | {d['domContentLoadedMs']:.1f} | {d['loadMs']:.1f} |")
    perf+=['','Lighthouse 13.9.0 accessibility scores were 100 home and 94 Studio. Initial performance traces returned NO_NAVSTART on both pages. The 12.8.2 retry completed with mobile simulated throttling.','', 'Studio label audit flagged a clipped file input with tabindex -1. Review with assistive technology. The visible Choose File button has an accessible name.','', 'The signed-out session check returned HTTP 401 and a matching console error. Raw browser traces are private.','','## Approved image tests','','The clean PNG was still scanning at 118.3 seconds and first observed ready at 148.8 seconds. The rotated PNG was first observed ready at 9.9 seconds. These are observation bounds including automation overhead, not precise processing times. See Authenticated_Test_Notes.md.']
    for name in ['home','studio']:
        d=json.loads(read('01_Product_Testing/lighthouse-retry-'+name+'.json'))
        a=d['audits']; c=d['categories']
        perf.append(f"\n{name}: performance {c['performance']['score']*100:.0f}, accessibility {c['accessibility']['score']*100:.0f}, FCP {a['first-contentful-paint']['numericValue']:.0f} ms, LCP {a['largest-contentful-paint']['numericValue']:.0f} ms. Single mobile simulated lab run.")
    write('01_Product_Testing/Performance_Report.md','\n'.join(perf)+'\n')
    
template=read('10_Final_Report/Report_Template.md')
research_text='## Purchasing motivations and gaps\n\n'+research.split('## Purchasing motivations and gaps')[1].strip()
for token,p in {'RESEARCH':None,'MATRIX':None,'EVALUATION':'06_Product_Evaluation/Evaluation.md','DESIGN':'07_Improvement_Prototype/Design.md','PLAN':'08_30_Day_Plan/Plan.md','DECISIONS':'09_Decision_Making/Decisions.md'}.items():
    content=research_text if token=='RESEARCH' else matrix if token=='MATRIX' else read(p).split('\n',1)[1].strip()
    template=template.replace('{{'+token+'}}',content)
toc_titles=re.findall(r'^## (\d+ .+)$',template,re.M)
contents='\n'.join(f"{i}. {title.split(' ',1)[1]}" for i,title in enumerate(toc_titles,1))
doc_template=template[template.index('## Contents'):].replace('{{CONTENTS}}','[[TOC]]')
template=template.replace('{{CONTENTS}}',contents)
write('10_Final_Report/TypeInPic_Complete_Evaluation.md',template)

def plain(s):
    s=re.sub(r'!\[([^]]*)\]\([^)]+\)',r'Figure: \1',s)
    s=re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'\1 (\2)',s)
    return s.replace('**','').replace('`','').replace(' — ',' - ').replace(' · ',' / ')
def clean(s):
    return plain(s).replace('₹','INR ').replace('’',"'").replace('“','"').replace('”','"').replace('–','-').replace('→',' to ').replace('×','x')
def blocks(s):
    lines=s.splitlines()
    i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[: -]+',c or ' ') for c in cells): rows.append(cells)
                i+=1
            yield 'table',rows
            continue
        if line.startswith('!['): yield 'image',line
        elif line.startswith('#'): yield 'h'+str(len(line)-len(line.lstrip('#'))),line.lstrip('#').strip()
        elif line.startswith('- '): yield 'bullet',line[2:]
        else: yield 'p',line
        i+=1
def imagepath(line):
    m=re.search(r'\(([^)]+)\)',line)
    return (out/m.group(1)).resolve() if m else None

def add_link(paragraph, label, target):
    if not target.startswith(('https://','http://','#')):
        path=(out/target).resolve()
        if not path.exists(): raise FileNotFoundError(path)
        from urllib.parse import quote
        target='https://github.com/saikumarpothuganti/TypeInPic_Assessment/'+('tree' if path.is_dir() else 'blob')+'/main/'+quote(path.relative_to(root.parent).as_posix())
    rel=paragraph.part.relate_to(target,RT.HYPERLINK,is_external=True)
    link=OxmlElement('w:hyperlink'); link.set(qn('r:id'),rel)
    run=OxmlElement('w:r'); props=OxmlElement('w:rPr')
    color=OxmlElement('w:color'); color.set(qn('w:val'),'244AB0'); props.append(color)
    underline=OxmlElement('w:u'); underline.set(qn('w:val'),'single'); props.append(underline)
    run.append(props); text=OxmlElement('w:t'); text.text=label; run.append(text)
    link.append(run); paragraph._p.append(link)

def add_rich(value, style=None):
    para=doc.add_paragraph(style=style)
    for part in re.split(r'(\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))',value):
        m=re.fullmatch(r'\[([^]]+)\]\(([^)]+)\)',part)
        if m: add_link(para,m.group(1),m.group(2))
        elif part.startswith('**') and part.endswith('**'): para.add_run(clean(part[2:-2])).bold=True
        else: para.add_run(clean(part))
    return para

doc=Document()
sec=doc.sections[0]
sec.top_margin=Inches(.8)
sec.bottom_margin=Inches(.8)
sec.left_margin=sec.right_margin=Inches(.9)
style=doc.styles['Normal']
style.font.name='Calibri'
style.font.size=Pt(10.5)
style.paragraph_format.space_after=Pt(7)
for name in ['Title','Heading 1','Heading 2','Heading 3']:
    doc.styles[name].font.color.rgb=RGBColor.from_string('111111')
title_props=doc.styles['Title']._element.get_or_add_pPr()
border=title_props.find(qn('w:pBdr'))
if border is not None: title_props.remove(border)
doc.add_paragraph('TypeInPic Product and Technical Evaluation','Title')
doc.add_paragraph('February 2027 Internship Assessment','Subtitle')
doc.add_paragraph('Product investigation | 17 December 2026')
doc.add_paragraph('AI tools drafted this evaluation, including answers, bug reports and competitive analysis. The original brief prohibits this use. This draft does not satisfy the independent-work policy.')
add_rich('[Live credit estimator](https://saikumarpothuganti.github.io/TypeInPic_Assessment/) · [Traceability matrix](Requirement_Traceability_Matrix.md) · [Verification report](../Final_Verification_Report.md)')
doc.add_page_break()
footer_p=sec.footer.paragraphs[0]
footer_p.alignment=2
footer_p.add_run('TypeInPic  |  AI-assisted review  |  ')
field=OxmlElement('w:fldSimple'); field.set(qn('w:instr'),'PAGE'); footer_p._p.append(field)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='ReportBody',parent=styles['BodyText'],fontSize=10,leading=14,spaceAfter=7,wordWrap='CJK'))
styles.add(ParagraphStyle(name='ReportSmall',parent=styles['ReportBody'],fontSize=8,leading=11))
story=[Spacer(1,1.4*inch),Paragraph('TypeInPic Product and Technical Evaluation',styles['Title']),Spacer(1,18),Paragraph('February 2027 Internship Assessment',styles['Heading2']),Paragraph('Product investigation | 17 December 2026',styles['ReportBody']),Spacer(1,18),Paragraph('AI tools drafted this evaluation, including answers, bug reports and competitive analysis. The original brief prohibits this use. This draft does not satisfy the independent-work policy.',styles['ReportBody']),PageBreak()]
for kind,value in blocks(doc_template):
    if kind.startswith('h'):
        level=1 if re.match(r'^\d+ ',value) else 2
        heading=doc.add_heading(clean(value),level=level)
        if value.startswith('1 '): heading.paragraph_format.page_break_before=True
        story.append(Paragraph(html.escape(clean(value)),styles['Heading1' if level==1 else 'Heading2']))
    elif kind=='image':
        p=imagepath(value)
        if p and p.exists():
            pic=doc.add_picture(str(p),width=Inches(5.6))
            doc.paragraphs[-1].paragraph_format.keep_with_next=True
            caption=clean(plain(value).replace('Figure: ',''))
            cap=doc.add_paragraph(caption,'Caption')
            cap.paragraph_format.keep_with_next=False
            cap.paragraph_format.keep_together=True
            from PIL import Image as PILImage
            with PILImage.open(p) as im: w,h=im.size
            story.append(KeepTogether([Image(str(p),width=6.1*inch,height=6.1*inch*h/w),Paragraph(html.escape(caption),styles['ReportSmall']),Spacer(1,8)]))
        else: doc.add_paragraph(plain(value))
    elif kind=='table':
        table=doc.add_table(rows=0,cols=len(value[0]))
        table.style='Table Grid'
        table.autofit=False
        widths=[1.15,2.05,1.8,1.65] if len(value[0])==4 else [.8,1.15,1.05,1.05,1.25,1.2]
        for col,w in zip(table.columns,widths): col.width=Inches(w)
        for index,row in enumerate(value):
            cells=table.add_row().cells
            for cell,w,item in zip(cells,widths,row):
                cell.width=Inches(w)
                cell.text=clean(item)
                for para in cell.paragraphs:
                    para.paragraph_format.space_after=Pt(3)
                    for run in para.runs:
                        run.font.size=Pt(9)
                        run.bold=index==0
                if index==0:
                    shade=OxmlElement('w:shd')
                    shade.set(qn('w:fill'),'E6ECF5')
                    cell._tc.get_or_add_tcPr().append(shade)
            if index==0:
                table.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        small=ParagraphStyle(name='MatrixCell',parent=styles['ReportSmall'],fontSize=7.2,leading=9.2,spaceAfter=0)
        rows=[[Paragraph(html.escape(clean(item)),small) for item in row] for row in value]
        t=Table(rows,colWidths=[83,147,129,121] if len(value[0])==4 else [62,87,82,82,95,94],repeatRows=1,hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e6ecf5')),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#c9d1de')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4)]))
        story.append(t)
        story.append(Spacer(1,8))
    elif value=='[[TOC]]':
        doc.add_paragraph('[[TOC]]')
        for title in toc_titles: story.append(Paragraph(html.escape(title),styles['ReportBody']))
    else:
        s=clean(value)
        add_rich(value,style='List Bullet' if kind=='bullet' else None)
        story.append(Paragraph(html.escape(('• ' if kind=='bullet' else '')+s),styles['ReportBody']))
doc.save(out/'TypeInPic_Complete_Evaluation.docx')
print('Run finalize_word.ps1 to generate the contents and PDF.')
