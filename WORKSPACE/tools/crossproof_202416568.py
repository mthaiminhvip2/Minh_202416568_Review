"""Ledger checks for oral defence. Does not write to Google, Excel, repositories or DB."""
from facts import *
import subprocess,sys,re,io
from collections import defaultdict
def stored():
 data=js('persisted-R38')
 assert data['scope']=='PostgreSQL se02_202416568' and data['read_only']
 assert rd(A/'stored38.log').count("'se02_202416568', 'on', 56568")==3
 obs=data['U']['existing_orders']
 assert len(obs)==15 and data['U']['confirmed']==250000
 for code,t in obs.items():
  r=json.loads(case['U'][code]['actual'])
  assert [t[c] for c in ['grams','fee','cod']]==[int(float(r[c]))for c in ['g','fee','cod']]
 for c in ['U01','U06']:
  assert obs[c]['states']==['AT_HUB','OUT_FOR_DELIVERY','DELIVERED']
 assert data['U']['settlements']=={'U01':[{'status':'CONFIRMED','amount':240000}], 'U06':[{'status':'REJECTED','amount':10000},{'status':'CONFIRMED','amount':10000}]}
 assert all(obs[c]['fee']==20000 for c in ['U05','U06','U47'])
 assert obs['U09']['cod']==125000 and obs['U45']['cod']==80000
 assert obs['U08']['grams']==500 and obs['U44']['grams']==5000
 assert obs['U15']['fee']==obs['U46']['fee']==16010000
 assert obs['U01']['fee']==20000 and obs['U02']['fee']==25000 and obs['U13']['fee']==30000
 assert 41*61*2==5002 and 40*25*5==5000
 assert 20000+5000*((5002-5000+2499)//2500)==25000
 assert 20000+5000*((200**3-5000+2499)//2500)==16010000
 output={'at':data['time'],'U':{'orders':len(obs),'confirmed':data['U']['confirmed']}}
 old=json.loads(rd(A/'before1/cases.jsonl').splitlines()[0])
 assert old['id']=='D01' and json.loads(old['actual'])[0]==1
 for k,folder in [('B','before2'),('F','after1')]:
  values=data[k]; raw=rd(A/folder/'api.log')
  pid=json.loads(case[k]['D01']['actual'])[0]
  assert pid==(2 if k=='B' else 1)
  assert raw.count(f' POST /posts/{pid}/requests 201')==2 and f' GET /posts/{pid}/handover 200' in raw
  match=[v for v in values['D05'] if v[0]==pid]
  assert len(match)==1 and match[0][1:]==['given',['accepted','rejected'],['completed'],['2027-01-12 06:30'],1]
  assert len(values['D06'])==1 and values['D06'][0][1]=='reserved' and set(values['D06'][0][2])=={'accepted','cancelled'} and values['D06'][0][3]==['cancelled','pending']
  id6=values['D06'][0][0]
  assert raw.count(f' POST /posts/{id6}/requests 201')==2
  tr,request,post=json.loads(case[k]['D07']['actual'])
  assert sorted(tr)==[200,409] and len(values['D07'])==1
  id7=values['D07'][0][0]
  assert f' GET /posts/{id7}/requests 200' in raw and values['D07'][0][1:4]==[post,[request],['pending'] if request=='accepted'else []]
  service,link,last=json.loads(case[k]['D13']['actual'])
  assert service and f'postId={last}' in link and values['D14']==[[13,13,0,last-12,last]]
  assert all(f' POST /posts/{j}/requests 201'in raw for j in range(last-12,last+1))
  if k=='F':
   assert len(values['D18'])==1 and values['D18'][0][:3]==[25,25,0] and values['D18'][0][4]-values['D18'][0][3]==24
  output[k]={'matched_post':pid,'excluded_same_title':len(values['D05'])-1,'D06':id6,'D07':id7,'D14':values['D14'][0][:3],'D18':values.get('D18')}
 return output
def archives():
 result={}
 for key,num in [('U','15'),('D','08')]:
  repo='sources/git'+num
  main=version[key]
  zpath=P(f'sources/original{num}.zip')
  assert sha(zpath) in rd(A/'INPUT_INVENTORY.md')
  tree=subprocess.check_output(['git','-C',repo,'ls-tree','-rz',main]).decode('utf8')
  blobs={}
  for item in tree.strip('\0').split('\0'):
   meta,path=item.split('\t',1);mode,kind,obj=meta.split()
   assert kind=='blob'
   blobs[path]=obj
  with ZipFile(zpath)as z:
   assert z.testzip() is None and z.comment.decode()==main
   paths={i.filename for i in z.infolist() if not i.is_dir()}
   assert paths==set(blobs),(num,len(paths),len(blobs),len(paths-set(blobs)),len(set(blobs)-paths))
   def as_blob(content):
    return hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
   crlf=[]
   regen=subprocess.check_output(['git','-C',repo,'archive','--format=zip',main])
   with ZipFile(io.BytesIO(regen)) as fresh:
    assert set(fresh.namelist())==set(z.namelist())
    for name in sorted(paths):
     content=z.read(name)
     assert fresh.read(name)==content,(name,'git archive differs')
     if as_blob(content)==blobs[name]:continue
     assert b'\x00' not in content and b'\r\n' in content and as_blob(content.replace(b'\r\n',b'\n'))==blobs[name],(name,'other than autocrlf')
     crlf.append(name)
  print(num,'Git archive same bytes',len(paths),'raw blob same',len(paths)-len(crlf),'CRLF only',len(crlf),flush=True)
  result[key]={'commit':main,'count':len(blobs),'archive':sha(zpath),'git_archive_exact':len(paths),'blob_exact':len(paths)-len(crlf),'crlf_only':len(crlf),'paths_crlf':crlf}
 return result
def expected():
 rr=list(book(FINAL/(RR+'.xlsx')))
 output={}
 for k,i in [('U',1),('D',4)]:
  role=rfull[k];grp='SE_15' if k=='U'else 'SE_08'
  titles={}
  for name,values,fs,*_ in rr[i:i+3]:
   assert values[2]['B2']==idn
   header=fs['A1'].replace('""','"')
   key=re.search(r'REGEXEXTRACT\(TO_TEXT\(\$B\$2\),"([^"]+)"',header)[1]
   assert re.search(key,idn)[1]==grp
   titles[name]=grp
  _,rv,rf,*_=rr[i];_,fv,ff,*_=rr[i+1]
  idexpr=ff['A7'].replace('""','"')
  assert 'ARRAYFORMULA' in idexpr and 'ROW(C7:C999)-ROW(C7)+1' in idexpr and 'LEFT(C7:C999,4)' in ff['B7']
  key=re.search(r'REGEXEXTRACT\(TO_TEXT\(\$B\$2\),"([^"]+)"',idexpr)[1]
  person=re.search(key,idn)[1]
  assert person=='202416568'
  ids={};mapped=defaultdict(list);review={}
  for row,vals in fv.items():
   if row<7 or not vals.get('C'+str(row)):continue
   c=vals['C'+str(row)];v=person+'-'+c+f'-{row-6:02}'
   assert vals['B'+str(row)]==c[:4] and v in vals['G'+str(row)]
   mapped[c].append(v)
   ids['A'+str(row)]={'expected':v,'expected_B':c[:4],'excel_A':vals.get('A'+str(row))}
  for j,vals in rv.items():
   if j<7 or not vals.get('B'+str(j)):continue
   sub=vals['B'+str(j)]
   if sub not in mapped:continue
   pos='E'+str(j)
   assert 'TEXTJOIN' in rf[pos] and 'FILTER' in rf[pos] and f'=B{j}' in rf[pos]
   assert all(v in vals['G'+str(j)] for v in mapped[sub])
   review[pos]={'expected':', '.join(mapped[sub]),'excel_E':vals.get(pos)}
  assert len(ids)==(8 if k=='U'else 2)
  assert len(review)==(6 if k=='U'else 2)
  assert set(v['expected']for v in ids.values())==set(', '.join(v['expected']for v in review.values()).split(', '))
  output[role]={'A1_groups':titles,'findings':ids,'record':review}
 return output
def main(label):
 assert re.fullmatch('[A-Z0-9]+',label) and not (A/f'cross-{label}.json').exists()
 out={'time':now(),'student':idn,'RR':sha(FINAL/(RR+'.xlsx')),'note':'Projected using template regex and ID rules. No live calculation in Google Sheets.'}
 out['stored']=stored()
 print('stored',out['stored'],flush=True)
 out['expected']=expected()
 print('projected',[(k,len(v['findings']),list(v['record'])) for k,v in out['expected'].items()],flush=True)
 out['archives']=archives()
 print('Git objects in original ZIP archives verified',flush=True)
 put('cross-'+label,out)
if __name__=='__main__':main(sys.argv[1])
