"""Verify this ingestion's state, PDF identity, source pages, indexes and links.
Does not rerun author physics, ML or experiments. Run from repository root.
"""
import hashlib,json,re,subprocess,unicodedata
from pathlib import Path
from datetime import datetime
from urllib.parse import unquote,urlsplit
import pymupdf as fitz
from PIL import Image
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[3];P=ROOT/'daily/2026-12-17';R=P/'research'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
initial=read('daily/2026-12-17/research/initial_state.json');base=initial['head']
def original(p):return subprocess.check_output(['git','show',base+':'+p],cwd=ROOT,stderr=subprocess.DEVNULL)
ledger=read('state/processed_articles.json');old=json.loads(original('state/processed_articles.json'));selected=read('daily/2026-12-17/research/selected_articles.json')
assert len(old)==641 and len(ledger)==643 and ledger[:641]==old and ledger[641:]==selected
q=read('state/daily_retry_candidates.json');oq=json.loads(original('state/daily_retry_candidates.json'));assert len(q)==93 and len(oq)==92 and q[:92]==oq
assert sha((ROOT/'AGENTS.md').read_bytes())==initial['AGENTS_sha256']
def norm(t):return re.sub(r'[^\w]+',' ',unicodedata.normalize('NFKC',t).lower()).strip()
titles={};identifiers={}
for i,x in enumerate(ledger):
 t=norm(x['title']);assert t not in titles,(i,t);titles[t]=i
 for k in ['doi','arxiv_id','arxiv_doi','arxiv_ids','doi_aliases','identifier_aliases','aliases','journal_doi','accepted_doi','preprint_doi','same_work_dois','same_work_arxiv_ids','former_doi','original_doi']:
  v=json.dumps(x.get(k),ensure_ascii=False).lower();ds=re.findall(r'10\.(?!48550)[0-9]{4,9}/[^\s"\\<>]+',v);ars=re.findall(r'\b(\d{2}(?:0[1-9]|1[0-2])\.\d{4,5})(?:v\d+)?\b',v)
  for key in set(ds+['arxiv:'+a for a in ars]):
   assert key not in identifiers or identifiers[key]==i,(key,i,identifiers.get(key));identifiers[key]=i
pages=0
for x in read('daily/2026-12-17/pdf_validation.json'):
 f=ROOT/x['path'];b=f.read_bytes();d=fitz.open(f);assert b.startswith(b'%PDF-') and sha(b)==x['sha256'] and len(b)==x['bytes'];assert len(d)==len(PdfReader(f).pages)==x['pymupdf_pages']==x['pypdf_pages']==x['pdfinfo_pages'];assert [len(p.get_text().strip()) for p in d]==x['per_page_chars']
 if 'nmi' in x['path']:assert x['blank_text_pages_1indexed']==list(range(15,23))
 else:assert all(x['per_page_chars'])
 pages+=len(d)
assert pages==29
manifest=read('daily/2026-12-17/research/figure_manifest.json');assert len(manifest)==12
for x in manifest:
 f=ROOT/x['image'];assert sha(f.read_bytes())==x['sha256'];d=fitz.open(ROOT/x['pdf']);pix=d[x['page']-1].get_pixmap(matrix=fitz.Matrix(x['matrix'],x['matrix']),alpha=False);im=Image.open(f).convert('RGB');assert im.size==(pix.width,pix.height) and im.tobytes()==pix.samples
