"""Verify this run's identity, provenance, images and local links; no author physics rerun."""
import json,re,hashlib,subprocess,unicodedata
from pathlib import Path
from datetime import datetime
from urllib.parse import urlsplit,unquote
import pymupdf as fitz
from pypdf import PdfReader
from PIL import Image
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'daily/2026-12-19';R=D/'research'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
i=read('daily/2026-12-19/research/initial_state.json');base=i['head']
def original(p):return subprocess.check_output(['git','show',base+':'+p],cwd=ROOT,stderr=subprocess.DEVNULL)
old=json.loads(original('state/processed_articles.json'));ledger=read('state/processed_articles.json');new=read('daily/2026-12-19/research/selected_articles.json');assert len(old)==644 and len(ledger)==647 and ledger[:644]==old and ledger[644:]==new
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
for x in read('daily/2026-12-19/pdf_validation.json')['pdfs']:
 p=ROOT/x['pdf'];b=p.read_bytes();doc=fitz.open(p);assert b.startswith(b'%PDF-') and sha(b)==x['sha256'] and len(b)==x['bytes'];assert len(doc)==len(PdfReader(p).pages)==x['pymupdf_pages']==x['pypdf_pages']==int(re.search(r'^Pages:\s+(\d+)',x['pdfinfo'],re.M)[1]);assert [len(z.get_text().strip()) for z in doc]==x['chars_per_page'] and all(x['chars_per_page']);pages+=len(doc);pdfbytes+=len(b)
assert pages==42 and pdfbytes==9415850
for x in new:assert sha((ROOT/x['pdf_path']).read_bytes())==x['pdf_sha256'] and (ROOT/x['note_path']).exists()
figures=[]
for name in ['geometry','beam','proton']:figures+=read(f'daily/2026-12-19/research/{name}_figure_manifest.json')
assert len(figures)==28
for x in figures:
 f=ROOT/x['image'];assert sha(f.read_bytes())==x['sha256'];doc=fitz.open(ROOT/x['pdf']);pix=doc[x['page_1based']-1].get_pixmap(matrix=fitz.Matrix(x['matrix'],x['matrix']),alpha=False);im=Image.open(f).convert('RGB');assert im.size==(pix.width,pix.height) and im.tobytes()==pix.samples
pres=read('daily/2026-12-19/research/index_rebuild_preservation.json')
for x in pres['existing_paper_pages_restored']:assert (ROOT/x['path']).read_bytes()==original(x['path']),x['path']
ar=read('daily/2026-12-19/research/arxiv_discovery.json');assert sum(len(x['items']) for x in ar)==800 and len({z['id'] for x in ar for z in x['items']})==765;assert sum(len(x['groups']) for x in ar)==33 and all(int(re.search(r'showing (\d+)',g['label'])[1])==g['actual'] for x in ar for g in x['groups']);assert all(z['abstract'] for x in ar for z in x['items'])
cr=read('daily/2026-12-19/research/crossref_discovery.json');assert sum(len(x['items']) for x in cr)==400 and len({z['DOI'].lower() for x in cr for z in x['items']})==324
assert '647' in (ROOT/'papers/README.md').read_text() and '[index.md](./2026-12-19/index.md)' in (ROOT/'daily/README.md').read_text()
report=R/'verification.json'
if not report.exists():report.write_text('{}\n')
paths=sorted(set(subprocess.check_output(['git','diff','--name-only','-z',base],cwd=ROOT).decode().split('\0')+subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0'))-{'','AGENTS.md'})
allowed={'INDEX.md','README.md','TODO.md','state/processed_articles.json','papers/README.md','daily/README.md'}
for p in paths:assert p in allowed or p.startswith(('categories/','daily/2026-12-19/','papers/10-1017-s0022377826102736/','papers/10-1103-dkkp-rdhv/','papers/arxiv-2612-27550/')),p
for p in paths:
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
 pattern=r'\]\(([^()\n<>]* [^()\n<>]*)\)';bare=set(re.findall(pattern,f.read_text()))
 if bare:
  try:oldtext=original(p).decode()
  except subprocess.CalledProcessError:oldtext=''
  assert bare<=set(re.findall(pattern,oldtext)),(p,bare-set(re.findall(pattern,oldtext)));legacy_bare+=len(bare)
subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
save(report,{'checked_at':datetime.now().astimezone().isoformat(),'status':'passed','completed_before':644,'completed_after':647,'old_objects_unchanged':644,'retry_count':96,'retry_file_byteexact':True,'fresh_nfkc_titles_unique':len(titles),'primary_and_explicit_samework_identifiers_unique':len(ids),'pdfs':3,'pages':pages,'pdf_bytes':pdfbytes,'source_images_pixel_and_sha_verified':len(figures),'unrelated_legacy_paper_pages_restored':pres['count'],'scope_files':len(paths),'markdown_files':sum(p.endswith('.md') for p in paths),'json_files':sum(p.endswith('.json') for p in paths),'ast_local_links_resolved':len(links),'math_nodes':mathnodes,'preexisting_bare_space_destinations_compared_to_base':legacy_bare,'all_new_destinations_parseable':True,'author_physics_not_rerun':True,'preexisting_agents_sha_preserved':True,'scope_paths':paths})
print('PASS',len(paths),'files',len(links),'links',mathnodes,'mathnodes',len(figures),'sourceimages')
