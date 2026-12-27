from read import *
import subprocess as sp, hashlib,datetime as dt,html,collections
A=Path('AUDIT');S=Path('sources')
def read(n):return (A/n).read_text('utf8')
def dat(n):return json.loads(read(n+'.json'))
def git(t,*args):return sp.check_output(['git','-C',t,*args],encoding='utf8').strip()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def clean(s):return str(s).replace('|','¦').replace('\n',' ')
def table(h,rs):return '\n'.join('| '+' | '.join(map(clean,r))+' |' for r in [h,['---']*len(h),*rs])+'\n'
def link(s,u):return '['+s+']('+u+')'
t=dt.datetime.now().astimezone().isoformat(timespec='seconds')
u={'15':'https://github.com/love2206nm/IT3180_Project','08':'https://github.com/DevVoid-echoi/group_8_software_engineering'}
links=[json.loads(l) for l in read('links.jsonl').splitlines()]
out=['# Nguồn và giới hạn kết luận · SE_02 202416568 Trần Thái Minh',t+' · xem thêm RESOLVED_ASSIGNMENT.md, input.csv, links.jsonl và EXECUTION_LOG.md.',
'Bảng lớp tại dòng GitHub 14, 18 thiếu J. Kiểm tra thư viện Drive, toàn bộ tab, danh sách nhánh, tài liệu bàn giao, lịch sử, API releases và tags. Không có tag hoặc release chỉ định mốc giao. Không đủ chứng cứ gắn một cặp commit cho V1/V2. Các kết quả sau chỉ thuộc snapshot ghi rõ. V1 NOT PROVIDED và V2 AMBIGUOUS cho cả hai kho. Nhãn lịch sử không thay thế chứng cứ bàn giao.',
'## Checklist và tài liệu lớp',
'Giảng viên, [hướng dẫn chính](https://docs.google.com/document/d/1Th31pCUD_C3ojJhbYKCHD8w8RVzZA4KC/edit), Last-Modified 23/12/2026 11:06:38 GMT, bản đọc AUDIT/guide.txt. Context v4, bảng phân công, mẫu đính kèm và bản xuất RR trực tuyến đã kiểm tra. Tìm trong các tệp lớp, liên kết hướng dẫn và nguồn công khai của HUST cho IT3180 172880. Chưa có hướng dẫn riêng HD-DR05/09 hay thông báo thay thế lịch trong phạm vi đọc được. Không suy diễn từ việc chưa tìm thấy.']
for i,n in re.findall(r"'([\w-]{32,})': '(172880_SE_[^']+)'",read('download.log')):
 f='15' if '_15_' in n else '08v2' if 'v2' in n else '08'
 p=S/(f+'.xlsx')
 out.append('- '+link(n,'https://drive.google.com/file/d/'+i+'/view')+' · '+next(s.partition('attachment')[0] for s in read('download.log').splitlines() if s.startswith(f+'.xlsx '))+' · '+', '.join(x[0] for x in book(p))+' · SHA-256 '+sha(p))
out+=['SE_15 có một checklist. Dùng tab Checklist, kiểm thêm Commits & PRs và Thành viên & Đóng góp. Không có Product Vision trong bảng, đọc tệp riêng trong kho. SE_08 chọn ver2 trong Checklistv2 vì có ghi Update dòng 56, liên kết Prototype và trùng bảng ver2 trong workbook nhiều tab. Dùng lại tab lịch sử PR và thành viên từ tệp nhiều tab. Giá trị thay đổi so với ver1 tại dòng 4, 6, 56, 57. So cùng cột và địa chỉ, giữ nguyên link bổ sung.','## Mốc Git']
for k,items in {'15':['60934bb','ad74a54','b9b6ab0','12d9233','6bdae0f','124159d','d6f3af6'],'08':['2326ba2','edff671','7d7f8cc','2f6260b','4bf6b48','bb662d0']}.items():
 repo='run'+k
 out.append('### SE_'+k+' · '+link('kho',u[k])+' · nhánh main')
 out.append(table(['Commit','Giờ tác giả','Giờ commit','Diễn giải'],[[link(h,u[k]+'/commit/'+h),a,c,s] for x in items for h,a,c,s in [git(repo,'log','-1','--format=%H%x09%aI%x09%cI%x09%s',x).split('\t',3)]]))
 out.append('Bản chạy tại '+git(repo,'rev-parse','HEAD')+' · cây '+git(repo,'rev-parse','HEAD^{tree}')+' · bản lưu sources/original'+k+'.zip SHA-256 '+sha(S/('original'+k+'.zip'))+'.')
 if k=='15':out.append('[CI 58](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) và bản chạy chênh '+git(repo,'diff','--name-only','124159d','HEAD')+'. [Demo công khai](https://it3180-project.onrender.com/) trả trang DeliveryHub nhưng chưa xác nhận SHA. Chỉ thử giao dịch trên 127.0.0.1:46568.')
 else:out.append('Tree tại bb662d0 là '+git(repo,'rev-parse','bb662d0^{tree}')+'. Hai mốc cùng nội dung, có lần sửa rồi hoàn tác ở giữa. O43 chưa công bố demo trực tuyến. Dùng API/UI gốc 46569/46570. Bản sửa khảo sát tách riêng tại '+git('fix08','rev-parse','HEAD')+', 46571/46572, không phải V2.')
 paths=git(repo,'ls-tree','-r','--name-only','HEAD').splitlines()
 out.append(table(['Tài liệu trên snapshot cố định','Lần thay đổi cuối tại snapshot'],[[link(p,u[k]+'/blob/'+git(repo,'rev-parse','HEAD')+'/'+p.replace(' ','%20')),git(repo,'log','-1','--format=%H %cI','--',p)] for p in paths if (p.startswith(('docs/','tests/report/','tests/cases/','database/')) or p=='README.md' or p.endswith('.pdf')) and not p.endswith(('.jpg','.png','.svg')) and not p.startswith('"')]))
 out.append('Danh sách ref lúc tải')
 out.append('~~~\n'+read('refs'+k+'.txt')+'\n~~~')
