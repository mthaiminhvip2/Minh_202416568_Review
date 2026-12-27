from facts import *
from read import xml
from lxml import etree as ET
import math,sys,csv
from collections import Counter
from urllib.parse import urlsplit
def valid(path):
 src=list(book(tplt))
 out=list(book(path))
 z=ZipFile(path); base=ZipFile(tplt)
 assert z.testzip() is None
 for f0 in z.namelist():
  if f0.endswith(('.xml','.rels','.vml')):xml(z,f0)
 assert not [f0 for f0 in z.namelist()if re.search('externalLinks|vbaProject|embeddings|oleObject',f0,re.I)]
 payload=js('RR_PENDING_SYNC_202416568')
 assert [s[0] for s in out]==[s[0] for s in src]==['Định danh',*list(payload['sheets'])]
 assert src[0][1]==out[0][1] and out[0][1][13]['A13']==idn==payload['identity']
 status=dict(at=now(),file=str(path),sha=sha(path),length=path.stat().st_size,identity=idn,checks=[],findings=[],samples={},warnings=[])
 checked=Counter()
 def dv(sh):
  a={}
  for d in sh.findall('.//{*}dataValidation'):
   dest=d.get('sqref')or d.findtext('{*}sqref')
   a[dest]=(d.get('type'),''.join(d.find('{*}formula1').itertext()))
   assert d.get('showDropDown')not in ['1','true']
  return a
 def notes(z,i):
  return {n.get('ref'):''.join(n.itertext())for n in xml(z,f'xl/comments{i-1}.xml').findall('.//{*}comment')}
 def formulas(sheet):
  return {c.get('r'):(c.findtext('{*}f'),c.find('{*}f').get('t'),c.find('{*}f').get('ref'),c.find('{*}f').get('si')) for c in sheet.findall('.//{*}c')if c.find('{*}f') is not None}
 def shifted(s):
  if not s:return s
  return re.sub(r'([J-Q])(?=\d)',lambda m:chr(ord(m[1])+4),s)
 def normalize(x):
  return '' if x in (None,'') else str(x)
 def equal(a,b):
  if normalize(a)==normalize(b):return True
  if normalize(a)=='' or normalize(b)=='':return False
  try:return abs(float(a)-float(b))<1e-9
  except:return False
 def hyperlink(t):return 'HYPERLINK("'+t['url'].replace('"','""')+'","'+t['label'].replace('"','""')+'")'
 def get(rs,a):return rs.get(int(re.search(r'\d+',a)[0]),{}).get(a)
 def scale(v):
  return (dt.datetime.strptime(v,'%d/%m/%Y %H:%M:%S')-dt.datetime(1899,12,30)).total_seconds()/86400
 for idx,((nm,rows,form,_,sh),(nn,rs,ff,_,ref))in enumerate(zip(out,src),1):
  adv=shifted if idx==7 else lambda x:x
  assert nn==nm and dv(sh)==dv(ref),(nm,'dv')
  order='sheetPr dimension sheetViews sheetFormatPr cols sheetData sheetCalcPr sheetProtection protectedRanges scenarios autoFilter sortState dataConsolidate customSheetViews mergeCells phoneticPr conditionalFormatting dataValidations hyperlinks printOptions pageMargins pageSetup headerFooter rowBreaks colBreaks customProperties cellWatches ignoredErrors smartTags drawing legacyDrawing legacyDrawingHF drawingHF picture oleObjects controls webPublishItems tableParts extLst'.split()
  seq=[order.index(ET.QName(v).localname)for v in sh]
  assert seq==sorted(seq) and all(seq.count(order.index(t))<=1 for t in ('hyperlinks','printOptions','pageMargins','pageSetup'))
  assert not sh.findall('.//{*}c[@t="e"]')
  assert not re.search(r'example\.invalid|#REF!|#DIV/0!|#VALUE!|#NAME\?|#NUM!|#NULL!|#SPILL!|#CALC!',str(form)+str(rows),re.I)
  for r in sh.findall('.//{*}row'):assert float(r.get('ht','0'))<=409
  if idx==1:continue
  assert rows[2]['B2']==idn and rows[1]['A1'].startswith(nm[:2])
  assert [(v.get('state'),float(v.get('ySplit','0')),v.get('topLeftCell'))for v in sh.findall('.//{*}pane')]==[('frozen',6.0,'A7')]
  merges={v.get('ref') for v in sh.findall('.//{*}mergeCell')}
  assert merges=={adv(v.get('ref'))for v in ref.findall('.//{*}mergeCell')}
  before=notes(base,idx); after=notes(z,idx)
  for a,n in before.items():
   if idx==7 and a=='N6':n=n.replace('cột M','cột Q')
   assert after.get(adv(a))==n,(idx,adv(a),'note text')
  if idx==7:
   assert set(after)=={'B2',*(c+'6' for c in 'ABCDEFGHIJKLMNOPQRSTU')}
   assert 'F–M' in rows[3]['A3'] and 'P, Q, R, U' in rows[4]['A4'] and 'E, S, T'in rows[4]['A4']
  else:assert after==before
  target=payload['sheets'][nm]
  newfs=formulas(sh); oldfs=formulas(ref)
  for a,(expr,typ,area,si)in oldfs.items():
   assert newfs.get(adv(a))==(adv(expr),typ,adv(area),si),(idx,a,'changed original formula')
  extra=set(newfs)-{adv(x)for x in oldfs}
  refs={a for a,p in target.items()if type(p)==dict and 'url'in p}
  assert extra==refs,(nm,'new formulas',sorted(extra^refs)[:8])
  for a,t in target.items():
   actual=get(rows,a)
   if a in refs:
    assert form[a]==hyperlink(t) and t['label']==actual and len(t['url'])<=255 and len(t['label'])<=255,(idx,a,'link')
    assert urlsplit(t['url']).scheme=='https' and not t['url'].startswith('file:')
    if idx in [2,3,5,6]and a[0]!='O':assert t['url']in files.values(),(nm,a)
    if idx in (4,7)and a[0]in ('Q'if idx==4 else 'U'):assert t['url']in files.values()
   elif type(t)==dict:
    assert abs(scale(t['vn'])-float(actual))<1e-8
    checked['vn_time']+=1
   else:assert equal(actual,t),(nm,a,'input value')
  for r,record in rs.items():
   for key,v in record.items():
    if key in ff or adv(key)in target or (idx==7 and key in ['A3','A4']):continue
    if idx in (3,6) and key.startswith('B')and r>6:continue
    assert equal(get(rows,adv(key)),v),(idx,r,key,'original value')
  checked.update(dict(formulas=len(oldfs),validations=len(dv(sh)),merges=len(merges),notes=len(after),inputs=len(target),links=len(refs)))
  k=nm[0]
  if idx in [2,5]:
   assert set(target)-{'B2'}=={c+str(r) for r in range(7,31 if idx==2 else 23) for c in 'DFG'}
   assert all(get(rows,'E'+str(r)) in ('—',None)for r in range(7,31 if idx==2 else 23))
  if idx in [3,6]:
   assert sh.find('.//{*}c[@r="B7"]/{*}f').get('ref')=='B7:B999'
   for row in payload['checks'][k]:
    r=row['r']; who=rows[r]; serial=row['id']
    assert who[f'B{r}']==row['task'] and who[f'C{r}']==row['sub']
    assert serial==f"202416568-{who[f'C{r}']}-{r-6:02d}"
    assert who[f'G{r}'].startswith(serial+'\n')and serial in out[idx-2][1][row['record']]['G'+str(row['record'])]
    for c in 'CK'+('M'if idx==6 else ''):
     assert who[c+str(r)]in dv(sh)[f'{c}7:{c}999'][1].strip('"').split(',')
    assert not who.get(f'L{r}')and version[k]in who[f'E{r}']
    if idx==6:assert who[f'M{r}']=='L2'and who[f'P{r}']==f and who[f'O{r}']==b
    if who.get(f'A{r}'):assert who[f'A{r}']==serial
    status['findings'].append(dict(id=serial,idInA=who.get(f'A{r}'),task=who[f'B{r}'],row=r,record=row['record'],inE=out[idx-2][1][row['record']].get('E'+str(row['record'])),image=who[f'J{r}']))
   assert not any(values.get('C'+str(r))for r,values in rows.items()if r>(14 if k=='U'else 8))
  if idx in [4,7]:
   assert all(not get(rows,c+'35')for c in 'ABCDEFGHIJKLMNOPQRSTU')
   mbr='FGHI' if idx==4 else 'FGHIJKLM'; confirmed,sample,ok,fail,rate,proof='LMNOPQ' if idx==4 else 'PQRSTU'
   assert [rows[6][c+'6']for c in mbr]==membernames(k)[:len(mbr)]
   total=passed=failed=verified=0
   for v in js('checklist-mapping')[k][:49]:
    r=v['row'];n,m,h=v['actual']
    assert r in range(7,56)
    for c,t in zip('CD'+mbr+confirmed+sample+ok,v['qty']+v['names'][:len(mbr)]+v['actual'],strict=True):
     assert equal(get(rows,c+str(r)),t),(idx,c,r)
    if k=='D' or r!=7:
     assert equal(get(rows,('J' if k=='U' else 'N')+str(r)),safev(v['notes']).strip()),(idx,r,'group notes')
    assert bool(get(rows,proof+str(r)))==any(t is not None for t in v['actual'])
    qty,reported=v['qty']
    assert equal(get(rows,'E'+str(r)),reported/qty if qty and reported is not None else None)
    assert equal(get(rows,fail+str(r)),None if m is None else m-h)
    assert equal(get(rows,rate+str(r)),None if not m else h/m)
    if n is not None:verified+=1
    if m is not None:
     assert 0<=h<=m
     total+=1;passed+=h==m;failed+=h<m
   status['samples'][k]=dict(rows=49,quantity_rows=verified,sample_rows=total,all_pass_rows=passed,fail_rows=failed)
  status['checks'].append(dict(tab=nm,formulas=len(oldfs),header=rows[1]['A1'],findings=len(payload['checks'][k]) if idx in (3,6) else 0,links=len(refs),dropdowns=len(dv(sh)),notes=len(after)))
 assert len(status['findings'])==10 and len(set(v['id']for v in status['findings']))==10
 assert checked['validations']==6 and checked['merges']==24 and checked['vn_time']==10
 assert not re.search('Quảng Văn A|Bùi Văn B|Nguyễn Minh C|Vũ Minh D|Chờ nhóm phản hồi|example.invalid',str([sh[1]for sh in out[1:]]))
 assert status['samples']['U']['sample_rows']==26 and status['samples']['D']['sample_rows']==39
 status['warnings']=['__xludf.DUMMYFUNCTION in imported template. Calculated IDs blank, E dashes and A1 has generic title. IDs are recorded independently in columns G and reports.']
 status['counts']=dict(checked)
 print(path,status['sha'],checked)
 print(status['samples'])
 return status
if __name__=='__main__':
 flag=sys.argv[1]; assert flag in ('candidate','final')
 p=P('rr_202416568/rr-checked.xlsx') if flag=='candidate'else FINAL/(RR+'.xlsx')
 put('rr-xml-'+flag,valid(p))
