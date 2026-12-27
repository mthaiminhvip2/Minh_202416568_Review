from pathlib import Path
from urllib.request import urlopen,Request
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from datetime import datetime
from lxml import html
import json,subprocess,io,os,sys,time
d=Path('sources'); a=Path('AUDIT')
repos={'08':'DevVoid-echoi/group_8_software_engineering','15':'love2206nm/IT3180_Project'}
def git(team,*args):return subprocess.check_output(['git','-C','run'+team,*args])
ts=lambda:datetime.now().astimezone().isoformat(timespec='seconds')
def request(url):return urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=22)
def get(it):
 k,url=it; pdf=False
 p=d/k
 if p.exists():return k+' exists'
 try:
  with request(url) as f:
   kind=f.headers.get('Content-Type','');r=[ts(),k,f.status,kind,f.headers.get('Last-Modified'),f.headers.get('X-RateLimit-Remaining')]
   if k.endswith('json'):
    data=json.loads(f.read());r.append(len(data))
    if 'review' in k:data=[dict(login=x['user']['login'],state=x['state'],submitted_at=x['submitted_at'],commit_id=x['commit_id']) for x in data]
    p.write_text(json.dumps(data,ensure_ascii=False),'utf8')
   elif k.endswith('mp4'):
    if 'video/' not in kind and 'octet-stream' not in kind:r.append('HTML gate');return r
    with p.with_suffix('.part').open('wb') as stream:
     while b:=f.read(512*1024):stream.write(b)
    if f.headers.get('Content-length'):assert int(f.headers['Content-length'])==p.with_suffix('.part').stat().st_size
    p.with_suffix('.part').rename(p);r.append(p.stat().st_size)
   elif 'folder' in k:
    doc=html.fromstring(f.read().decode('utf8','replace'))
    entries={x.get('data-id'):x.text_content()[:110] for x in doc.xpath('//*[@data-id]') if not x.get('data-id').startswith('_')};r.append(entries)
   return r
 except Exception as e:return [ts(),k,str(e)]
items={}
for team,repo in repos.items():
 for kind in ['releases','tags']:
  items[kind+team+'.json']=f'https://api.github.com/repos/{repo}/{kind}'
prs=json.loads((d/'PRs.json').read_text('utf8'))
for pr in prs:
 n=pr['number'];key='review08-'+str(n)+'.json'
 items[key]=pr['url']+'/reviews?per_page=100'
 if n in (9,11,18,7) and pr['merged_at']:
  commit=pr['merge_commit_sha']
  assert git('08','rev-parse',commit).decode().strip()==commit
  (a/f'PR{n}.diff').write_bytes(git('08','diff',commit+'^1',commit,'--','backend/app','frontend/js','database','frontend/pages'))
  (a/f'PR{n}.stat').write_bytes(git('08','diff','--stat',commit+'^1',commit))
for r in map(json.loads,(a/'links.jsonl').read_text('utf8').splitlines()):
 if r[0]=='08v2-0-O55':
  (a/'demo08-index.json').write_text(json.dumps(r[7],ensure_ascii=False),'utf8')
  for i,z in enumerate(r[7]):items['demo08-'+str(i)+'.mp4']='https://drive.usercontent.google.com/download?export=download&id='+z
 if r[0]=='15-0-O8':
  for i,z in enumerate(r[7]):items['folder15-'+str(i)]='https://drive.google.com/drive/folders/'+z
if sys.argv[-1]=='retry':items={k:u for k,u in items.items() if not (d/k).exists()}
with ThreadPoolExecutor(3) as pool:
 for row in pool.map(get,items.items()):print(json.dumps(row,ensure_ascii=False),flush=True)