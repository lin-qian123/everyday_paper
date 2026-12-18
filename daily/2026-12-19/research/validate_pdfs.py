"""PDF integrity validation; no author simulation or experiment rerun."""
import json,hashlib,subprocess,warnings
from pathlib import Path
import pymupdf as fitz
from pypdf import PdfReader
D=Path(__file__).resolve().parents[1];ROOT=D.parents[1];out=[]
for name in ['geometry_pdf','proton_pdf','beam_pdf']:
 p=D/'pdfs'/(name+'.pdf');b=p.read_bytes();doc=fitz.open(p)
 with warnings.catch_warnings(record=True) as w:reader=PdfReader(p)
 info=subprocess.check_output(['pdfinfo',str(p)],text=True);ft=subprocess.check_output(['file','-b',str(p)],text=True).strip();t=subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],text=True,capture_output=True,check=True)
 chars=[len(z.get_text().strip()) for z in doc];assert b.startswith(b'%PDF-') and len(doc)==len(reader.pages) and all(chars)
 out.append({'pdf':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'pymupdf_pages':len(doc),'pypdf_pages':len(reader.pages),'chars_per_page':chars,'file':ft,'pdfinfo':info,'pdftotext_stderr':t.stderr,'pypdf_warnings':[str(z.message) for z in w]})
(D/'pdf_validation.json').write_text(json.dumps({'pdfs':out,'mineru':{'requests':0,'status':'Historical2026-11-30HTTP401/A0211 token expired; not retested; local text extraction and source-page visual fallback'},'reading_scope':'See individual notes and run_results.json; references structure/keylinks only'},ensure_ascii=False,indent=2)+'\n')
manifest=[];doc=fitz.open(D/'pdfs/proton_pdf.pdf')
for page in [1,2,3,4,5]:
 p=D/'notes/images'/f'proton-p{page:02d}.png';doc[page-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(p);manifest.append({'pdf':'daily/2026-12-19/pdfs/proton_pdf.pdf','image':str(p.relative_to(ROOT)),'page_1based':page,'matrix':1.5,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(D/'research/proton_figure_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print([(z['pdf'],z['pymupdf_pages'],z['bytes']) for z in out])
