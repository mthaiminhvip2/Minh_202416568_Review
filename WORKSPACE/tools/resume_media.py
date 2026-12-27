from pathlib import Path as P
from lxml import html
from urllib.parse import urlencode
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import datetime, json,re, time,shutil,hashlib
def fetch(url,**h):
 return urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0',**h}),timeout=105)
def retry(n):
 fid=list(json.loads(P('AUDIT/demo08-index.json').read_text('utf8')))[n]
 p=P(f'sources/demo08-{n}.mp4')
 if p.exists():return True
 old=p.with_suffix('.partial')
 pending=p.with_suffix('.resuming')
 if not pending.exists():shutil.copyfile(old,pending)
 for t in range(4):
  try:
   start=max(0,pending.stat().st_size-65536)
   u='https://drive.usercontent.google.com/download?export=download&id='+fid
   with fetch(u) as first:
    if 'html' in first.headers.get('content-type',''):
     h=html.fromstring(first.read().decode('utf8'))
     assert h.xpath('//title/text()')==['Google Drive - Virus scan warning']
     form=h.xpath('//form')[0]
     assert form.get('action')=='https://drive.usercontent.google.com/download' and form.fields['id']==fid
     u=form.get('action')+'?'+urlencode(form.form_values())
   with fetch(u, Range=f'bytes={start}-') as r:
    print(datetime.datetime.now().astimezone().isoformat(),n,start,r.status,r.headers.get('Content-Range'),r.headers.get('content-type'),flush=True)
    assert 'html' not in r.headers.get('content-type','')
    if r.status==206:
     b,e,total=map(int,re.search(r'bytes (\d+)-(\d+)/(\d+)',r.headers['Content-Range']).groups())
     assert b==start and e+1==total
    else:
     assert r.status==200
     start=0
     total=int(r.headers.get('Content-Length',0))
    with pending.open('rb') as f:
     f.seek(start)
     while data:=f.read(256*1024):assert data==r.read(len(data)),'source changed'
    with pending.open('ab') as f:
     while data:=r.read(256*1024):f.write(data)
    if total:assert pending.stat().st_size==total
    with pending.open('rb') as f:assert f.read(32)[4:8]==b'ftyp'
    pending.rename(p)
    print(p.name,p.stat().st_size,r.headers.get('Last-Modified'),hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),flush=True)
    return True
  except Exception as exc:
   print(n,t,type(exc).__name__,str(exc)[:75],flush=True)
   if t<3:time.sleep([18,55,105][t])
 return False
with ThreadPoolExecutor(2) as pool:results=list(pool.map(retry,[0,3]))
assert all(results)
