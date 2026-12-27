"""Compare selected public PR and Actions records with the assigned repositories and prior audit."""
from facts import *
from urllib.parse import urlsplit
from urllib.request import Request,urlopen
from urllib.error import HTTPError
import sys,time
def main(tag):
 assert re.fullmatch('R[0-9]+',tag)
 p=A/f'jobs-{tag}.json';assert not p.exists()
 report=dict(student=idn,time=now(),pr={},runs={},http=[])
 raw=js('deploy-R48')
 assert raw['scope']==idn
 def save():
  p.write_text(json.dumps(report,indent=1,ensure_ascii=False),'utf8')
 def get(k,path):
  repo=GB[k]
  u='https://api.github.com/repos/'+repo.split('github.com/')[1]+path
  for i in range(2):
   q={'time':now(),'url':u}
   try:
    assert not any(x.get('quota',50)<5 for x in report['http'])
    with urlopen(Request(u,headers={'User-Agent':'SE02-course-review','Accept':'application/vnd.github+json'}),timeout=16)as r:
     assert urlsplit(r.url).hostname=='api.github.com' and r.status==200
     q.update(status=r.status,quota=int(r.headers.get('x-ratelimit-remaining',50)))
     data=json.loads(r.read(2000000))
   except HTTPError as e:q['status']=e.code
   except Exception as e:q['status']=type(e).__name__
   report['http'].append(q);save()
   if q['status']==200:
    time.sleep(.7);return data
   print(k,path,q['status'],flush=True)
   if q['status'] in [401,403,404,429,451]or i:return
   time.sleep(5)
 for k,runs in [('D',[49309606041,49305298754,49309606395,51956941947]),('U',[49334315125,49344320816])]:
  for num in runs:
   ref=next(q for q in raw['repos'][k]['runs']if q['id']==num)
   out=get(k,f'/actions/runs/{num}/jobs?per_page=100')
   if not out:continue
   assert len(out['jobs'])==out['total_count']
   target=dict(repo=k,**ref,jobs=[])
   report['runs'][num]=target
   for j in out['jobs']:
    assert j['run_id']==num and j['head_sha']==ref['head_sha']
    result={x:j.get(x)for x in ['name','status','conclusion','started_at','completed_at']}
    result['steps']=[dict(name=x['name'],state=x['conclusion'],start=x['started_at'],end=x['completed_at'])for x in j['steps'] if not re.search('https?://|@|password|token|secret|[?&]key=',x['name'],re.I)]
    target['jobs'].append(result)
   print(k,num,ref['head_sha'][:8],[(j['name'],j['conclusion'])for j in target['jobs']],flush=True);save()
 prs={j['number']:j for j in json.loads(rd('sources/issues15.json'))}
 for num in [18,29,17,33]:
  ref=prs[num]
  pr=get('U',f'/pulls/{num}')
  if not pr:continue
  assert pr['base']['repo']['html_url']==GB['U'] and pr['number']==num
  assert pr['html_url']==ref['html_url']==GB['U']+'/pull/'+str(num)
  doc={x:pr[x]for x in ['number','title','state','created_at','closed_at','merged','merged_at','html_url','comments','review_comments','author_association']}
  doc.update(base=pr['base']['ref'],base_sha=pr['base']['sha'],head_sha=pr['head']['sha'],branch=pr['head']['ref'],via_fork=pr['head']['repo']is None or pr['head']['repo']['html_url']!=GB['U'],body_same=pr.get('body')==ref.get('body'))
  doc['ci']=[q['run_number']for q in raw['repos']['U']['runs'] if q['head_sha']==doc['head_sha']]
  doc['base_in_history']=git('sources/git15','rev-parse',doc['base_sha']+'^{commit}')==doc['base_sha']
  report['pr'][num]=doc
  print('PR',num,'base',doc['base_sha'][:9],'merged',pr['merged'],'CI',doc['ci'],'same description',doc['body_same'],flush=True);save()
 report['end']=now();save()
 print(len(report['runs']),'runs',len(report['pr']),'PR. Local audit only.')
if __name__=='__main__':main(sys.argv[1])
