from pathlib import Path as P
from read import book,xml,rel,ZipFile,txt
from urllib.request import Request,urlopen
from datetime import datetime
from lxml import html
import hashlib,re,subprocess,json
from urllib.error import HTTPError
a=P("AUDIT")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dt():return datetime.now().astimezone().isoformat(timespec="seconds")
def git(repo,*args):return subprocess.check_output(["git","-C",repo,*args]).decode("utf8").strip()
v={}
for p in (next(P("../INPUT").glob("IT3180*.xlsx")),a/"T2-online.xlsx",next(P("../FINAL_OUTPUT").glob("*.xlsx"))):
 for n,r,fx,links,_ in book(p):
  if "Checklist" in n:
   url=re.search(r'HYPERLINK\("([^"]+)"',fx['A5']).group(1)
   v[p.name+' '+n+"!A5"]=url
assert len(v)==6 and len(set(v.values()))==1 and url.startswith('https://docs.google.com/spreadsheets/d/')
res=dict(time=dt(),references=v)
for p in (next(P("../INPUT").glob("*.docx")),P("sources/guide.docx")):
 with ZipFile(p) as z:
  links=[u for u in rel(z,"word/document.xml").values() if u.startswith("http")]
  paras=[txt(el) for el in xml(z,'word/document.xml').findall('.//{*}p') if "hướng dẫn riêng" in txt(el).lower()]
  res[p.name]={"hyperlinks":len(links),"para":paras,"links":links}
  print(p.name,len(paras),'đoạn nhắc hướng dẫn riêng, toàn tài liệu có',len(links),'link',list(set(x.split('/')[2] for x in links)))
def request(url):
 with urlopen(Request(url,headers={"User-Agent":"Mozilla/5.0","Cache-Control":"no-cache"}),timeout=14) as q:
  return q.status,q.url.split('/')[2],q.read(5000000)
try:
 code,host,raw=request(url)
 title=' '.join(html.fromstring(raw.decode('utf8','ignore')).xpath('//title/text()'))
 res['A5']=dict(at=dt(),url=url,status=code,host=host,title=title,ok=code==200 and '172880' in title and 'Checklist' in title and host=='docs.google.com')
except Exception as e:res['A5']=dict(at=dt(),url=url,status=getattr(e,'code',type(e).__name__),ok=False)
print('A5',res['A5'])
if res["A5"]["ok"]:
 try:
  code,host,raw=request('https://drive.google.com/uc?export=download&id='+url.split('/')[5])
  if raw[:2]==b'PK':
   import io
   rr=list(book(next(P('../FINAL_OUTPUT').glob('*.xlsx'))))
   nm,data,_,_,_=next(book(io.BytesIO(raw)))
   def label(r,n):return [str(r.get(n,{}).get(c+str(n),'')).strip() for c in 'AB']
   res['A5']['sheet']=nm
   res['A5']['sha']=hashlib.sha256(raw).hexdigest()
   res['A5']['matches']=[sum(label(data,i)==label(rr[s][1],i+5) for i in range(2,51)) for s in [3,6]]
   print(nm,res['A5']['matches'], 'ứng viên dòng 2..50')
 except Exception as e:print('A5 export',getattr(e,'code',type(e).__name__))
patch=next(P('SHARE_202416568/DR_SE_08/Code_Patches').glob('*.patch'))
assert sha(patch)=='690c72a098ff6ca5e7fedd3fefe3992eeeCbe9ed69fd4f7735522c5c1804a5d9'.lower()
for repo in ['run08','fix08','run15']:
 res[repo]=dict(head=git(repo,'rev-parse','HEAD'),tree=git(repo,'rev-parse','HEAD^{tree}'),status=git(repo,'status','--porcelain'))
 print(repo,res[repo])
assert res['run08']['head']==git('fix08','rev-parse','HEAD^')
assert git('fix08','diff','--name-only','HEAD^','HEAD')=='frontend/js/components/header.js'
assert res['run08']['tree']==git('sources/git08','rev-parse','bb662d04e9b9673e8765afcc195c103a25efaf49^{tree}')
for r,rev in [('run08',[]),('fix08',['--reverse'])]:
 git(r,'apply','--check',*rev,str(patch.resolve()))
 print('git apply',r,rev,'ok')
 res[r]['apply_check']=True
res['patch_sha256']=sha(patch)
with (a/'resume_sources15.json').open('x',encoding='utf8') as dst:json.dump(res,dst,ensure_ascii=False,indent=2)
