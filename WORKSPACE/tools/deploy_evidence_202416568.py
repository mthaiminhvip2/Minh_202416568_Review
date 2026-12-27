"""Read only public CI/deployment metadata for the two assigned repositories."""
from facts import *
import time,sys
from urllib.parse import urlsplit
from urllib.request import urlopen,Request
from urllib.error import HTTPError
def audit(label):
 assert re.fullmatch(r'[A-Z0-9]+',label)
 out=A/f'deploy-{label}.json'
 assert not out.exists()
 record={'time':now(),'repos':{},'scope':idn}
 seen=[]
 def fetch(repo,rel):
  if any(s.get('remaining') is not None and s['remaining']<4 for s in seen):return
  assert repo in GB.values() and rel.startswith('/') and '..' not in rel
  url='https://api.github.com/repos/'+repo.split('github.com/')[1]+rel
  for n in range(2):
   e=dict(at=now(),repo=repo,path=rel);seen.append(e)
   try:
    with urlopen(Request(url,headers={'User-Agent':'SE02-course-review','Accept':'application/vnd.github+json'}),timeout=12)as response:
     assert urlsplit(response.url).hostname=='api.github.com'
     e['status']=response.status
     if response.headers.get('x-ratelimit-remaining') is not None:e['remaining']=int(response.headers['x-ratelimit-remaining'])
     e['more']='rel="next"' in response.headers.get('Link','')
     data=json.loads(response.read(9000000))
    print(repo.split('/')[-1],rel,e['status'],len(data) if isinstance(data,list) else data.get('total_count',data.get('state')),flush=True)
    time.sleep(.65)
    return data
   except Exception as ex:
    e['status']=ex.code if isinstance(ex,HTTPError) else type(ex).__name__
    print('Access',rel,e['status'],flush=True)
    if e['status'] in [403,401,404,429,451] or n:break
    time.sleep(5)
 def fields(x,allowed):
  return {k:x.get(k)for k in allowed.split()}
 for key in ['U','D']:
  repo=GB[key]
  d={'url':repo,'statuses':{},'runs':[]};record['repos'][key]=d
  DEP=fetch(repo,'/deployments?per_page=100')
  d['deployments']=None if DEP is None else [fields(q,'id sha ref environment created_at updated_at') for q in DEP]
  RUN=fetch(repo,'/actions/runs?per_page=100')
  if RUN:
   d['total_runs']=RUN.get('total_count')
   d['runs']=[fields(q,'id name run_number head_branch head_sha conclusion created_at updated_at status event html_url')for q in RUN['workflow_runs']]
  for sh in ([version['U'],rev('U','124159d')]if key=='U'else [b,rev('D','09b7d63'),rev('D','bb662d0')]):
   assert re.fullmatch('[a-f0-9]{40}',sh)
   stat=fetch(repo,f'/commits/{sh}/status')
   if stat:
    assert stat['sha']==sh
    d['statuses'][sh]=[fields(q,'context state created_at updated_at') for q in stat['statuses']]
  record['http']=seen
  out.write_text(json.dumps(record,ensure_ascii=False,indent=2),'utf8')
 print('Saved',out,len(seen),'GET',flush=True)
if __name__=='__main__':audit(sys.argv[1])
