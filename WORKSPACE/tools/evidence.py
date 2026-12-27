from pathlib import Path as P
import json,re,hashlib,datetime as dt,shutil,collections
A=P('AUDIT');E=P('SHARE_202416568')
UR='UR_SE_15';DR='DR_SE_08';B='before2';F='after1'
U=['urcreate1','urdispatch1','urship1','urmore1','urverify1','urcontrol1','urfilter1']
def read(n):return (A/n).read_text('utf8').strip()
def lines(d):return [json.loads(l) for l in read(d+'/cases.jsonl').splitlines()]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def md(v):return str(v).replace('|','¦').replace('<','&lt;').replace('>','&gt;').replace('\n',' ').strip()
def table(cols,rs):return '\n'.join('| '+' | '.join(map(md,row))+' |' for row in [cols,['---']*len(cols),*rs])
def vn(x):return dt.datetime.fromisoformat(x['time']).astimezone(dt.timezone(dt.timedelta(hours=7))).strftime('%H:%M:%S')
uf=[('UR04-B03','U05 U47'),('UR04-B02','U08 U44'),('UR04-B02','U09 U45'),('UR02-B01','U15 U46'),('UR05-B01','U17 U43'),('UR03-B03','U30 U31'),('UR05-B02','U41 U49')]
df=[('DR07-01','D10 D11'),('DR03-01','D12')]
def ids(lst):return {c:f'202416568-{task}-{i:02}' for i,(task,cases) in enumerate(lst,1) for c in cases.split()}
uid=ids(uf);did=ids(df)
def clean(v):
 v=re.sub(r'\b0[1-9][0-9]{8}\b','[số thử đã che]',v)
 v=re.sub(r'(?im)^(.*?Z )staff\.cg ',r'\1nhan-vien ',v)
 v=re.sub(r'(?im)^(.*?Z )manager\.cg ',r'\1quan-ly ',v)
 v=re.sub(r'(?im)^(.*?Z )shipper0([12]) ',r'\1giao-\2 ',v)
 return v
def scan(v):
 for pat in [r'\b0[1-9][0-9]{8}\b',r'[\w.+-]+@[\w.-]+\.[a-z]{2,}',r'(?i)(?:[a-z]:\\|\.env\b|bearer\s+\S+|https?://localhost|authorization:|cookie[=:]|password\s*[:=]|postgres(?:ql)?://|access_token=|api[_-]?key=|-----BEGIN [A-Z ]*PRIVATE KEY)']:
  if re.search(pat,v):raise ValueError('RESTRICTED '+pat)
def write(to,v):
 to.parent.mkdir(parents=True,exist_ok=True)
 if isinstance(v,str):v=clean(v);scan(v);v=(v.strip()+'\n').encode('utf8')
 if to.exists():assert to.read_bytes()==v,to
 else:to.write_bytes(v)