out.append('## Tài liệu ngoài Git và liên kết nhúng')
out.append('Dấu giờ dưới đây theo phản hồi máy chủ, không mặc định là giờ tác giả. O2 và O5 xuất tài liệu không kèm revision đáng tin, ghi mã băm bản đọc riêng. Chrome Tiến Nam lúc 05:02 +07 ngày 27/12 từ chối SharePoint N3 và đòi đăng nhập Claude O54. PDF 13 trang trong kho là nguồn slide thay thế. Danh sách phiên bản báo lỗi xem hai báo cáo.')
out.append(table(['Vị trí','Liên kết','HTTP hoặc đối chiếu Git','Revision hoặc dấu giờ nếu có'],[[x[0],link('Mở',x[1]),x[2],str(x[3] or 'NOT PROVIDED') if len(x)>3 else 'Xem links.jsonl'] for x in links]))
for p in S.glob('08v2-0-O*'):out.append('- '+p.name+' · SHA-256 '+sha(p))
out.append('## Thay đổi checklist và commit rút gọn')
for f in ['08-0','08-1']:
 orig,new=dat(f),dat('08v2-0')
 for typ,j in [('giá trị',0),('công thức',1),('link',2)]:
  a,b=[({c:v for r in d[j].values() for c,v in r.items()} if j==0 else d[j]) for d in [orig,new]]
  out.append(f+' so với 08v2-0 · '+typ+' · lệch '+', '.join(sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))) if a!=b else f+' · '+typ+' trùng.')
for k,src in [('15',['15-0','15-1','15-2']),('08',['08-0','08-1','08-2','08-3','08v2-0'])]:
 commits=git('run'+k,'rev-list','--all').splitlines()
 refs=collections.defaultdict(list)
 for nm in src:
  for row in dat(nm)[0].values():
   for cell,v in row.items():
    for val in re.findall(r'(?<![0-9a-zA-Z])([0-9a-f]{7,40})(?![0-9a-zA-Z])',v):
     if re.search('[a-f]',val):refs[val].append(nm+'!'+cell)
 out.append('### SE_'+k)
 out.append(table(['Mốc','Nguồn','Đối chiếu trong git rev-list --all'],[[x,', '.join(pos),h[0] if len(h)==1 else 'AMBIGUOUS' if h else 'NOT PROVIDED'] for x,pos in refs.items() for h in [[c for c in commits if c.startswith(x)]]]))
(A/'INPUT_INVENTORY.md').write_text('\n\n'.join(out)+'\n','utf8')
print('Inventory',len(links),'links',len(out),'entries')
for p in Path('run08/docs').glob('*/*.drawio'):
 tree=ET.parse(str(p));parts=[]
 for page in tree.findall('.//diagram'):
  parts.append('## '+str(page.get('name')))
  for n in page.findall('.//mxCell'):
   value=html.unescape(re.sub('<[^>]*>',' ',n.get('value','')))
   if value.strip():parts.append(n.get('id','')+' | '+' '.join(value.split()))
 (A/('model-'+p.name[:2]+'.txt')).write_text('\n'.join(parts),'utf8')
print('Extracted UML and ERD')
