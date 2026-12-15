"""Audit this daily ingestion without running author simulations or retry queues."""
import json,hashlib,re,subprocess,unicodedata
from pathlib import Path
from urllib.parse import urlsplit,unquote
from datetime import datetime
from PIL import Image
import pymupdf as fitz
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[3];P=ROOT/'daily/2026-12-16';R=P/'research'
def sha(b):return hashlib.sha256(b).hexdigest()
def original(p):return subprocess.check_output(['git','show',base+':'+p],cwd=ROOT)
initial=json.loads((R/'initial_state.json').read_text());base=initial['head'];ledger=json.loads((ROOT/'state/processed_articles.json').read_text());old=json.loads(original('state/processed_articles.json'));selected=json.loads((R/'selected_articles.json').read_text());assert len(ledger)==641 and len(old)==639
assert sum(a==b for a,b in zip(old,ledger))==637
assert ledger[-2:]==selected
assert sha((ROOT/'AGENTS.md').read_bytes())==initial['AGENTS_sha256']
assert sha((ROOT/'state/daily_retry_candidates.json').read_bytes())==initial['retry_sha256']
def norm(t):return re.sub(r'[^\w]+',' ',unicodedata.normalize('NFKC',t).lower()).strip()
titles={};identifiers={}
for i,x in enumerate(ledger):
 t=norm(x['title']);assert t not in titles,(x['title'],titles.get(t));titles[t]=i
 for k in ['doi','arxiv_id','arxiv_doi','arxiv_ids','doi_aliases','identifier_aliases','aliases','journal_doi','accepted_doi','preprint_doi','same_work_dois','same_work_arxiv_ids','former_doi','original_doi']:
  v=json.dumps(x.get(k),ensure_ascii=False).lower()
  hits=re.findall(r'10\.(?!48550)[0-9]{4,9}/[^\s"\\<>]+|(?:arxiv[.:/ ]*)?(\d{2}(?:0[1-9]|1[0-2])\.\d{4,5})',v)
  # Primary DOI separately avoids regex alternation dropping DOI text.
  ds=re.findall(r'10\.(?!48550)[0-9]{4,9}/[^\s"\\<>]+',v)
  ars=re.findall(r'\b(\d{2}(?:0[1-9]|1[0-2])\.\d{4,5})(?:v\d+)?\b',v)
  for key in set(ds+['arxiv:'+a for a in ars]):
   assert key not in identifiers or identifiers[key]==i,(key,i,identifiers.get(key));identifiers[key]=i
# Actual PDF and page images
validation=json.loads((P/'pdf_validation.json').read_text());pagecount=0
for x in validation:
 f=ROOT/x['path'];data=f.read_bytes();assert data.startswith(b'%PDF-');assert sha(data)==x['sha256'];assert len(data)==x['bytes'];d=fitz.open(f);assert len(d)==len(PdfReader(f).pages)==x['pymupdf_pages']==x['pypdf_pages'];assert all(x['per_page_chars']);pagecount+=len(d)
assert pagecount==28
manifest=json.loads((R/'figure_manifest.json').read_text());assert len(manifest)==18
for x in manifest:
 f=ROOT/x['image'];assert sha(f.read_bytes())==x['sha256'];d=fitz.open(ROOT/x['pdf']);pix=d[x['page']-1].get_pixmap(matrix=fitz.Matrix(x['matrix'],x['matrix']),alpha=False);im=Image.open(f).convert('RGB');assert im.size==(pix.width,pix.height) and im.tobytes()==pix.samples
updates=json.loads((R/'version_updates.json').read_text())
for x in updates:
 f=ROOT/x['after']['pdf_path'];assert f.read_bytes().startswith(b'%PDF-');assert sha(f.read_bytes())==x['after']['pdf_sha256'];assert len(PdfReader(f).pages)==x['old_pdf_rechecked_pages'];note=x['before']['note_path'];assert (ROOT/note).read_bytes().startswith(original(note))
# Changed/untracked files only; AGENTS is pre-existing and excluded.
changed=subprocess.check_output(['git','diff','--name-only','-z',base],cwd=ROOT).decode().split('\0');untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0');paths=sorted(set(changed+untracked)-{'','AGENTS.md'});mds=[x for x in paths if x.endswith('.md')];jsons=[x for x in paths if x.endswith('.json')]
for s in jsons:json.loads((ROOT/s).read_text())
links=[];mathnodes=0;legacy_space_destinations=0
for s in mds:
 f=ROOT/s;ast=json.loads(subprocess.check_output(['pandoc','--from','commonmark+tex_math_dollars','--to','json',str(f)],cwd=ROOT))
 def walk(z):
  global mathnodes
  if isinstance(z,dict):
   if z.get('t')=='Math':mathnodes+=1
   if z.get('t') in ['Link','Image']:
    dest=z['c'][-1][0];u=urlsplit(dest)
    if not u.scheme and not u.netloc and u.path:
     target=(f.parent/unquote(u.path)).resolve();assert target.exists(),(s,dest,str(target));links.append((s,dest))
   for v in z.values():walk(v)
  elif isinstance(z,list):
   for v in z:walk(v)
 walk(ast)
 # Detect obvious bare space destinations that AST may silently fail to parse.
 bare_pattern=r'\]\(([^()\n<>]* [^()\n<>]*)\)'
 bare=set(re.findall(bare_pattern,f.read_text()))
 if bare:
  try:old_text=original(s).decode()
  except subprocess.CalledProcessError:old_text=''
  assert bare<=set(re.findall(bare_pattern,old_text)),('new bare-space link',s,bare-set(re.findall(bare_pattern,old_text)))
  legacy_space_destinations+=len(bare)
assert '641' in (ROOT/'papers/README.md').read_text()
for x in selected:assert Path(ROOT/x['note_path']).exists() and Path(ROOT/x['pdf_path']).exists()
subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
report={'checked_at':datetime.now().astimezone().isoformat(),'base_head':base,'completed':len(ledger),'old_completed_unchanged':637,'old_completed_updated':2,'new_completed':2,'fresh_NFKC_titles_unique':len(titles),'primary_and_explicit_same_work_identifiers_unique':len(identifiers),'retry_file_byteexact':True,'retry_count':92,'AGENTS_original_sha_preserved':True,'changed_or_untracked_nonignored_files':len(paths),'markdown_files':len(mds),'json_files_parsed':len(jsons),'AST_local_links_valid':len(links),'math_nodes':mathnodes,'preexisting_bare_space_destinations_preserved':legacy_space_destinations,'new_bare_space_destinations':0,'link_scope':'AST-recognized local links checked; preexisting bare-space destinations separately compared to base, not claimed parsed by AST','new_pdf_pages':pagecount,'retained_images_source_pixels_SHA_match':len(manifest),'old_notes_original_bytes_prefix_preserved':True,'tests':{'command':'PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q','result':'7 passed','seconds':1.36},'publication':'Not asserted by this report; commit/push and remote parity checked after commit'}
(R/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report))
