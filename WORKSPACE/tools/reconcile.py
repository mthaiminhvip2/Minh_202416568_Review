from pathlib import Path as P
from collections import Counter
from zipfile import ZipFile
import json,re,hashlib,subprocess,datetime
A=P('AUDIT')
def read(p):return P(p).read_text('utf-8-sig')
def git(k,*args):return subprocess.check_output(['git','-C','run'+k,*args],encoding='utf8').strip()
def stats(k):
 paths=git(k,'ls-files').splitlines()
 def files(pat):return [p for p in paths if re.search(pat,p)]
 def txt(p):return read(P('run'+k)/p)
 def count(pat):return len(files(pat))
 def matches(pat,reg):return sorted({m for p in files(pat) for m in re.findall(reg,txt(p),re.M)})
 def lines(pat,reg):return [(p,i,x.strip()[:140]) for p in files(pat) for i,x in enumerate(txt(p).splitlines(),1) if re.search(reg,x)]
 result={'commit':git(k,'rev-parse','HEAD'),'tree':git(k,'rev-parse','HEAD^{tree}'),'authors':dict(Counter(git(k,'log','--no-merges','--format=%an').splitlines()))}
 if k=='15':
  specs=r'^docs/specs/F\d\d-.*\.md$'
  result.update(specs=count(specs),us=matches(specs,r'^### (US-\d{2}\.\d{2})'),ac=matches(specs,r'\*\*(AC-\d{2}\.\d{2}\.\d{2})'),tc=matches(specs,r'\*\*(TC-\d{2}\.\d{2}\.\d{2})'),pages=count(r'/page\.tsx$'),routes=count(r'/route\.ts$'),mocks=count(r'^tests/mock-data/.*\.ts$'),prisma=matches(r'/schema\.prisma$',r'^model\s+(\w+)'),md=count(r'^docs/.*\.md$'),pptx=count(r'\.pptx$'))
  for key in ['presentation','application','infrastructure','domain','e2e','']:
   result['test-'+key]=sum(len(re.findall(r'\b(?:test|it)\s*\(',txt(p))) for p in files('^tests/'+(key+'/' if key else '')+r'.*\.test\.ts$'))
  result['proof']=lines(r'^src/.*\.tsx?$',r'Math.round\(.*(?:olum|eight)|MỚI NHẤT|Mới nhất|MAX_WEIGHT_GRAM|MAX_SHIPPING_FEE|listStaff|[Ss]taffList|[Ss]hippers\.map|MAX_ORDER_WEIGHT|fromStatus === toStatus|replace\(/\\D/g')
  assert 'ℹ pass 144' in read(A/'seeded15.log') and 'ℹ pass 15' in read(A/'e2e15.log')
 else:
  result.update(md=count(r'\.md$'),api=count(r'/router\.py$'),services=count(r'/service\.py$'),repos=count(r'/repository\.py$'),schemas=count(r'/schemas\.py$'),html=count(r'^frontend/(pages/)?[^/]*\.html$'),db=matches(r'^database/schema\.sql$',r'^CREATE TABLE (?:IF NOT EXISTS )?(\w+)'),testfiles=files(r'^backend/tests/test_.*\.py$|^frontend/.*\.test\.mjs$|^tests/system/cases_.*\.py$'),evidence=count(r'^tests/report/evidence/'),screenshots=count(r'^tests/report/evidence/ui/.*jpg$'),logcnt=count(r'^tests/report/evidence/.*\.log$'),uml=count(r'^docs/UML_diagrams/.*\.drawio$'),trace=matches(r'increment/traceability-matrix\.md$',r'^\| (US\d+(?:\.\d+)?) \|'),ui=matches(r'tests/cases/01-ui-test-cases\.md$',r'^\| (UI-\w+-\d+) \|'))
  old=set(re.findall(r'^\| ([A-Z0-9]+-\d+) \|.*?✅ Đạt',txt('tests/report/02-system-test-results.md'),re.M))
  spec=set(matches(r'tests/cases/02-system-test-cases\.md$',r'^\| ([A-Z0-9]+-\d+) \|'))
  result['group-system']=[len(old),len(spec)]
  report=[]
  for label in ['icu','fixicu']:
   data=read(A/f'system-{label}.log')
   actual={m[0]:m[1] for m in re.findall(r'^([A-Z0-9]+-\d+)\s+Đạt\s+(\d+) ms',data,re.M)}
   fe=len(re.findall(r'^\s*✓ ',read(A/f'frontend-{label}.log'),re.M))
   pytest=int(re.search(r'(\d+) passed',read(A/f'pytest-{label}.log')).group(1))
   result[label]=[len(actual),fe,pytest,sorted(spec-set(actual)),sorted(set(actual)-old)]
   report.append(actual)
  (A/'DR-system-compare.tsv').write_text('ID\tTrong đặc tả\tBáo cáo nhóm đạt\tGốc đạt (ms)\tSửa đạt (ms)\n'+'\n'.join('\t'.join([i,str(i in spec),str(i in old),*[a.get(i,'?') for a in report]]) for i in sorted(spec|old|set(report[0])|set(report[1]))),'utf8')
  prs=[]
  for item in sorted(json.loads(read('sources/PRs.json')),key=lambda i:i['number']):
   n=item['number'];sha=item['merge_commit_sha']
   reviewed=json.loads(read(f'sources/review08-{n}.json'))
   ok=bool(item['merged_at']) and subprocess.run(['git','-C','run08','merge-base','--is-ancestor',sha,'HEAD']).returncode==0
   rec={'n':n,'author':item['user']['login'],'sha':sha,'merged':item['merged_at'],'included':ok,'review_count':len(reviewed),'title':item['title']}
   if ok:
    rec.update(merger_name=git(k,'show','-s','--format=%an',sha),authors=git(k,'log','--no-merges','--format=%an',sha+'^1..'+sha).splitlines(),stat=git(k,'diff','--shortstat',sha+'^1',sha))
   prs.append(rec)
  (A/'PR-checked.json').write_text(json.dumps(prs,ensure_ascii=False,indent=1),'utf8')
  result['prs']=[len(prs),sum(1 for x in prs if x['included']),sum(x['review_count'] for x in prs)]
  result['proof']=lines(r'backend/app/.*\.py$|frontend/js/(utils|api)/.*\.js$',r'@lru_cache|^_pool|^def (get_conn|require_admin|get_current_user|notify)\(|function (pagedList|localPagedList|filteredList|request)\(')
 for key,x in result.items():
  if key=='proof':continue
  print(k,key,len(x) if isinstance(x,list) and len(x)>15 else x)
 return result
data={k:stats(k) for k in ['08','15']}
(A/'reconcile.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf8')
for n in [0,1,2,3]:
 p=P(f'sources/demo08-{n}.mp4');print(n,p.stat().st_size if p.exists() else 'in progress')