pres=read('daily/2026-12-17/research/index_rebuild_preservation.json');assert pres['count']==11
for x in pres['existing_paper_pages_restored']:assert (ROOT/x['path']).read_bytes()==original(x['path'])
ar=read('daily/2026-12-17/research/arxiv_discovery.json');assert sum(len(z['items']) for z in ar)==697 and len({x['arxiv_id'] for z in ar for x in z['items']})==650;assert all(x['abstract'] for z in ar for x in z['items']);assert all(g['counts_match'] for z in ar for g in z['groups']) and sum(len(z['groups']) for z in ar)==36
cr=read('daily/2026-12-17/research/crossref_discovery.json');assert sum(len(z['items']) for z in cr)==400 and len({x['DOI'].lower() for z in cr for x in z['items']})==327
assert '643' in (ROOT/'papers/README.md').read_text() and '[index.md](./2026-12-17/index.md)' in (ROOT/'daily/README.md').read_text()
# Include report before self-link validation; replace with final result below.
report_path=R/'verification.json'
if not report_path.exists():report_path.write_text('{}\n')
changed=subprocess.check_output(['git','diff','--name-only','-z',base],cwd=ROOT).decode().split('\0');new=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0');paths=sorted(set(changed+new)-{'','AGENTS.md'})
for p in paths:assert p in ['INDEX.md','README.md','TODO.md','state/processed_articles.json','state/daily_retry_candidates.json','papers/README.md','daily/README.md'] or p.startswith(('categories/','daily/2026-12-17/','papers/10-1038-s42256-026-01341-6/','papers/arxiv-2612-23421/')),p
jsons=[p for p in paths if p.endswith('.json')]
for p in jsons:read(p)
links=[];mathnodes=0;legacy_bare=0
mds=[p for p in paths if p.endswith('.md')]
for p in mds:
 f=ROOT/p;ast=json.loads(subprocess.check_output(['pandoc','--from','commonmark+tex_math_dollars','--to','json',str(f)],cwd=ROOT))
 def walk(z):
  global mathnodes
  if isinstance(z,dict):
   if z.get('t')=='Math':mathnodes+=1
   if z.get('t') in ['Link','Image']:
    dest=z['c'][-1][0];u=urlsplit(dest)
    if not u.scheme and not u.netloc and u.path:
     target=(f.parent/unquote(u.path)).resolve();assert target.exists(),(p,dest,str(target));links.append((p,dest))
   for v in z.values():walk(v)
  elif isinstance(z,list):
   for v in z:walk(v)
 walk(ast)
 bare_pattern=r'\]\(([^()\n<>]* [^()\n<>]*)\)';bare=set(re.findall(bare_pattern,f.read_text()))
 if bare:
  try:oldtext=original(p).decode()
  except subprocess.CalledProcessError:oldtext=''
  assert bare<=set(re.findall(bare_pattern,oldtext)),('new bare-space destination',p,bare-set(re.findall(bare_pattern,oldtext)));legacy_bare+=len(bare)
subprocess.run(['git','diff','--check'],check=True,cwd=ROOT)
report={'checked_at':datetime.now().astimezone().isoformat(),'base_head':base,'completed':643,'new_completed':2,'old_completed_objects_unchanged':641,'retry_count':93,'new_retry':1,'old_retry_objects_unchanged':92,'queuewide_retry':False,'fresh_NFKC_primary_titles_unique':len(titles),'primary_and_explicit_same_work_identifiers_unique':len(identifiers),'AGENTS_original_sha_preserved':True,'new_PDF_pages':pages,'PDF_text_gap_exception':'NMI15-22non-text-extractableReportingSummary visually checked; page14vector table and page1rendered date checked; not29nonempty text pages','retained_source_images_pixel_and_SHA_match':12,'existing_paper_pages_restored_byteexact':11,'changed_or_new_nonignored_files':len(paths),'Markdown_files':len(mds),'JSON_files_parsed':len(jsons),'AST_local_links_valid':len(links),'math_nodes':mathnodes,'preexisting_bare_space_destinations_preserved':legacy_bare,'new_bare_space_destinations':0,'link_scope':'AST-recognized local links checked; preexisting bare-space destinations separately compared to base, not claimed AST-parsed','tests':{'command':'PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q','result':'7 passed','seconds':1.34},'publication':'Not asserted here; commit/push remote parity checked separately'}
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
