"""Rà thời điểm, phạm vi hai bản đã đo và tham chiếu kỹ thuật. Chỉ đọc kho đã sao chép."""
from facts import *
import urllib.request
import sys
label=sys.argv[1]
assert label.isalnum() and not (A/('timeline-'+label+'.json')).exists()
def git(d,*args):
 return subprocess.check_output(['git','-c','core.quotepath=false','-C',str(d),*args],encoding='utf8').strip()
def objtree(d,c):
 return {l.split('\t',1)[1]:l.split('\t',1)[0] for l in git(d,'ls-tree','-r',c).splitlines()}
def status(c):return (c['sha'],c['at'],c['tree'])
refs={x['key']:x for x in js('recheck-T29')}
assert len(refs)==12 and all(v['ok'] for v in refs.values())
assert all(refs[s]['same'] for s in ['08.xlsx','08v2.xlsx','15.xlsx','guide.docx']) and refs['online.xlsx']['template']
assert not refs['n2']['mine']
cut='2026-12-14T23:59:59+07:00'
summary={'student':idn,'at':now(),'deadline':'2026-12-14 23:59 +07:00','rule':'First parent on retrieved main by committer time. Not a release identifier or proof of push time.','teams':['1796093901396','1797843535839','1797300370014','1797295291263','1797308327275','1798015140012','1797935705449','1798024252827','1798031015440','1798206097341']}
for s in ['15','08']:
 d=P('sources/git'+s)
 def g(*args):return git(d,*args)
 def commitinfo(c):
  h,t,tree=g('show','--no-patch','--format=%H %cI %T',c).split()
  return {'sha':h,'at':t,'tree':tree}
 live=refs['git'+s]
 assert not live['delta'] and not live['tags'] and g('rev-parse','HEAD')==live['head']==g('rev-parse','origin/main')
 at=g('rev-list','--first-parent','-1','--before='+cut,'origin/main')
 current=live['head']
 checked=git('run'+s,'rev-parse','HEAD')
 assert checked==js('reconcile')[s]['commit']
 assert not git('run'+s,'status','--porcelain')
 alt='origin/sprint3/final-submission' if s=='15' else 'origin/deploy'
 b0,b1,b2,ba=[objtree(d,c)for c in [at,current,checked,alt]]
 def delta(x,y):return sorted([p for p in set(x)|set(y) if x.get(p)!=y.get(p)])
 events=[commitinfo(h) for h in g('rev-list','--reverse','--first-parent',at+'..'+current).splitlines()]
 assert all(dt.datetime.fromisoformat(v['at'])>dt.datetime.fromisoformat(cut) for v in events)
 meta={'by_cutoff':commitinfo(at),'checked':commitinfo(checked),'current':commitinfo(current),'after':events,'changed_since_cutoff':delta(b0,b1),'blob_count_cutoff':len(b0),'blob_count_checked':len(b2),'changed_checked_vs_cutoff':delta(b0,b2),'alternative_ref':alt,'alternative_tip':commitinfo(alt),'alternative_merge_base':g('merge-base',alt,checked),'alternative_delta':delta(b2,ba),'tags':live['tags'],'version':['NOT PROVIDED','AMBIGUOUS']}
 if s=='15':
  assert at=='124159d3c20c32dbb40adfafe7fddf1a668d56c0' and current==checked and delta(b0,b1)==['docs/product-vision.md'] and len(b0)==465 and len(b1)==466
  assert g('rev-list','--count',checked+'..'+alt)=='0'
  meta['product_vision_is_late_document']=True
 else:
  assert checked==at=='2f6260ba6b6f9f1749ac702234a8c35f2227d2f0' and b0==b1==b2 and len(b0)==248
  assert len(events)==2 and events[0]['sha'].startswith('4bf6b48')
  assert delta(b0,objtree(d,events[0]['sha']))==['frontend/js/components/header.js']
  assert len(meta['alternative_delta'])==7
  assert not any(n.startswith(('frontend/','backend/','database/','tests/')) for n in meta['alternative_delta'])
  assert sum(n.startswith(('frontend/','backend/','database/','tests/')) for n in b2)>0
  meta['common_code_and_test_files_deploy_vs_checked']=sum(n.startswith(('frontend/','backend/','database/','tests/')) for n in b2)
 summary[s]=meta
 print('SE_'+s,status(meta['by_cutoff']),len(b0),len(b2),'tracked paths, checked delta',delta(b0,b2),flush=True)
