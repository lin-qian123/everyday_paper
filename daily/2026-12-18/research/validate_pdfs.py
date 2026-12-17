"""Validate retained originals and render unannotated source pages; no scientific rerun."""
import json,hashlib,subprocess,warnings
from pathlib import Path
import fitz
from pypdf import PdfReader
from PIL import Image,ImageOps,ImageDraw
D=Path(__file__).resolve().parents[1];out=[];manifest=[]
for name,pages in [('resonant_pdf',[1,2,3,4,6,7]),('mdpi_cdn',[1,3,8,9,11,12])]:
 p=D/'pdfs'/(name+'.pdf');b=p.read_bytes();doc=fitz.open(p)
 with warnings.catch_warnings(record=True) as w:r=PdfReader(p)
 info=subprocess.run(['pdfinfo',str(p)],capture_output=True,text=True,check=True).stdout
 filetype=subprocess.check_output(['file','-b',str(p)],text=True).strip()
 txt=subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],capture_output=True,text=True,check=True)
 chars=[len(x.get_text().strip()) for x in doc]
 assert b.startswith(b'%PDF-') and len(r.pages)==len(doc) and all(chars)
 out.append({'pdf':str(p.relative_to(D.parents[1])),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'pymupdf_pages':len(doc),'pypdf_pages':len(r.pages),'chars_per_page':chars,'file':filetype,'pdfinfo':info,'pdftotext_stderr':txt.stderr,'pypdf_warnings':[str(x.message) for x in w]})
 imdir=D/'notes/images' if name=='resonant_pdf' else D/'research/images';imdir.mkdir(exist_ok=True,parents=True)
 for n in pages:
  pix=doc[n-1].get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False);q=imdir/(name+'-p'+str(n).zfill(2)+'.png');pix.save(q)
  manifest.append({'image':str(q.relative_to(D.parents[1])),'pdf':str(p.relative_to(D.parents[1])),'pdf_sha256':hashlib.sha256(b).hexdigest(),'page_1based':n,'matrix':1.4,'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'unannotated_full_source_page':True})
 thumbs=[]
 for n,page in enumerate(doc):
  pix=page.get_pixmap(matrix=fitz.Matrix(.45,.45),alpha=False);im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples);im.thumbnail((270,360));cell=Image.new('RGB',(290,390),'#dddddd');cell.paste(im,((290-im.width)//2,20));ImageDraw.Draw(cell).text((6,4),f'{name} page {n+1}',fill='black');thumbs.append(cell)
 cols=4;sheet=Image.new('RGB',(cols*290,((len(thumbs)+cols-1)//cols)*390),'white')
 for n,im in enumerate(thumbs):sheet.paste(im,((n%cols)*290,(n//cols)*390))
 sheet.save('/tmp/paper18-'+name+'-contact.png')
(D/'pdf_validation.json').write_text(json.dumps({'pdfs':out,'mineru':{'requests':0,'status':'Historical2026-11-30HTTP401/A0211tokenexpired not retested; local extraction/render fallback'},'reading_scope':'Resonant full scientific body/AppendixA/4figures/Eqs1-12,A1-A3; MDPI finalVOR full scientific Sections1-5/1figure/3tables/Eqs1-23; reference structure/keylinks only'},ensure_ascii=False,indent=2)+'\n')
(D/'research/figure_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print([(x['pdf'],x['pymupdf_pages'],x['bytes'],x['pdftotext_stderr']) for x in out])
