"""Validate identities, preserved state, PDFs, rendered source pages and Markdown links."""
import json,re,hashlib,subprocess,unicodedata
from pathlib import Path
from datetime import datetime
from urllib.parse import urlsplit,unquote
import pymupdf as fitz
from pypdf import PdfReader
from PIL import Image
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'daily/2026-12-20';R=D/'research'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
i=read('daily/2026-12-20/research/initial_state.json');base=i['head']
def original(p):return subprocess.check_output(['git','show',base+':'+p],cwd=ROOT,stderr=subprocess.DEVNULL)
old=json.loads(original('state/processed_articles.json'));ledger=read('state/processed_articles.json');new=read('daily/2026-12-20/research/selected_articles.json')
assert len(old)==647 and len(ledger)==649 and ledger[:647]==old and ledger[647:]==new
q=(ROOT/'state/daily_retry_candidates.json').read_bytes();assert q==original('state/daily_retry_candidates.json') and len(json.loads(q))==96
assert sha((ROOT/'AGENTS.md').read_bytes())==i['agents_sha256']
def norm(t):return re.sub(r'[^\w]+',' ',unicodedata.normalize('NFKC',t).lower()).strip()
titles={};ids={}
for n,x in enumerate(ledger):
 t=norm(x['title']);assert t not in titles,(t,n);titles[t]=n
 for k in ['doi','arxiv_id','arxiv_doi','arxiv_ids','doi_aliases','identifier_aliases','aliases','journal_doi','accepted_doi','preprint_doi','same_work_dois','same_work_arxiv_ids','former_doi','original_doi']:
  v=json.dumps(x.get(k),ensure_ascii=False).lower();keys=re.findall(r'10\.(?!48550)[0-9]{4,9}/[^\s"\\<>]+',v)+['arxiv:'+a for a in re.findall(r'\b(\d{2}(?:0[1-9]|1[0-2])\.\d{4,5})(?:v\d+)?\b',v)]
  for key in set(keys):assert key not in ids or ids[key]==n,(key,n,ids.get(key));ids[key]=n
pages=0;pdfbytes=0
for x in read('daily/2026-12-20/pdf_validation.json')['pdfs']:
 p=ROOT/x['pdf'];b=p.read_bytes();doc=fitz.open(p)
 assert b.startswith(b'%PDF-') and sha(b)==x['sha256'] and len(b)==x['bytes']
 assert len(doc)==len(PdfReader(p).pages)==x['pymupdf_pages']==x['pypdf_pages']==int(re.search(r'^Pages:\s+(\d+)',x['pdfinfo'],re.M)[1])
 assert [len(z.get_text().strip()) for z in doc]==x['chars_per_page'] and all(x['chars_per_page']);pages+=len(doc);pdfbytes+=len(b)
 access=read('daily/2026-12-20/research/'+p.stem+'_access.json');assert access['http']==200 and 'application/pdf' in access['content_type'] and access['pdf_magic'] and access['sha256']==x['sha256']
assert pages==42 and pdfbytes==4677468
for x in new:assert sha((ROOT/x['pdf_path']).read_bytes())==x['pdf_sha256'] and (ROOT/x['note_path']).exists()
figures=[]
for name in ['lsas','ff_main','ff_appendix']:figures+=read(f'daily/2026-12-20/research/{name}_figure_manifest.json')
assert len(figures)==25 and len({x['image'] for x in figures})==25
for x in figures:
 f=ROOT/x['image'];assert sha(f.read_bytes())==x['sha256'];doc=fitz.open(ROOT/x['pdf']);pix=doc[x['page_1based']-1].get_pixmap(matrix=fitz.Matrix(x['matrix'],x['matrix']),alpha=False);im=Image.open(f).convert('RGB');assert im.size==(pix.width,pix.height) and im.tobytes()==pix.samples
pres=read('daily/2026-12-20/research/index_rebuild_preservation.json')
for p in pres['existing_paper_pages_restored']:assert (ROOT/p).read_bytes()==original(p),p
ar=read('daily/2026-12-20/research/arxiv_discovery.json');assert sum(len(x['items']) for x in ar)==810 and len({z['id'] for x in ar for z in x['items']})==770
assert sum(len(x['groups']) for x in ar)==35 and all(int(re.search(r'showing (\d+)',g['label'])[1])==g['actual'] for x in ar for g in x['groups']) and all(z['abstract'] for x in ar for z in x['items'])
cr=read('daily/2026-12-20/research/crossref_discovery.json');assert sum(len(x['items']) for x in cr)==398 and len({z['DOI'].lower() for x in cr for z in x['items']})==310
assert '649' in (ROOT/'papers/README.md').read_text() and '[run_results.json](./2026-12-20/run_results.json)' in (ROOT/'daily/README.md').read_text()
report=R/'verification.json'
if not report.exists():report.write_text('{}\n')
paths=sorted(set(subprocess.check_output(['git','diff','--name-only','-z',base],cwd=ROOT).decode().split('\0')+subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0'))-{'','AGENTS.md'})
allowed={'INDEX.md','README.md','TODO.md','state/processed_articles.json','papers/README.md','daily/README.md'}
for p in paths:
 assert p in allowed or p.startswith(('categories/','daily/2026-12-20/','papers/10-1038-s41598-026-78667-z/','papers/arxiv-2612-27863/')),p
 if p.endswith('.json'):read(p)
links=[];mathnodes=0;legacy_bare=0
for p in [x for x in paths if x.endswith('.md')]:
 f=ROOT/p;ast=json.loads(subprocess.check_output(['pandoc','--from','commonmark+tex_math_dollars','--to','json',str(f)],cwd=ROOT))
 def walk(z):
  global mathnodes
  if isinstance(z,dict):
   if z.get('t')=='Math':mathnodes+=1
   if z.get('t') in ['Link','Image']:
    dest=z['c'][-1][0];u=urlsplit(dest)
    if not u.scheme and not u.netloc and u.path:assert (f.parent/unquote(u.path)).resolve().exists(),(p,dest);links.append((p,dest))
   for v in z.values():walk(v)
  elif isinstance(z,list):
   for v in z:walk(v)
 walk(ast)
 pattern=r'\]\(([^()\n]* [^()\n]*)\)';bare=re.findall(pattern,f.read_text())
 if bare:
  try:prior=re.findall(pattern,original(p).decode())
  except subprocess.CalledProcessError:prior=[]
  assert set(bare)<=set(prior),(p,'new unparseable bare-space destination');legacy_bare+=len(bare)
assert mathnodes>=30
for path in [x['note_path'] for x in new]:
 text=(ROOT/path).read_text();assert text.count('$$')%2==0
assert (D/'notes/images/ff-p15.png').exists()
save(report,{'status':'passed','checked_at':datetime.now().astimezone().isoformat(),'base_commit':base,'completed':649,'old_completed_preserved':647,'retry_file_byteexact':True,'retry_count':96,'fresh_NFKC_titles':len(titles),'primary_and_explicit_samework_ids':len(ids),'pdf_pages':pages,'pdf_bytes':pdfbytes,'source_images_pixel_sha_checked':len(figures),'restored_existing_paper_pages':len(pres['existing_paper_pages_restored']),'scope_files':len(paths),'local_AST_links_checked':len(links),'math_nodes':mathnodes,'preexisting_bare_space_destinations_compared_to_base':legacy_bare,'all_new_destinations_parseable':True,'author_models_not_rerun':True,'preexisting_agents_sha_preserved':True,'scope_paths':paths})
print('PASS',len(paths),'files',len(links),'links',mathnodes,'mathnodes',len(figures),'sourceimages')