# Đối chiếu các đường gọi với mã đã xác định đúng cây
d='run08'
tracked=git(d,'ls-files').splitlines()
evidence={}
def checkfile(n,pairs):
 src=git(d,'show','HEAD:'+n).splitlines()
 for i,needle in pairs:
  assert needle in src[i-1],(n,i,needle)
 evidence[n]={'git_blob':git(d,'rev-parse','HEAD:'+n),'lines':dict(pairs)}
checkfile('frontend/js/pages/post-requests.js',[(68,'await acceptRequest')])
checkfile('frontend/js/api/requests.api.js',[(11,'/accept')])
checkfile('backend/app/receive_requests/router.py',[(54,'router.patch'),(57,'service.accept_request')])
checkfile('backend/app/receive_requests/service.py',[(126,'transaction'),(127,'lock=True'),(132,'set_accepted'),(133,'reserved'),(134,'handovers_repo.create')])
checkfile('frontend/js/pages/handover.js',[(181,'finish(completeHandover')])
checkfile('frontend/js/api/handovers.api.js',[(10,'/complete')])
checkfile('backend/app/handovers/router.py',[(47,'router.patch'),(50,'service.complete_handover')])
checkfile('backend/app/handovers/service.py',[(114,'posts_repo.lock'),(115,'repository.lock'),(121,'accepted'),(126,'transaction'),(128,'giver_id'),(133,'conn.execute'),(138,'completed'),(139,'given'),(140,'reject_all_pending')])
checkfile('backend/app/handovers/repository.py',[(31,'FOR UPDATE')])
checkfile('frontend/js/components/header.js',[(118,'page: 1, limit: 12'),(137,'catch(() => {})'),(141,'location.href'),(167,'30000')])
checkfile('frontend/js/api/notifications.js',[(7,'fetch('),(16,'403'),(19,'401'),(38,'/notifications?'),(42,'PATCH')])
checkfile('backend/app/notifications/service.py',[(45,'query.offset'),(47,'paged('),(48,'count_unread'),(60,'user_id'),(63,'mark_read')])
wf=git(d,'show','HEAD:.github/workflows/ci.yml')
assert all(v in wf for v in ['push:', 'pull_request:','postgres:16','3.13','node-version: "20"','python -m pytest -q','npm run test:posts'])
assert 'run_system_tests' not in wf and [p for p in tracked if p.startswith('.github/workflows/')]==['.github/workflows/ci.yml']
assert json.loads(git(d,'show','HEAD:frontend/package.json'))['scripts']['test:posts']=='node posts/tests/api-contract.test.mjs'
assert 'tests/system/run_system_tests.py' in tracked
assert '78 test' in git(d,'show','HEAD:docs/UML_diagrams/06-deployment-diagram.drawio')
summary['08']['code_proofs']=evidence
prs=js('PR-checked')
assert len(prs)==20 and {r['n']for r in prs}==set(range(1,21))
assert [p['n']for p in prs if not p['included']]==[15] and sum(t['review_count'] for t in prs)==0
assert git(d,'rev-list','--count','--no-merges','HEAD')=='72'
commits=git(d,'log','--no-merges','--format=%H|%an|%cI','HEAD').splitlines()
byname={}
for l in commits:
 h,author,t=l.split('|')
 x=byname.setdefault(author,{'commits':[],'paths':set(),'areas':Counter()})
 paths=set(git(d,'diff-tree','--root','--no-commit-id','--name-only','-r',h).splitlines())
 x['commits'].append([h,t,len(paths)])
 x['paths'].update(paths)
 x['areas'].update(set(p.split('/')[0]if '/' in p else 'root' for p in paths))
for x in byname.values():x['paths']=sorted(x['paths'])
assert {k:len(v['commits']) for k,v in byname.items()}==js('reconcile')['08']['authors']
summary['08']['author_details']=byname
summary['08']['ci']={'jobs':['pytest','npm run test:posts'],'system_as_job':False,'test_entrypoint':'tests/system/run_system_tests.py'}
summary['health']={}
for port in range(46568,46573):
 path='/api/health' if port in {46568,46569,46571} else '/index.html'
 url=f'http://127.0.0.1:{port}'+path
 with urllib.request.urlopen(url,timeout=8) as r:
  assert r.status==200 and r.url==url
  data=r.read()
  assert len(data)>5
  if 'health' in url:assert isinstance(json.loads(data),dict)
  else:assert b'<html' in data.lower()
  summary['health'][str(port)]={'at':now(),'status':r.status,'path':path,'bytes':len(data)}
print('Current health',summary['health'])
print('Verified',len(evidence),'source files,',len(byname),'raw Git author strings,',len(commits),'non-merge commits,',len(prs),'PR records')
put('timeline-'+label,summary)
