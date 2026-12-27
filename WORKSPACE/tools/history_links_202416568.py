"""Check supplemental references against Git and the public records in jobs-R50."""
from facts import *
from urlcheck_202416568 import check,work
import time,sys
def refs():
 j=js('jobs-R50')
 assert j['student']==idn and len(j['runs'])==6 and len(j['pr'])==4
 assert all(h['status']==200 for h in j['http'][-10:])
 assert all(not e['merged'] and e['merged_at']==None and e['state']=='closed' and e['body_same']for e in j['pr'].values())
 d=rev('D','09b7d63')
 urls={('PR'+n):e['html_url']for n,e in j['pr'].items()}
 for e in j['runs'].values():
  k=e['repo']
  key=k+('CD' if e['name']=='CD' else 'CI')+str(e['run_number'])
  assert e['conclusion']=='success' and e['event']=='push'
  assert rev(k,e['head_sha']+'^{commit}')==e['head_sha']
  if key!='UCI58':urls[key]=e['html_url']
 urls['Dfile']=GB['D']+'/blob/'+d+'/.github/workflows/deploy.yml#L118-L132'
 assert len(urls)==10
 return urls
def main(label):
 assert re.fullmatch(r'[A-Z][0-9]+',label)
 p=A/f'history-urls-{label}.json';assert not p.exists()
 d=js('jobs-R50')
 paths=['src/presentation/actions/staff.actions.ts','src/app/shipper/cod-settlement/page.tsx']
 summary={'time':now(),'student':idn,'links':{},'objects':{}}
 for rel in paths:
  ids={t:git('sources/git15','rev-parse',t+':'+rel) for t in [d['pr']['18']['base_sha'],rev('U','124159d'),u]}
  assert len(set(ids.values()))==1
  summary['objects'][rel]=ids
 print('Identical file objects at PR base, CI #58 and snapshot:',list(summary['objects']),flush=True)
 prev={json.loads(l)['url']for l in rd(A/'url-audit-M32.jsonl').splitlines()}
 for k,url in refs().items():
  assert url not in prev and url.startswith(GB['U']+'/' if k.startswith(('PR','U'))else GB['D']+'/')
  work[url]=['SE_15 history' if url.startswith(GB['U']+'/')else 'SE_08 CI/CD']
  row=check(url)
  if k.startswith('PR'):
   r=d['pr'][k[2:]]
   assert r['number']==int(k[2:]) and r['html_url']==url and len(r['head_sha'])==40
   row['local']='UR_PR_API_OK'
  summary['links'][k]=row
  print(k,row['status'],row['local'],row.get('title','')[:102],flush=True)
  p.write_text(json.dumps(summary,indent=1,ensure_ascii=False),'utf8')
  if row['status']=='HTTP_429':break
  time.sleep(1.15)
 assert len(summary['links'])==10 and all(v['status']=='HTTP_OK'for v in summary['links'].values())
def verified(label='R51'):
 data=js('history-urls-'+label)
 assert data['student']==idn and len(data['objects'])==2
 urls=refs();rows=data['links']
 assert urls=={k:r['url']for k,r in rows.items()}
 assert all(v['status']=='HTTP_OK'and v['code']==200 and v['host']=='github.com' and v['title'] and v['local']in ('CI','UR_PR_API_OK','GIT_PATH_OK') for v in rows.values())
 assert len(set(urls.values()))==10
 return rows
if __name__=='__main__':main(sys.argv[1])