def gen():
 u=sorted([v for t in U for v in lines(t)],key=lambda x:x['id']);b,f=lines(B),lines(F)
 assert [v['id'] for v in u]==[f'U{i:02}' for i in range(1,51)]
 assert {v['id'] for v in u if v['result']=='FAIL'}==set(uid)|{'U38'}
 assert {v['id'] for v in b if v['result']=='FAIL'}==set(did)
 assert [v['id'] for v in b]==[v['id'] for v in f]==[f'D{i:02}' for i in range(1,15)] and all(v['result']=='PASS' for v in f)
 assert all(x['sha']==g[0]['sha'] for g in [u,b,f] for x in g)
 (A/'cases-master.json').write_text(json.dumps({'U':u,'B':b,'F':f,'uid':uid,'did':did},ensure_ascii=False,indent=1),'utf8')
 restricted=[];actual=[]
 for name in json.loads(read('screenlist.json')):
  d,n=name.split('/');src=A/name
  if any(n.startswith(p) for p in ('D03-appointment','D04-pending','U44-','U45-','U46-','U47-')):
   restricted.append(name+' · RESTRICTED · có chuỗi giống thông tin liên hệ thử ở màn hình, dùng kết quả đã lọc thay thế.')
   continue
  role=UR if d in U else DR
  target=(('B-' if d==B else 'F-') if role==DR else '')+n
  write(E/role/'Screenshots'/target,src.read_bytes());actual.append([name,target,h(src)])
 (A/'restricted-screens.txt').write_text('\n'.join(restricted),'utf8')
 (A/'screen-hashes.json').write_text(json.dumps(actual,indent=1),'utf8')
 for g,role,name,prefix,logs in [(u,UR,'U-CASES','U',U),(b,DR,'D-BASE','B',[B]),(f,DR,'D-FIX','F',[F])]:
  out=E/role
  ver=g[0]['sha'];t='UR · Delivery Hub' if g==u else 'DR · Cho & Nhận · '+('gốc' if g==b else 'bản sửa cục bộ')
  text=['# '+name+' · '+t,'Ngày 27/12/2026, giờ Việt Nam (UTC+7). Tất cả tài khoản, đơn và giao dịch dùng cho kiểm thử cô lập. Tác nhân hỗ trợ chạy, sinh viên cần tự xác minh.','Commit '+ver+'. Mốc khảo sát, chưa có căn cứ xác nhận V1/V2.']
  if g==u:
   text+=['50 phép đo thô, 35 PASS và 15 FAIL. U38 kiểm sai tiêu chí. Sau khi loại U38 còn 49 lượt hợp lệ gồm 35 PASS, 14 FAIL thuộc 7 phát hiện. Ca lặp giữ nguyên mã phát hiện.','U38 yêu cầu menu Đơn hàng trên trang chủ trong khi trang này có đường về bàn làm việc. U48 kiểm đúng việc duy trì phiên. U41 đọc thông báo trước khi xử lý xong, xem ảnh và U49 đã chờ kết quả. U50 tìm bằng số điện thoại thử của người nhận, đối chiếu tên hiển thị. GPS và URL biên nhận tại U24 là dữ liệu mô phỏng.','Hướng dẫn tái lập trên CSDL thử riêng có hai người giao đang hoạt động. Nhập phiếu gửi và nhận với tên mẫu, hai số di động 10 chữ số thử khác nhau, cùng trạm. Ghi mã mới cho từng lần. Thử nhập nguyên chuỗi ở U08, U09 và gõ tuần tự ở U44. Với U45 chèn cả chuỗi âm. Dùng mã U01 cho bàn giao, tra cứu và đối soát. Ảnh giao diện đã che một số vùng.']
  else:text+=['14 ca. '+('11 PASS và 3 FAIL thuộc 2 phát hiện.' if g==b else '14 PASS. D10–D12 đổi từ FAIL sang PASS.')+' D07 có thể thắng theo một trong hai thứ tự. Chỉ chấp nhận một kết quả 200, một 409 và cặp trạng thái khớp. D08 và D12 mô phỏng lỗi HTTP trong trình duyệt.','A tạo bài thử. B và C xin nhận. D tạo 13 bài Sách thực hành 01–13, E gửi yêu cầu theo thứ tự, đánh dấu riêng 11 đã đọc. Sau khi kiểm lọc, mở lại tất cả. D12 chỉ trả 503 đúng lần đánh dấu đầu tiên cho thông báo số 13, sau đó D13 dùng API thật. Không thực hiện trên dịch vụ công khai.']
  text.append(table(['Ca','Giờ','Kết quả thô','Finding ID đối chiếu'],[(x['id'],vn(x),x['result'],(uid if role==UR else did).get(x['id'],'Loại trừ theo U48' if x['id']=='U38' else '—')) for x in g]))
  for x in g:
   cid=x['id'];pics=[n for _,n,_ in actual if n.startswith(('' if prefix=='U' else prefix+'-')+cid+'-')]
   text+=['## '+cid+' · '+x['story']+' · '+x['result'],table(['Mục','Nội dung'],[['Vai',x['role']],['Khởi tạo',x['init']],['Thao tác',x['steps']],['Kỳ vọng',x['expected']],['Thực tế',x['actual']],['Minh chứng',name+'#'+cid+' · '+prefix+'-HTTP'+(' · '+', '.join(pics) if pics else '')]])]
  write(out/('Test_Cases_Results' if role==UR else 'Test_Results')/(name+'.md'),'\n\n'.join(text))
  http='\n'.join('# '+d+' · UTC\n'+read(d+('/http.log' if role==UR else '/api.log')) for d in logs)
  write(out/'Logs'/(prefix+'-HTTP.txt'),'# '+t+' · '+ver+'\n# Các yêu cầu đã ghi nhận. Không chứa header hay nội dung body. HTTP 200 không tự chứng minh nghiệp vụ đạt.\n'+http)
  tests=['seeded15','e2e15'] if role==UR else [k+('-icu' if g==b else '-fixicu') for k in ('frontend','pytest','system')]
  logs2=['# '+t+' · '+ver,'Trích xuất các dòng kết quả, đã lược bỏ cấu hình, thông tin phiên và dữ liệu seed.']
  for n in tests:
   src=A/(n+'.log');logs2+=['\n## '+n+' · SHA-256 log gốc '+h(src)]
   rows=[l for l in read(n+'.log').splitlines() if re.search(r'(^ℹ |^PASS:|^ *✓ | PASSED\s+|^=+ \d+ passed|^\S+-[0-9]+\s+Đạt|^155/155|^✔ )',l)]
   logs2+=[x.replace('shared Bearer token','shared [auth mechanism]').split(' Kết quả: ..')[0] for x in rows];print(n,len(rows),rows[-1][:92])
  write(out/'Logs'/(prefix+'-SUITES.txt'),'\n'.join(logs2))
 write(E/DR/'Code_Patches'/'D-PATCH-notifications.patch',(A/'notifications.patch').read_bytes())
 assert not (E/DR/'Code_Patches'/'D-PATCH-notifications.patch').read_bytes().startswith(b'\xef\xbb\xbf')
 print('Staged',len(actual),'screenshots, restricted',len(restricted),sum(1 for x in E.rglob('*') if x.is_file()),'files')
if __name__=='__main__':gen()
