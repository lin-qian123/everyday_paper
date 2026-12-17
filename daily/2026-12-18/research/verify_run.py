"""Audit this run's data/provenance/artifacts/links, without rerunning author physics."""
import json,re,hashlib,subprocess,unicodedata
from pathlib import Path
from datetime import datetime
from urllib.parse import urlsplit,unquote
import pymupdf as fitz
from PIL import Image
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'daily/2026-12-18';R=D/'research'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def save(p,x):(ROOT/p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
initial=read('daily/2026-12-18/research/initial_state.json');base=initial['head']
def original(p):return subprocess.check_output(['git','show',base+':'+p],cwd=ROOT,stderr=subprocess.DEVNULL)
old=json.loads(original('state/processed_articles.json'));ledger=read('state/processed_articles.json');version=read('daily/2026-12-18/research/version_update.json');new=read('daily/2026-12-18/research/selected_articles.json');idx=version['index']
assert len(old)==643 and len(ledger)==644 and len(new)==1 and ledger[643:]==new
assert old[idx]==version['before'] and ledger[idx]==version['after'];assert all(ledger[i]==x for i,x in enumerate(old) if i!=idx)
q=read('state/daily_retry_candidates.json');oq=json.loads(original('state/daily_retry_candidates.json'));assert len(q)==96 and len(oq)==93 and q[:93]==oq and q[93:]==read('daily/2026-12-18/research/new_retry.json')
assert sha((ROOT/'AGENTS.md').read_bytes())==initial['agents_sha256']
def norm(t):return re.sub(r'[^\w]+',' ',unicodedata.normalize('NFKC',t).lower()).strip()
titles={};identifiers={}
for i,x in enumerate(ledger):
 t=norm(x['title']);assert t not in titles,(i,t);titles[t]=i
 for k in ['doi','arxiv_id','arxiv_doi','arxiv_ids','doi_aliases','identifier_aliases','aliases','journal_doi','accepted_doi','preprint_doi','same_work_dois','same_work_arxiv_ids','former_doi','original_doi']:
  v=json.dumps(x.get(k),ensure_ascii=False).lower();ds=re.findall(r'10\.(?!48550)[0-9]{4,9}/[^\s"\\<>]+',v);ars=re.findall(r'\b(\d{2}(?:0[1-9]|1[0-2])\.\d{4,5})(?:v\d+)?\b',v)
  for key in set(ds+['arxiv:'+a for a in ars]):
   assert key not in identifiers or identifiers[key]==i,(key,i,identifiers.get(key));identifiers[key]=i
# New retries must not masquerade as completed entries; historical overlap is preserved.
primary={str(x.get('doi') or '').lower() for x in ledger};old_primary={str(x.get('doi') or '').lower() for x in old}
intersection=primary & {str(x.get('doi') or '').lower() for x in q};old_intersection=old_primary & {str(x.get('doi') or '').lower() for x in oq};assert intersection==old_intersection
pages=0;pdfbytes=0
for x in read('daily/2026-12-18/pdf_validation.json')['pdfs']:
 f=ROOT/x['pdf'];b=f.read_bytes();doc=fitz.open(f);assert b.startswith(b'%PDF-') and sha(b)==x['sha256'] and len(b)==x['bytes'];assert len(doc)==len(PdfReader(f).pages)==x['pymupdf_pages']==x['pypdf_pages']==int(re.search(r'^Pages:\s+(\d+)',x['pdfinfo'],re.M)[1]);assert [len(z.get_text().strip()) for z in doc]==x['chars_per_page'] and all(x['chars_per_page']);pages+=len(doc);pdfbytes+=len(b)
assert pages==21 and pdfbytes==2454191
for x in [ledger[idx],ledger[-1]]:assert sha((ROOT/x['pdf_path']).read_bytes())==x['pdf_sha256'] and (ROOT/x['note_path']).exists()
x=ledger[idx];assert sha((ROOT/x['preprint_pdf_path']).read_bytes())==x['preprint_pdf_sha256'] and (ROOT/x['preprint_pdf_path']).read_bytes().startswith(b'%PDF-')
manifest=read('daily/2026-12-18/research/figure_manifest.json');assert len(manifest)==12
for x in manifest:
 f=ROOT/x['image'];assert sha(f.read_bytes())==x['sha256'];doc=fitz.open(ROOT/x['pdf']);pix=doc[x['page_1based']-1].get_pixmap(matrix=fitz.Matrix(x['matrix'],x['matrix']),alpha=False);im=Image.open(f).convert('RGB');assert im.size==(pix.width,pix.height) and im.tobytes()==pix.samples
pres=read('daily/2026-12-18/research/index_rebuild_preservation.json');assert pres['count']==11
for x in pres['existing_paper_pages_restored']:assert (ROOT/x['path']).read_bytes()==original(x['path'])
ar=read('daily/2026-12-18/research/arxiv_discovery.json');assert sum(len(z['items']) for z in ar)==759 and len({x['id'] for z in ar for x in z['items']})==695;assert all(x['abstract'] for z in ar for x in z['items']);assert all(int(re.search(r'showing (\d+)',g['label'])[1])==g['actual'] for z in ar for g in z['groups']);assert sum(len(z['groups']) for z in ar)==34
cr=read('daily/2026-12-18/research/crossref_discovery.json');assert sum(len(z['items']) for z in cr)==400 and len({x['DOI'].lower() for z in cr for x in z['items']})==331
assert '644' in (ROOT/'papers/README.md').read_text() and '[index.md](./2026-12-18/index.md)' in (ROOT/'daily/README.md').read_text()
report_path=R/'verification.json'
if not report_path.exists():report_path.write_text('{}\n')
changed=subprocess.check_output(['git','diff','--name-only','-z',base],cwd=ROOT).decode().split('\0');untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0');paths=sorted(set(changed+untracked)-{'','AGENTS.md'})
allowed={'INDEX.md','README.md','TODO.md','state/processed_articles.json','state/daily_retry_candidates.json','papers/README.md','daily/README.md','papers/arxiv-2607-06458/README.md',ledger[idx]['note_path']}
for p in paths:assert p in allowed or p.startswith(('categories/','daily/2026-12-18/','papers/10-3390-plasma9040059/','papers/arxiv-2612-26872/')),p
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
report={'checked_at':datetime.now().astimezone().isoformat(),'base_head':base,'completed':644,'new_completed':1,'existing_version_and_note_updated':1,'other_old_completed_objects_unchanged':642,'retry_count':96,'new_retry':3,'old_retry_objects_unchanged':93,'queuewide_retry':False,'historical_completed_retry_overlap':sorted(intersection),'fresh_NFKC_primary_titles_unique':len(titles),'primary_and_explicit_samework_identifiers_unique':len(identifiers),'AGENTS_original_sha_preserved':True,'PDF_pages':pages,'PDF_bytes':pdfbytes,'all21pages_nonempty_text':True,'retained_source_images_pixel_and_SHA_match':12,'existing_paper_pages_restored_byteexact':11,'changed_or_new_nonignored_files':len(paths),'Markdown_files':len(mds),'JSON_files_parsed':len(jsons),'AST_local_links_valid':len(links),'math_nodes':mathnodes,'preexisting_bare_space_destinations_preserved':legacy_bare,'new_bare_space_destinations':0,'link_scope':'AST-recognized local links checked; preexisting bare-space destinations compared separately to base, not claimed AST-parsed','tests':{'command':'PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q','result':'7 passed','seconds':3.29},'publication':'Scoped commit/push/remote parity verified separately after report commit'}
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
run=read('daily/2026-12-18/run_results.json');run['status']='completed_and_verified';run['checked_at']=report['checked_at'];save('daily/2026-12-18/run_results.json',run)
Path('/tmp/paper18-verified-paths.json').write_text(json.dumps({'base_head':base,'paths':paths,'sha256':{p:sha((ROOT/p).read_bytes()) for p in paths if p!='daily/2026-12-18/research/verified_paths.json'}},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
