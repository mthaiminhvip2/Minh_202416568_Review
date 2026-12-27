from download import *
import datetime,hashlib,time,json,random,sys,collections
from urllib.parse import urlparse
A=Path('AUDIT')
root='1bzj5HR3ClX7OVLj4x3r8T1DaZcLrkc7S'
idx='1m4sTf6fwy9N-LhVYYQ2q1Ifh9w5bmboi'
stage=Path('SHARE_202416568')
def now():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def getpublic(u):
 for i in range(3):
  try:
   with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en;q=0.9','Cache-Control':'no-cache'}),timeout=23) as r:
    b=r.read(6000000)
    if r.status!=200 or 'accounts.google.' in r.url:raise ValueError('Login')
    return b,r.headers.get('content-type','')
  except Exception as e:
   if i==2:raise
   time.sleep((i+1)*4+random.random())
def getdir(id_,name):
 b,_=getpublic(folder+id_);doc=html.fromstring(b.decode('utf8'))
 title=doc.xpath('//title/text()')
 if not title or name+' - Google Drive' not in title[0]:raise ValueError((name,title))
 data={}
 for x in doc.xpath('//*[@data-id]'):
  k=x.get('data-id');v=x.text_content().strip()
  if re.fullmatch(r'[A-Za-z0-9_-]{28,45}',k) and v:data[k]=v
 names=collections.defaultdict(list)
 for k,n in data.items():names[n].append(k)
 print(now(),name,len(data),flush=True)
 return names
def verify(pair):
 rel,id_=pair
 p=stage/rel
 url='https://drive.google.com/file/d/'+id_+'/view'
 info={'url':url,'id':id_,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'ok':False}
 try:
  v,_=getpublic(url);d=html.fromstring(v.decode('utf8','ignore'))
  title=d.xpath('//title/text()');info['title']=title[0] if title else ''
  info['preview']=p.name in info['title']
  b,typ=getpublic(base+id_)
  info['download']=hashlib.sha256(b).hexdigest();info['same']=info['sha256']==info['download']
  info['ok']=info['same'] and info['preview']
  if not info['ok']:info['reason']=str((typ,len(b),info['title']))[:150]
 except Exception as e:info['reason']=str(e)[:140]
 info['at']=now();print(info['at'],rel,info['ok'],info.get('reason',''),flush=True)
 return rel,info
def main(tag,mode='update',*args):
 assert re.match(r'^\w+$',tag) and not (A/('drive-'+tag+'.json')).exists()
 state=A/'drive.json'
 old=json.loads(state.read_text('utf8')) if state.exists() else {'files':{},'dirs':{}}
 top=getdir(root,'Trần Thái Minh')
 assert top['Evidence_Index']==[idx]
 directories={'':{'id':root,'url':folder+root,'at':now(),'ok':True}}
 found={};missing=[]
 def walk(rel,id_):
  p=stage/rel;dic=getdir(id_,p.name)
  directories[rel]={'id':id_,'url':folder+id_,'at':now(),'ok':True,'n':len(dic)}
  if not p.is_dir():return
  for f in sorted(p.iterdir()):
   if len(dic.get(f.name,[]))!=1:
    missing.append(f.as_posix());print('Missing/ambiguous',f.name,len(dic.get(f.name,[])),flush=True);continue
   value=dic[f.name][0];sub=rel+'/'+f.name
   if f.is_dir():walk(sub,value)
   else:found[sub]=value
 for name in ['Evidence_Index','UR_SE_15','DR_SE_08']:
  if args and name not in args:continue
  if len(top[name])==1:walk(name,top[name][0])
  else:missing.append(name)
 todo=[]
 for rel,fid in found.items():
  prev=old['files'].get(rel,{})
  if mode in ('all','snapshot') or not prev.get('ok') or prev.get('id')!=fid or prev.get('sha256')!=hashlib.sha256((stage/rel).read_bytes()).hexdigest():todo.append((rel,fid))
 print('Verify',len(todo),'of',len(found),flush=True)
 old['dirs'].update(directories)
 def save():
  dest=A/('drive-'+tag+'.json');dest.write_text(json.dumps(old,ensure_ascii=False,indent=2),'utf8')
  if mode!='snapshot':state.write_bytes(dest.read_bytes())
 old.update({'at':now(),'missing':missing})
 save()
 with ThreadPoolExecutor(3) as pool:
  for rel,info in pool.map(verify,todo):
   old['files'][rel]=info;save()
 print('Verified',sum(v['ok'] for v in old['files'].values()),'/',len(old['files']),'missing',len(missing))
if __name__=='__main__':main(*sys.argv[1:])
