from pathlib import Path as P
from collections import Counter
from zipfile import ZipFile
import re,json,datetime as dt,hashlib,subprocess
from read import book
from evidence import uf,df,ids,vn,clean,scan
A=P('AUDIT')
root=P('SHARE_202416568')
FINAL=P('../FINAL_OUTPUT')
DOC={'U':'SE_15_User_Review_Report.md','D':'SE_08_Developer_Review_Report.md'}
RR='IT3180 172880 – RR - 202416568'
ROLE={'U':'UR_SE_15','D':'DR_SE_08'}
rfull={'U':'UR','D':'DR'}
def rd(p):return P(p).read_text('utf-8-sig')
def js(n):return json.loads(rd(A/(n+'.json')))
def put(n,x): (A/(n+'.json')).write_text(json.dumps(x,ensure_ascii=False,indent=1),'utf8')
def sha(p):
 with P(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def now():return dt.datetime.now().astimezone().isoformat(timespec='seconds')
idn='SE_02 202416568 TRẦN THÁI MINH UR SE_15 DR SE_08'
GB={'U':'https://github.com/love2206nm/IT3180_Project','D':'https://github.com/DevVoid-echoi/group_8_software_engineering'}
CH={'U':'https://drive.google.com/file/d/1IRPuATtamUdS5WxBxqBsI-0sEDcFh0p3/view','D':'https://drive.google.com/file/d/1C1IiGQUlYj78OfUwYOe19hLp__B1nqGP/view'}
cold='https://drive.google.com/file/d/12EKXmbElzCopf43nmz0G3ramEF5gfnNi/view'
guide='https://docs.google.com/document/d/1Th31pCUD_C3ojJhbYKCHD8w8RVzZA4KC/edit'
ori='https://docs.google.com/spreadsheets/d/1dColpzZAImzJr6DfYBqeHf_qmDTK0fMxehGuweaL5bc/edit'
group='https://drive.google.com/drive/folders/1yrKlFk491L_zyOX2sF3oCXB8pQPBl3s-'
drive=js('drive')
files={P(k).name:v['url'] for k,v in drive['files'].items() if v['ok'] and v.get('same')}
assert len(files)>=70 and len(files)==len(set(files))
dirs={k:v['url'] for k,v in drive['dirs'].items()}
index=dirs['Evidence_Index']
log=js('cases-master')
case={k:{x['id']:x for x in log[k]} for k in ['U','B','F']}
ID={'U':ids(uf),'D':ids(df)}
assert ID['U']==log['uid'] and ID['D']==log['did']
u=case['U']['U01']['sha'];b=case['B']['D01']['sha'];f=case['F']['D01']['sha']
version={'U':u,'D':b}
def git(r,*args):return subprocess.check_output(['git','-C',r,*args],encoding='utf8').strip()
def rev(k,x):return git('sources/git'+('08' if k=='D' else '15'),'rev-parse',x)
syn={'U':js('15-0'),'D':js('08v2-0')}
tplt=next(P('../INPUT').glob('IT3180*.xlsx'))
tab=list(book(tplt))
assert tab[0][1][13]['A13']==idn and len(tab)==7
def anchor(k,p='',line='',tree=False):
 return GB[k]+('/tree/' if tree else '/blob/')+version[k]+'/'+p+('#L'+str(line) if line else '')
def ev(n):return files[n]
def link(title,url):return f'[{title}]({url})'
def mk(t):return str(t if t is not None else '—').replace('|','&#124;').replace('\n',' ').strip() or '—'
def table(cols,vals):
 return '\n'.join('| '+' | '.join(map(mk,r))+' |' for r in [cols,['---']*len(cols),*vals])
def basic(tab,r,c):return tab.get(str(r),{}).get(c+str(r),'')
def num(t):
 if t is None or t=='':return None
 if isinstance(t,str) and re.fullmatch(r'\d+(\.0+)?',t):return int(float(t))
 return t
def stamp(x):return dt.datetime.fromisoformat(x['time']).astimezone(dt.timezone(dt.timedelta(hours=7))).strftime('%d/%m/%Y %H:%M:%S')
def nuid(k,j):return ID[k][(uf if k=='U' else df)[j-1][1].split()[0]]
def urlpr(j):return GB['D']+'/pull/'+str(j)
def membernames(k):
 return [basic(syn[k][0],1,col) for col in ('EFGHIJKL' if k=='U' else 'FGHIJKLM')]
summary=js('reconcile')
DPR={x['n']:x for x in js('PR-checked')}
def raw_notes(k,r):
 if not r:return ''
 if k=='D' and r==42:return 'Bảy bảng trong init.sql và migration. Nhóm mô tả bốn tài khoản mẫu. Đã lược thông tin đăng nhập.'
 if k=='D' and r==43:return 'Nhóm chưa cung cấp địa chỉ chạy công khai. demo.md mô tả hai dịch vụ cục bộ. Đã lược thông tin đăng nhập.'
 if k=='U' and r==35:return 'README có hướng dẫn chạy cục bộ và dữ liệu dùng thử. Đã lược thông tin đăng nhập.'
 return basic(syn[k][0],r,'M' if k=='U' else 'N').replace('\n',' ').strip()
def source_notes(k,r):
 c=syn[k][0].get(str(r),{})
 return [(a,t) for a,t in c.items() if a[0]>=('N' if k=='U' else 'O') and a[0]<='T']
def objlink(k,r):
 return [(a,syn[k][2][a]) for a,t in source_notes(k,r) if a in syn[k][2]]
def safev(s):
 s=clean(s).replace('`.env`','tệp cấu hình').replace('.env.example','mẫu cấu hình').replace('.env','tệp cấu hình')
 return s
def validate_public(s):
 scan(s)
 for k in 'UD':
  for name in membernames(k):
   if name in s:raise ValueError('Tên thành viên chưa ẩn')
 assert not re.search(r'(?i)@[a-z0-9.-]+\.(?:com|vn|net)|[A-Za-z]:\\|file:///|localhost|127\.0\.0\.1|teams-assign|/sites/20261|claude\.ai/chat/|[?&]ouid=',s)
def template_label(k,row):return tab[3 if k=='U' else 6][1].get(row,{}).get('B'+str(row),'')
def artifact_counts():
 t=summary['15']
 src=P('run15/tests')
 data={h:sum(len(re.findall(r'^\s*(?:it|test)\s*\(',rd(p),re.M)) for p in (src/h).rglob('*.test.ts')) for h in ('domain','application','presentation','infrastructure','e2e')}
 assert sum(data.values())==159 and len(list((src/'mock-data').glob('*.mock.ts')))==5
 assert len(t['us'])==26 and len(t['ac'])==len(t['tc'])==58
 assert summary['08']['icu']==summary['08']['fixicu']==[155,20,87,[],[]]
 pb={x[0]:x[1] for x in re.findall(r'^\d+ (US[\d.]+) .*? \| (Done|To Do)\s*$',rd(A/'08v2-0-O3-0.txt'),re.M)}
 sb={}
 for k in range(3):
  for x,y in re.findall(r'^\d+ (US[\d.]+) .*? \| (Done|To Do)\s*$',rd(A/f'08v2-0-O4-{k}.txt'),re.M):sb[x]=y
 usdocs=set(re.findall(r'^(US[\d.]+)\s*$',rd(A/'08v2-0-O5.txt'),re.M))
 assert len(pb)==55 and pb==sb and usdocs=={i for i,v in pb.items() if v=='Done'}==set(summary['08']['trace'])
 assert len(set(re.findall(r'^Hình 5\.(\d+)',rd(A/'08v2-0-O6.txt'),re.M)))==10
 assert sum(1 for p in P('run08/tests/report/evidence').rglob('*') if p.is_file() and p.suffix in ['.jpg','.log'])==39
 assert all(len(js(x+'-frames')['times'])==12 for x in ['15-0-N51']+['demo08-'+str(i) for i in range(4)])
 return {'UR_declarations':data,'DR_PB':pb,'DR_SB':sb,'DR_US':sorted(usdocs)}
if __name__=='__main__':
 totals=artifact_counts();put('counts-final',totals);print(totals['UR_declarations'],Counter(totals['DR_PB'].values()))
