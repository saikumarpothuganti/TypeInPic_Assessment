from pathlib import Path
from urllib.parse import urlparse, unquote
from difflib import SequenceMatcher
from collections import Counter
import re, json, csv, unicodedata
from docx import Document
from pypdf import PdfReader
from PIL import Image

root=Path(__file__).resolve().parents[1]
out=root/'10_Final_Report'
links=[]
for p in root.rglob('*.md'):
 if 'render_qa' in p.parts: continue
 for m in re.finditer(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',p.read_text(encoding='utf-8-sig')):
  dest=m.group(1).split('#')[0]
  if not dest or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',dest): continue
  links.append((str(p.relative_to(root)),dest,(p.parent/unquote(dest)).exists()))
def local_uri_ok(uri):
 if not uri.lower().startswith('file:'): return None
 path=unquote(urlparse(uri).path)
 if re.match(r'^/[A-Za-z]:/',path): path=path[1:]
 return Path(path).exists()
doc=Document(out/'TypeInPic_Complete_Evaluation.docx')
word=' '.join(''.join(p.xpath('.//w:t/text()')) for p in doc.element.body.xpath('.//w:p'))
word_links=[r.target_ref for r in doc.part.rels.values() if 'hyperlink' in r.reltype]
pdf=PdfReader(out/'TypeInPic_Complete_Evaluation.pdf')
pdftext=' '.join(re.sub(r'^TypeInPic\s*\|\s*AI-assisted review\s*\|\s*\d+\s*','',p.extract_text() or '') for p in pdf.pages)
pdf_links=[]
for page in pdf.pages:
 for ref in page.get('/Annots',[]):
  annot=ref.get_object()
  if '/A' in annot:
   action=annot['/A'].get_object()
   if '/URI' in action: pdf_links.append(str(action['/URI']))
md=(out/'TypeInPic_Complete_Evaluation.md').read_text(encoding='utf-8')
def norm(s):
 s=unicodedata.normalize('NFKC',s).lower()
 return re.sub(r'\s+',' ',re.sub(r'[^\w\s]',' ',s)).strip()
texts={'markdown':norm(md),'docx':norm(word),'pdf':norm(pdftext)}
anchors=['TIP-001','TIP-002','Lighthouse 12.8.2','PhoText','ReWords','Photoshop','Canva','Cleanup.pictures','Acrobat','Biggest weakness','First feature','Thirteen calculation tests','Critical bug with regression risk','Disagreement with a senior','Work completed early','Three problems and limited capacity','Failed proposal after two weeks','independent-work policy']
checks={a:{k:norm(a) in v for k,v in texts.items()} for a in anchors}
shots={}
for p in (root/'03_Screenshots').iterdir():
 if p.suffix.lower() in ['.png','.jpg','.jpeg']:
  try:
   with Image.open(p) as im: im.verify()
   shots[p.name]=True
  except OSError: shots[p.name]=False
csvs={}
for p in root.rglob('*.csv'):
 with p.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
 csvs[str(p.relative_to(root))]=len(rows)
result={
 'local_links_checked':len(links),'broken_links':[x for x in links if not x[2]],
 'word_hyperlinks':len(word_links),'broken_word_file_links':[u for u in word_links if local_uri_ok(u) is False],
 'pdf_uri_links':len(pdf_links),'broken_pdf_file_links':[u for u in pdf_links if local_uri_ok(u) is False],
 'screenshot_decode':shots,'report_anchors':checks,'docx_inline_images':len(doc.inline_shapes),
 'pdf_pages':len(pdf.pages),'docx_pdf_token_sequence_similarity':round(SequenceMatcher(None,norm(word).split(),norm(pdftext).split(),autojunk=False).ratio(),4),
 'csv_rows':csvs,
 'note':'Link existence and text checks do not verify remote feature quality or exported image fidelity.'
}
(out/'verification-checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['screenshot_decode','report_anchors']},indent=2))
print('Failed anchors:',[a for a,values in checks.items() if not all(values.values())])

