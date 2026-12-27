from facts import *
from urllib.parse import urlsplit,unquote,urldefrag
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
from lxml import html
from collections import Counter,defaultdict
import time,sys
payload=js('RR_PENDING_SYNC_202416568')
work=defaultdict(list)
for k in 'UD':
 for pub,p in [(False,FINAL/DOC[k]),(True,root/ROLE[k]/DOC[k])]:
  for v in re.findall(r'\]\((https?://[^)\n]+)\)',rd(p)):work[v].append(k+('P' if pub else 'L'))
for v in re.findall(r'\]\((https?://[^)\n]+)\)',rd(root/'Evidence_Index/EVIDENCE_MANIFEST.md')):work[v].append('index')
for sh,data in payload['sheets'].items():
 for cell,val in data.items():
  if type(val)==dict and 'url' in val:work[val['url']].append(sh+'!'+cell)
if __name__=='__main__' and sys.argv[1].startswith('M'):
 # Include the links already present in the template, as well as the staged input.
 for sh,rows,links,*_ in book(FINAL/(RR+'.xlsx')):
  for cell,url in links.items():
   if not url:continue
   m=re.match(r'=?HYPERLINK\("(https://[^"]+)"',url,re.I)
   if m:url=m[1]
   if url.startswith('https://'):work[url].append('xlsx '+sh+'!'+cell)
for arr in payload['allLinks'].values():
 for item in arr:
  for addr,url in item['links']:work[url].append('source '+addr)
for url in list(dirs.values())+list(files.values()):work[url].append('Evidence')
done=set(files.values())|set(dirs.values())
def local(url):
 if not url.startswith('https://github.com/'):return
 repo='sources/git'+('15' if url.startswith(GB['U']) else '08')
 assert any(url.startswith(v) for v in GB.values())
 x=urlsplit(url)
 parts=unquote(x.path).split('/')[3:]
 if not parts:return 'REPOSITORY'
 if parts[0] in ('blob','tree'):
  ref=parts[1]
  if ref=='main':ref='origin/main'
  commit=git(repo,'rev-parse',ref+'^{commit}')
  if len(parts)>2:
   path='/'.join(parts[2:]).rstrip('/')
   typ=git(repo,'cat-file','-t',commit+':'+path)
   if typ!=parts[0]:return 'TYPE_'+typ
   if x.fragment and re.fullmatch(r'L[0-9]+(?:-L[0-9]+)?',x.fragment):
    ln=max(int(n)for n in re.findall('[0-9]+',x.fragment))
    if ln>len(git(repo,'show',commit+':'+path).splitlines()):return 'MISSING_LINE'
  return 'GIT_PATH_OK'
 if parts[0]=='commit':
  return 'GIT_COMMIT_OK' if len(git(repo,'rev-parse',parts[1]+'^{commit}'))==40 else 'COMMIT_MISSING'
 if parts[0]=='pull':return 'PR_OK' if int(parts[1])in DPR else 'PR_OTHER'
 return 'CI'
def check(url):
 x=urlsplit(url)
 assert x.scheme=='https' and x.hostname in ['github.com','docs.google.com','drive.google.com','it3180-project.onrender.com','husteduvn.sharepoint.com','claude.ai','www.plantuml.com']
 item=dict(url=url,refs=work[url],at=now(),history=[])
 try:item['local']=local(url)
 except Exception as ex:item['local']='LOCAL_ERROR_'+type(ex).__name__
 if url in done:
  item['status']='DRIVE_AUDIT'
  return item
 for i in range(2):
  try:
   req=Request(urldefrag(url)[0],headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en;q=0.9'})
   with urlopen(req,timeout=16)as res:
    host=urlsplit(res.url).hostname
    mime=res.headers.get_content_type()
    item.update(host=host,code=res.status,mime=mime)
    body=res.read(295000)
    title=''
    if 'html' in mime:
     tree=html.fromstring(body.decode('utf8','ignore'))
     title=' '.join(tree.xpath('//title/text()')).strip()
     if host not in ['claude.ai','husteduvn.sharepoint.com']:item['title']=title[:148]
    item['history'].append(res.status)
    if host in ('login.microsoftonline.com','accounts.google.com') or re.search(r'/(?:login|sign_in|signin|accessdenied)(?:[./?]|$)',res.url,re.I) or re.search(r'Sign in to|Access denied|You need access|Request access|Sign in - Google|Just a moment|Page not found|Too many requests',title,re.I) or x.hostname in ['claude.ai','husteduvn.sharepoint.com']:item['status']='AUTH_OR_CHECK'
    elif res.status==200 and (title or 'html' not in mime) and body:item['status']='HTTP_OK'
    else:item['status']='CHECK'
    break
  except Exception as ex:
   code=ex.code if isinstance(ex,HTTPError)else type(ex).__name__
   item['history'].append(code);item['status']='HTTP_'+str(code)
   if code in [401,403,404,410,429,451] or i:break
   time.sleep(5)
 item['at']=now()
 return item
def main():
 label=sys.argv[1]
 assert re.fullmatch('[a-zA-Z0-9]+',label)
 outfile=A/('url-audit-'+label+'.jsonl')
 wanted=set(work)-done
 if len(sys.argv)>2:
  prev=[json.loads(q) for q in rd(A/('url-audit-'+sys.argv[2]+'.jsonl')).splitlines()]
  wanted-={v['url'] for v in prev if v.get('status')in ['HTTP_OK','AUTH_OR_CHECK']}
 print('Unique',len(work),'Drive audit',len(done),'external',len(wanted),'hosts',Counter(urlsplit(v).hostname for v in wanted),flush=True)
 def job(stream):
  rate=0
  for url in stream:
   if rate>=2:return
   it=check(url)
   if it['status']=='HTTP_429':rate+=1
   yield it
   time.sleep(1.1 if 'github.com/' in url else .55)
 def do(stream):
  for it in job(stream):
   with guard:
    out.write(json.dumps(it,ensure_ascii=False)+'\n');out.flush()
    stats[it['status']]+=1
    if sum(stats.values())%20==0 or it['status']!='HTTP_OK':print(now(),sum(stats.values()),it['refs'][0],it['local'],it['status'],flush=True)
 import threading
 guard=threading.Lock();stats=Counter()
 with outfile.open('x',encoding='utf8')as out, ThreadPoolExecutor(2)as pool:
  list(pool.map(do,[[v for v in sorted(wanted)if ('github.com/'in v)==flag]for flag in [False,True]]))
 print('End',len(wanted),stats,flush=True)
if __name__=='__main__':main()
