"""Read-only workbook reconciliation. No connection to a Google account and no edits."""
from facts import *
import sys
from read import ET
from rechecked_links_202416568 import verified_links,verified_drive
def occupied(s):
 return {x:v for row in s[1].values()for x,v in row.items()}
def formulas(s):
 return {c.get('r'):[x.text,dict(x.attrib)]for c in s[4].findall('.//{*}c')if (x:=c.find('{*}f'))is not None}
def meta(s):
 return [{'rule':dict(v.attrib),'f':v.findtext('{*}formula1')} for v in s[4].findall('.//{*}dataValidation')],[v.get('ref') for v in s[4].findall('.//{*}mergeCell')]
def to_col(i,t):
 if i!=6:return t
 return re.sub(r'([J-Q])(?=[0-9])',lambda m:chr(ord(m[1])+4),t)
def main(tag):
 assert re.fullmatch('R[0-9]+',tag)
 p=A/f'preflight-{tag}.json';assert not p.exists()
 payload=js('RR_PENDING_SYNC_202416568')
 dest=FINAL/(RR+'.xlsx')
 report=js('quality-verify58')
 assert payload['identity']==idn==report['student']
 assert payload['name']==RR and payload['source']==ori and payload['folder']==group
 assert not payload['online_id'] and payload['status']=='BLOCKED'
 assert sha(dest)==report['output'][dest.name]['sha256']
 online=A/'R47-online.xlsx'
 assert sha(online)==next(x['digest']for x in js('recheck-R47')if x['key']=='online.xlsx')
 start=list(book(online)); first=list(book('sources/online.xlsx')); last=list(book(dest))
 m={'time':now(),'identity':idn,'local_only':True,'online_verified':False,'template':ori,'folder':group,'pending_sha256':sha(A/'RR_PENDING_SYNC_202416568.json'),'template_sha256':sha(online),'RR_sha256':sha(dest),'sheets':{}}
 assert len(first)==len(start)==len(last)==len(tab)==7
 total=Counter()
 public=verified_drive()
 evidence={v['url'] for k in ['dirs','files'] for v in public[k].values()}
 ledger={v['url']:v['status']for v in verified_links()}
 assert not evidence.intersection(ledger)
 source_all={q[1]for rows in payload['allLinks'].values()for record in rows for q in record['links']}
 assert source_all<=set(ledger)|evidence
 for i,(cur,base,old,output)in enumerate(zip(start,tab,first,last,strict=True)):
  nm=cur[0]
  assert all(x[0]==nm and x[1:4]==cur[1:4]and formulas(x)==formulas(cur) and meta(x)==meta(cur)for x in [base,old])
  assert output[0]==nm
  if i==0:
   assert occupied(output)==occupied(cur)and occupied(cur)['A13']==idn
   continue
  fields=payload['sheets'][nm]
  source={to_col(i,a):v for a,v in occupied(cur).items()}
  protected={to_col(i,a)for a in formulas(cur)}
  written=set(fields)
  assert not written&protected,(nm,written&protected)
  if i==6:
   # The XML serializes the first equation and 48 follower cells per shared range.
   original_overlap=set(fields)&set(formulas(cur))
   assert Counter(c[0]for c in original_overlap)=={'O':43,'P':43}
   assert set(fields)&set(cur[2])=={'O7','P7'}
   assert all(formulas(cur)[z][1]['t']=='shared'for z in original_overlap)
   m['before_DR_expansion_overlaps']=sorted(original_overlap)
   m['after_DR_expansion_overlaps']=sorted(written&protected)
   assert all(source[j+'6']==label for j,label in [('N','Ghi chú'),('O','Link sản phẩm'),('P','Số xác minh'),('Q','Mẫu đã kiểm tra'),('R','Mẫu PASS')])
   assert all(j+str(r) in protected for j in 'EST' for r in range(7,56))
   assert set('FGHIJKLM'[z]+'6' for z in range(8))<=written
  elif i==3:
   assert all(j+str(r)in protected for j in 'EOP'for r in range(7,56))
  placeholders={a for a in written if a in source and source[a]}
  if i in (1,4):
   expected={c+str(r)for r in ([7,8,9,12,21,22,23,29] if i==1 else [7,13])for c in 'DFG'}
  elif i in (2,5):
   expected={c+str(r)for r in ([7,8,9]if i==2 else [7])for c in ('CDEFGHIJKL'if i==2 else 'CDEFGHIJKLMNOPQRS')}
  else:expected={c+'6'for c in 'FGHI'}
  assert placeholders==expected,(nm,placeholders^expected)
  empty={a for a,x in fields.items()if x is None}
  assert all(a.startswith('L') and source[a]=='Chờ nhóm phản hồi'for a in empty)
  links={a:v['url']for a,v in fields.items()if type(v)==dict and 'url'in v}
  dates={a for a,v in fields.items()if type(v)==dict and 'vn'in v}
  assert set(links.values())<=evidence|set(ledger)
  assert all(re.fullmatch('[A-Z][1-9][0-9]*',a)for a in written)
  assert not any(a.endswith('35')for a in written) if i in (3,6) else True
  assert set(formulas(output))==protected|set(links)
  assert all(output[2][a].startswith('HYPERLINK("'+url+'"')for a,url in links.items())
  assert all(occupied(output).get(a,'')==''for a in empty)
  counts=dict(touched=len(written),protected=len(protected),filled_examples=len(placeholders),empty_examples=len(empty),links=len(links),dates=len(dates),new_inputs=len(written-placeholders))
  total.update(counts)
  m['sheets'][nm]=dict(**counts,overwrite_examples=sorted(expected),empty=sorted(empty),safe_after_layout_check=True)
  print(nm,counts,flush=True)
 assert total['touched']==949 and total['protected']==2335 and total['links']==255 and total['empty_examples']==4 and total['dates']==10
 assert total['filled_examples']==85 and total['new_inputs']==864
 m.update(total=total,sources_distinct=len(source_all),source_refs=sum(len(item['links']) for lst in payload['allLinks'].values() for item in lst),blocked_sources=sum(ledger.get(url,'HTTP_OK')!='HTTP_OK'for url in source_all),unlinked_root=dirs[''])
 p.write_text(json.dumps(m,indent=2,ensure_ascii=False),'utf8')
 print(total,'Source occurrences',m['source_refs'],'distinct',m['sources_distinct'],'blocked',m['blocked_sources'])
 print('Two exports match template. Zero formula overlap after expanding DR only. No online changes.')
if __name__=='__main__':main(sys.argv[1])
