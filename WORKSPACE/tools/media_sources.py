from pathlib import Path
from lxml import html
from urllib.request import Request,urlopen
from urllib.parse import urlencode
import sys,json,re,datetime,shutil
from concurrent.futures import ThreadPoolExecutor
d=Path('sources')
def fetch(u):
 return urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=45)
def dl(pair):
 dest,fid=pair;p=d/dest
 if p.exists():print('exists',dest);return
 url='https://drive.usercontent.google.com/download?export=download&id='+fid
 try:
  r=fetch(url)
  if 'html' in r.headers.get('content-type','') and dest.endswith('.mp4'):
   h=html.fromstring(r.read().decode('utf8'))
   assert h.xpath('//title/text()')==['Google Drive - Virus scan warning']
   form=h.xpath('//form')[0]
   assert form.get('action')=='https://drive.usercontent.google.com/download' and form.fields['id']==fid
   assert 'is too large for Google to scan' in h.text_content() and '.mp4' in h.text_content()
   print(dest,'Drive file exceeds online scan size • data only',flush=True)
   r=fetch(form.get('action')+'?'+urlencode(form.form_values()))
  typ=r.headers.get('content-type','')
  assert 'text/html' not in typ
  b=r.read(4096)
  if dest.endswith('.mp4'):assert b[4:8]==b'ftyp'
  else:assert b'@startuml' in b
  with p.with_suffix('.partial').open('wb') as f:
   f.write(b);shutil.copyfileobj(r,f,1024*256)
  if r.headers.get('Content-Length'):assert p.with_suffix('.partial').stat().st_size==int(r.headers.get('Content-Length'))
  p.with_suffix('.partial').rename(p)
  print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'),fid,dest,p.stat().st_size,r.headers.get('Last-Modified'),flush=True)
 except Exception as e:print(dest,type(e).__name__,str(e)[:70],flush=True)
items=[]
for line in Path('AUDIT/extraSources.log').read_text('utf8').splitlines():
 if 'folder15-0' in line:
  for k,v in json.loads(line)[-1].items():
   if v[:4] in ['UC09','UC10','UC15','UC16','UC17','UC18','UC22','UC23']:items.append((v[:4]+'.puml',k))
if shutil.disk_usage('.').free>6_000_000_000:
 vids=list(json.load(open('AUDIT/demo08-index.json',encoding='utf8')))
 for n in [1,2,3,0]:items.append((f'demo08-{n}.mp4',vids[n]))
with ThreadPoolExecutor(2) as pool:list(pool.map(dl,items))