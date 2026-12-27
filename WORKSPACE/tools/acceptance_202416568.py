"""Read-only final comparison of the latest public sources with the local QA evidence."""
from sync_preflight_202416568 import *
from urllib.request import urlopen
from urllib.parse import urlsplit
import csv,io,sys
def run(label):
 assert re.fullmatch('R[0-9]+',label)
 name=A/f'acceptance-{label}.json'
 assert not name.exists()
 q=js('quality-verify58');pf=js('preflight-R60')
 r={v['key']:v for v in js('recheck-R62')}
 assert len(r)==12 and all(z['ok'] for z in r.values())
 assert all(r[t]['same'] for t in ('15.xlsx','08.xlsx','08v2.xlsx','guide.docx'))
 assert not r['n2']['mine']
 assert not any(r[t][v]for t in ('git08','git15')for v in ('delta','tags'))
 assert r['git15']['head']==u and r['git08']['head']==rev('D','bb662d0')
 assert git('sources/git08','rev-parse',r['git08']['head']+'^{tree}')==git('run08','rev-parse',b+'^{tree}')
 assert q['student']==pf['identity']==idn
 src=A/'R62-online.xlsx'
 assert sha(src)==r['online.xlsx']['digest']
 current=list(book(src)); assert len(current)==7 and current[0][1][13]['A13']==idn
 for x,y in zip(current,tab,strict=True):
  assert x[:4]==y[:4] and formulas(x)==formulas(y) and meta(x)==meta(y)
 assert q['input']=={x.name:sha(x)for x in P('../INPUT').iterdir()}
 assert q['output']=={x.name:dict(bytes=x.stat().st_size,sha256=sha(x))for x in FINAL.iterdir()}
 assert len(q['output'])==3 and len(q['input'])==4
 assert pf['pending_sha256']==sha(A/'RR_PENDING_SYNC_202416568.json')
 assert pf['total']['touched']==949 and not pf['after_DR_expansion_overlaps']
 last=list(book(FINAL/(RR+'.xlsx')))
 assert len(last)==7 and all(x[1][2]['B2']==idn for x in last[1:])
 assert all(x[0]==y[0]for x,y in zip(current,last))
 assert q['links']['xlsx']==257
 print('4 inputs unchanged. 7 sheets of R62 match and 7 output sheets readable, 949 intended inputs and 257 hyperlinks.',flush=True)
 proof=verified_drive()
 ledger=verified_links()
 refs=set()
 for k,path in DOC.items():
  report=rd(FINAL/path)
  assert all(word in report for word in ['Trần Thái Minh','202416568','SE_02','UR SE_15','DR SE_08','166/168','76/76','NOT PROVIDED','AMBIGUOUS','__xludf.DUMMYFUNCTION'])
  expected={z['id'] for z in q['findings'] if '-'+rfull[k] in z['id']}
  assert set(re.findall(r'202416568-(?:UR|DR)\d\d-[A-Z0-9]+-\d\d',report))==expected
  refs.update(re.findall(r'\]\((https://[^)\n]+)\)',report))
 assert len(ledger)==168 and sum(x['status']=='HTTP_OK'for x in ledger)==166
 assert q['links']['drive_targets_used']==86 and q['links']['drive_targets']==87
 assert all(t['url']in refs for t in ledger if t['status']!='HTTP_OK')
 assert ev('EVIDENCE_MANIFEST.md')in refs
 assert all(x['sha256']in rd(A/'RESOLVED_ASSIGNMENT.md')for x in q['output'].values())
 assert sha(A/'INPUT_INVENTORY.md')=='4b36fe32f035055f1987942ca9f30dbfb1c0b7bcfe16eb61baee17d3a36deebf'
 assert sha(A/'RESOLVED_ASSIGNMENT.md')=='4ebcf8491847f7de070f3333651508040dec524c7e8c26852fc8ff0fc4988b70'
 assert not [x for x in A.glob('*.running')if x.stem!='accept63']
 print('Self-contained reports, 10 distinct findings, URL audit, 11 folders, 76 public files, exact directory contents and private notes OK.',flush=True)
 services={}
 for port in range(46568,46573):
  url='http://127.0.0.1:'+str(port)+('/api/health'if port in (46568,46569,46571)else'/index.html')
  with urlopen(url,timeout=10)as response:
   raw=response.read(50000)
   assert response.url==url and response.status==200 and raw
   if port in (46569,46571):assert json.loads(raw)['database']=='ok'
   services[port]=dict(status=response.status,bytes=len(raw),at=now())
 for folder,sha1 in [('run15',u),('run08',b),('fix08',f)]:
  assert git(folder,'rev-parse','HEAD')==sha1 and not git(folder,'status','--porcelain')
 for subject in ('markdown56','book57','handover58','preflight60','inventory61','source62'):
  assert (A/(subject+'.finished')).is_file()and ('Đã chạy '+subject+', exit 0,')in rd(A/'EXECUTION_LOG.md')
 print('Five local HTTP 200, both DR databases report ok, all three Git working trees clean.',flush=True)
 q.update(checked=now(),status='BLOCKED',submitted=False,online_rr=None,preflight=pf['total'],source_time=max(v['time']for v in r.values()),service_checks=services,local_verified=True,info='No confirmed handover pair or personal Sheets. N3 and O54 restricted. HD-DR05/09 not supplied. No form sent.')
 q['audit_hashes']={p:sha(A/p)for p in ['quality-verify58.json','preflight-R60.json','drive-Proof52.json','recheck-R62.json','RESOLVED_ASSIGNMENT.md','INPUT_INVENTORY.md','history-urls-R51.json','url-audit-M32.jsonl']}
 with name.open('x',encoding='utf8')as h:json.dump(q,h,ensure_ascii=False,indent=2)
 saved=json.loads(rd(name));assert saved['checked']==q['checked']and not saved['submitted']
 print('Local acceptance verified and reopened.',name,'Status',q['status'],flush=True)
if __name__=='__main__':run(sys.argv[1])
