from facts import *
from download import files as src,folder,base,html
from drive_audit import getpublic
from concurrent.futures import ThreadPoolExecutor
import sys,io
label=sys.argv[1]
assert re.fullmatch(r'[a-zA-Z0-9]+',label) and not (A/('recheck-'+label+'.json')).exists()
def check(pair):
 k,url=pair
 res={'time':now(),'key':k}
 try:
  if k.startswith('git'):
   t=subprocess.check_output(['git','-c','credential.interactive=never','ls-remote',url,'HEAD','refs/heads/*','refs/tags/*'],timeout=32,encoding='utf8')
   prior={s for s in rd(A/('refs'+k[3:]+'.txt')).splitlines() if s.endswith('HEAD') or 'refs/heads/' in s or 'refs/tags/' in s}
   res.update(head=t.splitlines()[0].split()[0],delta=sorted(prior ^ set(t.splitlines())),tags=[s for s in t.splitlines() if 'refs/tags/' in s])
  else:
   if not url.startswith('https://'):url=base+url
   data,mime=getpublic(url)
   if k.endswith(('docx','xlsx')):
    digest=hashlib.sha256(data).hexdigest()
    assert ZipFile(io.BytesIO(data)).testzip() is None
    same=digest==sha(P('sources')/k)
    res.update(same=same,digest=digest)
    if not same:
     p=A/(label+'-'+k);p.write_bytes(data)
     if k=='online.xlsx':
      ts=list(book(p))
      res['template']=len(ts)==7 and ts[0][1][13]['A13']==idn and all(dict(list(t[1].items())[:6])==dict(list(z[1].items())[:6]) for t,z in zip(ts[1:],tab[1:]))
   else:
    doc=html.fromstring(data.decode('utf8','ignore'))
    res['title']=doc.xpath('//title/text()')[:1]
    if k=='n2':res['mine']=[x.get('data-id') for x in doc.xpath('//*[@data-id]') if '202416568' in x.text_content()]
    if k in ['f08','f15','lib']:
     res['items']=sorted(set(x.text_content().strip()[:110] for x in doc.xpath('//*[@data-id]') if k!='lib' or re.search(r'Nhóm (8|15)\b|hướng dẫn|kiến trúc|đóng góp|Github|thông báo',x.text_content(),re.I)))
  res['ok']=True
 except Exception as e:res.update(ok=False,error=str(e)[:130])
 print(k,str(res)[:420],flush=True);return res
tasks={**src,'git15':GB['U'],'git08':GB['D'],'n2':group}
with ThreadPoolExecutor(3) as pool:put('recheck-'+label,list(pool.map(check,tasks.items())))
