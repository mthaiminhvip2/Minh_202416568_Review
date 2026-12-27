"""Đối soát chỉ đọc các tệp cuối và bằng chứng đã lưu, sau đó ghi biên bản riêng."""
from facts import *
from collections import Counter
from PIL import Image
from read import txt,xml
from urllib.parse import urlsplit
import csv,sys
def readlog(n):
 return [json.loads(t) for t in rd(A/n/'cases.jsonl').splitlines()]
def aslocal(v):
 return dt.datetime.fromisoformat(v).astimezone(dt.timezone(dt.timedelta(hours=7))).strftime('%d/%m/%Y %H:%M:%S')
def loadshare(n):
 p=next(root.rglob(n))
 return rd(p)
def getrows(doc,prefix):
 return [l for l in doc.splitlines() if l.startswith('| '+prefix+' |')]
def only(doc,prefix):
 ls=getrows(doc,prefix)
 assert len(ls)==1,(prefix,len(ls))
 return ls[0]
def cmp(v):
 if v is None:return ''
 return str(v).strip().replace('\r','')
def targets(s):return re.findall(r'\]\((https://[^)\n]+)\)',s)
def main(label):
 assert re.fullmatch('[A-Za-z0-9]+',label) and not (A/('quality-'+label+'.json')).exists()
 audit={'time':now(),'student':idn}
 ip=P('../INPUT')
 assert ip.resolve().parent.name=='Trần Thái Minh'
 saved={P(v['Path']).name:v['Hash'].lower() for v in csv.DictReader(rd(A/'input.csv').splitlines())}
 assert len(saved)==4 and saved=={v.name:sha(v)for v in ip.iterdir()}
 audit['input']=saved
 # Excel creates its own transient, hidden owner file while the user has the RR open.
 # Keep it in the audit and never remove it or suppress any other item.
 import stat
 entries=list(FINAL.iterdir())
 transient=[p for p in entries if p.name=='~$'+RR+'.xlsx']
 if transient:
  q=transient[0]
  assert q.is_file() and q.stat().st_file_attributes & stat.FILE_ATTRIBUTE_HIDDEN
  assert 0 < q.stat().st_size < 2048 and (FINAL/(RR+'.xlsx')).is_file()
  audit['transient_excel_owner_file']={'name':q.name,'bytes':q.stat().st_size,'hidden':True}
  print('Excel hidden owner file present. Preserved and recorded separately.',flush=True)
 out={p.name:dict(bytes=p.stat().st_size,sha256=sha(p)) for p in entries if p not in transient}
 assert set(out)=={RR+'.xlsx',*DOC.values()} and len(out)==3
 assert all('–' in n for n in out if n.endswith('.xlsx'))
 audit['output']=out
 src={n:rows for n,rows,*_ in book(next(ip.glob('20261*.xlsx')))}
 assert [src['Sheet1'][15][c+'15'] for c in 'BC']==['Trần Thái Minh','202416568']
 assert [src['Phân công review'][15][c+'15'] for c in 'ABEGHJ']==['SE_02','202416568','TRẦN THÁI MINH','SE_15','SE_08',idn]
 repos=next(rows for name,rows in src.items() if 'github' in name.lower())
 for k,ix in [('U',14),('D',18)]:
  assert repos[ix]['F'+str(ix)]==GB[k] and not repos[ix].get('J'+str(ix))
 with ZipFile(next(ip.glob('*.docx'))) as doc:
  tr=[txt(q) for q in xml(doc,'word/document.xml').findall('.//{*}tr') if '202416568' in txt(q)]
  assert any(all(v.casefold() in t.casefold() for v in ['Trần Thái Minh','202416568','SE_15','SE_08'])for t in tr)
 print('Identity, 4 inputs and 3 final files match.',flush=True)
 from rechecked_links_202416568 import verified_drive,verified_links
 dr=verified_drive()
 assert not dr['missing'] and len(dr['files'])==76 and len(dr['dirs'])==11
 assert dr['dirs']['']['id']=='1bzj5HR3ClX7OVLj4x3r8T1DaZcLrkc7S'
 assert set(dr['files'])=={p.relative_to(root).as_posix()for p in root.rglob('*')if p.is_file()}
 assert len({v['id'] for v in dr['files'].values()})==76
 assert all(v['ok'] for v in dr['dirs'].values())
 manifest=loadshare('EVIDENCE_MANIFEST.md')
 manifestRows=js('manifest-rows')
 assert len(manifestRows)==len({m['code'] for m in manifestRows})==75
 assert {m['path']for m in manifestRows}==set(dr['files'])-{'Evidence_Index/EVIDENCE_MANIFEST.md'}
 for rel,t in dr['files'].items():
  p=root/rel
  assert t['same'] and t['ok'] and t['preview'] and p.name in t['title'] and sha(p)==t['download']==t['sha256']
  assert p.stat().st_size==t['bytes']>0 and t['url']=='https://drive.google.com/file/d/'+t['id']+'/view'
  assert p.parent.relative_to(root).as_posix() in dr['dirs']
  if p.suffix=='.png':
   with Image.open(p) as im:
    assert im.width>300 and im.height>200
    im.verify()
   with Image.open(p) as im:
    im.load()
    assert not im.getexif()
  else:
   assert p.suffix in ['.txt','.patch','.md']
   scan(rd(p))
   if p.suffix=='.md':validate_public(rd(p))
 for m in manifestRows:
  t=dr['files'][m['path']]
  assert t['url']==m['url'] and t['sha256']==m['sha256'] and t['id']==m['id']
  l=only(manifest,m['code'])
  assert m['url'] in l and m['name'] in l and m['sha256'][:12]in l and 'Viewer' in l
 restricted=[l for l in manifest.splitlines() if '| RESTRICTED |'in l]
 assert len(restricted)==8 and all('Screenshots' not in l and '.png' not in l for l in restricted)
 assert len([p for p in root.rglob('*.png')])==61
 audit['evidence']={'files':76,'folders':11,'listed':75,'restricted':8,'images':61,'owner_scope':dirs[''],'index':ev('EVIDENCE_MANIFEST.md'),'start':min(t['at'] for t in dr['files'].values()),'end':max(t['at'] for t in dr['files'].values()),'role_counts':Counter(k.split('/')[0] for k in dr['files'])}
 print('Drive 76/76. Matched hashes, parent folders and titles. Index 75, PNG 61, restricted 8.',flush=True)
 runfolders=sorted({p.parent.name for p in A.glob('ur*/cases.jsonl')})
 raw={'U':sum((readlog(k) for k in runfolders),[]),'B':readlog('before2'),'F':readlog('after1'),'X':readlog('edgefix1')}
 actual={k:{x['id']:x for x in a}for k,a in raw.items()}
 ver={'U':u,'B':b,'F':f,'X':f}
 for k,start,end,ok in [('U',1,57,41),('B',1,14,11),('F',1,14,14),('X',15,18,4)]:
  assert len(raw[k])==end-start+1 and set(actual[k])=={('U' if k=='U' else 'D')+f'{i:02}' for i in range(start,end+1)}
  assert sum(x['result']=='PASS' for x in raw[k])==ok
  if k!='X':
   orig=log[k]+(js('cases-extension') if k=='U'else [])
   for y in orig:assert all(y.get(key)==val for key,val in actual[k][y['id']].items())
  for row in raw[k]:
   cid=row['id']
   assert all(row.get(t) for t in ['role','story','init','steps','expected','actual','time','sha','result'])
   assert row['sha']==ver[k] and row['result']in ['PASS','FAIL']
   local=aslocal(row['time'])
   assert local.startswith('27/12/2026')
   evdoc=loadshare(('U-CASES.md' if int(cid[1:])<=50 else 'U-SUPP.md') if k=='U' else {'B':'D-BASE.md','F':'D-FIX.md','X':'F-EXTRA.md'}[k])
   assert ver[k] in evdoc
   if k=='X':
    l=only(evdoc,cid)
    assert local[-8:] in l and '| PASS |' in l
   else:
    section=evdoc.split('## '+cid+' · ')[1].split('\n## ')[0]
    assert row['result'] in section.splitlines()[0],(cid,k)
    if k=='U' and int(cid[1:])>50:assert local in section,(cid,'supplement time')
    if k!='U' or int(cid[1:])<=50:
     l=only(evdoc,cid)
     assert local[-8:]in l and row['result']in l
 for cid,y in actual['B'].items():
  assert all(y[q]==actual['F'][cid][q] for q in ('story','role','steps','expected')),(cid,'pair')
 assert actual['U']['U38']['result']=='FAIL' and actual['U']['U48']['result']=='PASS'
 audit['raw']={k:Counter(y['result'] for y in v)for k,v in raw.items()}
 audit['ur_accepted_excluding_U38']={'PASS':41,'FAIL':15}
 counts={}
 for lab,ns in [('U',['seeded15','e2e15']),('B',['frontend-icu','pytest-icu','system-icu']),('F',['frontend-fixicu','pytest-fixicu','system-fixicu'])]:
  copy=loadshare(lab+'-SUITES.txt')
  assert ver[lab] in copy
  for n in ns:
   path=A/(n+'.log')
   body=rd(path)
   assert sha(path)in copy,(n,'source log hash')
   if lab=='U':
    count=144 if n=='seeded15' else 15
    tokens=['ℹ tests '+str(count),'ℹ pass '+str(count),'ℹ fail 0']
   elif n.startswith('frontend'):
    count=20
    tokens=['PASS: 20 HTTP client checks']
   elif n.startswith('pytest'):
    count=87
    tokens=['87 passed, 2 warnings']
   else:
    count=155
    tokens=['155/155 test case đạt']
   assert all(s in copy and s in body for s in tokens),(n,'suite')
   counts[n]=dict(pass_count=count,raw_sha256=sha(path))
 rec=list(csv.reader(rd(A/'DR-system-compare.tsv').splitlines(),delimiter='\t'))[1:]
 assert len(rec)==len({t[0] for t in rec})==155 and all(t[1:3]==['True','True'] and all(v.isnumeric() for v in t[3:5])for t in rec)
 audit['suites']=counts
 print('89 raw reviewer runs cross-checked. Suite original log SHA-256 matched 8/8. DR system IDs 155/155.',flush=True)
 xl=js('rr-xml-final')
 assert xl['sha']==out[RR+'.xlsx']['sha256'] and xl['counts']['inputs']==949 and xl['counts']['links']==255
 assert len(js('RR-boundaries')['tests'])==14 and all(r['pass'] for r in js('RR-boundaries')['tests'])
 assert not js('RR-artifact-check')['errors']
 sync=js('RR_PENDING_SYNC_202416568')
 assert sync['name']==RR and sync['identity']==idn and sync['folder']==group and sync['manifest']==ev('EVIDENCE_MANIFEST.md')
 assert sync['status']=='BLOCKED' and not sync['online_id'] and sync['viewer']=='giangvth@soict.hust.edu.vn'
 valid=set(files.values())|set(dirs.values())
 allurl=set(targets(manifest))
 docs={}
 rr=list(book(FINAL/(RR+'.xlsx')))
 assert len(rr)==7 and rr[0][1][13]['A13']==idn
 assert all(r[1][2]['B2']==idn for r in rr[1:])
 xlurl=[]
 for name,rs,fs,ls,xmlsheet in rr:
  for c,formula in fs.items():
   if 'HYPERLINK(' in formula:
    m=re.search(r'HYPERLINK\("([^"]+)"',formula)
    assert m,(name,c)
    xlurl.append(m[1])
  xlurl.extend(u0 for u0 in ls.values()if u0 and u0.startswith('https://'))
 assert len(xlurl)==257,len(xlurl)
 allurl.update(xlurl)
 a5=js('resume_sources15')['A5']
 assert a5['ok'] and a5['matches']==[49,49] and xlurl.count(a5['url'])==2
 findings=js('findings-final')
 foundIDs=[]
 reportIDs=[]
 audit['roles']={}
 for k,num,section,tabNo,runGroup in [('U','15',6,2,'U'),('D','08',8,5,'B')]:
  report=rd(FINAL/DOC[k])
  filtered=loadshare(DOC[k])
  docs[k]=report
  scan(report)
  role=rfull[k]
  assert 'Trần Thái Minh · MSSV 202416568 · SE_02 · UR SE_15 · DR SE_08'in report
  assert ev('EVIDENCE_MANIFEST.md') in report and ev(DOC[k]) in report
  assert 'chưa nộp' in report and '__xludf.DUMMYFUNCTION' in report
  assert all(t in report for t in ('76/76','156/158','166/168','12:54:54','12:55:34','12:53:05','12:53:21'))
  from history_notes_202416568 import extras as report_extras
  assert all(p in report for p in report_extras(k))
  assert all(('## '+role+f'{i:02} ·') in report for i in range(1,section+1))
  assert all(x in report and x in filtered for x in [ver[runGroup],'NOT PROVIDED','AMBIGUOUS','SE_'+num])
  assert not re.search(r'example\.invalid|file:///|0000000000000000000000000000000000000000|TODO\b|PLACEHOLDER\b|TBD\b|\[điền',report,re.I)
  allurl.update(targets(report));allurl.update(targets(filtered))
  assert not {c for c in targets(filtered) if c not in valid and not c.startswith('https://github.com/')}
  assigned=sync['allLinks'][k]
  positions=[z['row']for z in assigned if z['row'] is not None]
  sources=[z['src']for z in assigned if z['src'] is not None]
  assert positions==list(range(7,56)) and sorted(sources)==list(range(2,52 if k=='U' else 58))
  assert len(assigned)==(60 if k=='U'else 59)
  assert all(len(z['names'])==8 for z in assigned)
  assert all(n in report for n in membernames(k))
  for q in assigned:
   for c,t in q['links']:
    assert t in report,(role,q['src'],c)
    allurl.add(t)
  rid=set(re.findall(r'202416568-(?:UR|DR)\d\d-[A-Z0-9]+-\d\d',report))
  identity={t['id'] for t in findings[k]}
  assert rid==identity==set(re.findall(r'202416568-(?:UR|DR)\d\d-[A-Z0-9]+-\d\d',filtered)),(role,'id mismatch',rid^identity)
  reportIDs+=sorted(identity)
  srcCases=actual[runGroup]
  errors={x for x,item in srcCases.items() if item['result']=='FAIL'}-{'U38'}
  counted=[c for t in findings[k] for c in t['cases']]
  assert len(counted)==len(set(counted)) and set(counted)==errors
  for ref,y in zip(sync['checks'][k],findings[k],strict=True):
   r=ref['r'];n=str(r);card=rr[tabNo][1][r];record=rr[tabNo-1][1][ref['record']]
   v=y['id']
   assert y['cases']==ref['cases'] and y['sub']==card['C'+n]
   assert ref['id']==v=='202416568-'+card['C'+n]+f'-{r-6:02}' and card['B'+n]==ref['task']
   assert v in record['G'+str(ref['record'])] and v in card['G'+n]
   assert all(y[t] in card[c+n] for t,c in [('where','D'),('why','G'),('how','H'),('impact','I'),('image','J'),('choose','K')])
   assert ver[runGroup] in card['E'+n] and not card.get('L'+n)
   assert ev(y['image']) in rr[tabNo][2]['J'+n]
   assert all(c in card['H'+n] for c in y['cases'])
   assert all(y[t] in report for t in ['name','when','where','why','how','impact','reason'] if y.get(t))
   assert max(aslocal(srcCases[c]['time']) for c in y['cases'])==y['when']
   assert (dt.datetime(1899,12,30)+dt.timedelta(days=float(card['F'+n]),milliseconds=10)).strftime('%d/%m/%Y %H:%M:%S')==y['when']
   ml=only(manifest,v); head,lookup=report.split('## Tra cứu lỗi và minh chứng')
   rl=only(lookup,v)
   if k=='U':
    direct=only(head,v)
    assert ', '.join(y['cases']) in direct and all(z.startswith(GB[k]) for z in targets(direct)) and len(targets(direct))>=1
   for part in [', '.join(y['cases']),y['name'],ev(y['image'])]:
    assert part in ml and part in rl,(v,part)
   assert ('G'+str(ref['record'])+' | G'+n+' / J'+n) in rl
   if k=='D':
    assert card['M'+n]=='L2' and card['O'+n]==b and card['P'+n]==f
    assert all(actual['F'][q]['result']=='PASS'for q in y['cases'])
    assert ev(y['afterpic'])in ml and ev(y['afterpic']) in rl
    assert ev('D-PATCH-notifications.patch')in rr[tabNo][2]['P'+n]
   foundIDs.append({'id':v,'cases':y['cases'],'record':'G'+str(ref['record']),'timestamp':y['when'],'image':y['image'],'evidence':ev(y['image'])})
  audit['roles'][role]=dict(findings=len(identity),failed=len(errors),sourceRows=len(sources),RRrows=len(positions),members=len(membernames(k)),extra=len(assigned)-49,samples=xl['samples'][k])
 assert len(set(reportIDs))==10 and len(foundIDs)==10
 audit['findings']=foundIDs
 ac=re.findall(r'^\| AC-([\d.]+) \| .*? \| (PASS|FAIL) \|',docs['U'],re.M)
 status={q.rsplit('.',1)[0] for q,_ in ac}
 failed={q.rsplit('.',1)[0] for q,v in ac if v=='FAIL'}
 assert len(set(q for q,v in ac))==15 and sum(v=='PASS'for q,v in ac)==10 and len(status)==7 and len(status-failed)==3
 assert len(re.findall(r'^\| HD-DR\d{2} \|',docs['D'],re.M))==11
 assert all(only(docs['D'],f'HD-DR{i:02}')for i in range(1,12))
 assert all(x in docs['D'] for x in [b,f,'262/262','14 PASS','11 PASS','4/4','L2',sha(next(root.rglob('*.patch')))])
 assert all(x in docs['U'] for x in ['U38','U48','U57','144/144','15/15','3/7 US','10/15 AC','41 PASS','15 FAIL','250.000','500.000'])
 audit['acceptance']={'US_checked':sorted(status),'US_ok':sorted(status-failed),'AC':dict(ac)}
 print('Two roles, ten findings cross-checked by actual cell, log, scenario, time and proof. 15 AC / 7 US, all HD rows.',flush=True)
 records=verified_links()
 remote={t['url']:t['status'] for t in records}
 assert len(remote)==168 and remote[a5['url']]=='HTTP_OK' and sum(t=='HTTP_OK'for t in remote.values())==166
 audit['link_check']={'ledger':'url-audit-M32.jsonl','supplement':'history-urls-R51.json','drive':'drive-Proof52.json','first':min(t['at'] for t in records),'last':max(t['at']for t in records),'github_checks':Counter(t['local'] for t in records if t.get('local'))}
 bad={urlsplit(url).hostname:v for url,v in remote.items() if v!='HTTP_OK'}
 assert set(bad)=={'husteduvn.sharepoint.com','claude.ai'}
 assert allurl<=set(remote)|valid,('unknown URL',[urlsplit(t).hostname for t in allurl-set(remote)-valid])
 used=allurl-valid
 assert all(r['url'] in used for r in js('history-urls-R51')['links'].values())
 audit['links']={'source_total':len(remote),'source_ok':sum(t=='HTTP_OK' for t in remote.values()),'blocked':bad,'direct_source_used':len(used),'drive_targets':len(valid),'drive_targets_used':len(allurl&valid),'xlsx':len(xlurl),'markdown':js('markdown-check')}
 assert all(z['unparsed']==0 for z in audit['links']['markdown'])
 print('URLs: sources',len(used),'of',len(remote),'Drive items directly linked',len(allurl&valid),'of',len(valid),'Excel incl. A5',len(xlurl))
 for d in ['run15','run08','fix08']:
  assert not git(d,'status','--porcelain')
 assert git('run15','rev-parse','HEAD')==u and git('run08','rev-parse','HEAD')==b and git('fix08','rev-parse','HEAD')==f
 assert git('fix08','rev-parse','HEAD^')==b and git('fix08','diff','--name-only',b,f)=='frontend/js/components/header.js'
 assert git('fix08','branch','--show-current')=='review/202416568-notifications'
 audit['commits']=ver
 audit['limitations']={'V1':'NOT PROVIDED','V2':'AMBIGUOUS','dedicated_guides':['HD-DR05','HD-DR09'],'RR_Sheets':'BLOCKED','teacher_viewer':'NOT GRANTED','report_to_group':'NOT SENT','form':'NOT SENT','Excel':xl['warnings']}
 put('quality-'+label,audit)
 print('Verified 3 final files, 4 input SHA-256, 3 clean working copies. Local QA passed. Online RR still BLOCKED.')
if __name__=='__main__':main(sys.argv[1])
