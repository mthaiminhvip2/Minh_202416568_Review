from findings import *
import sys
manifest='EVIDENCE_MANIFEST.md'
dest=root/'Evidence_Index'/manifest
dest.parent.mkdir(exist_ok=True)
data={n:v for n,v in drive['files'].items() if P(n).name!=manifest}
assert len(data)==75 and len({v['id'] for v in data.values()})==75 and not drive['missing']
assert all(v['ok'] and v['same'] and v['preview'] and v['download']==v['sha256']==sha(root/n) and v['title']==P(n).name+' - Google Drive' for n,v in data.items())
assert Counter(n.split('/')[0] for n in data)=={ROLE['U']:51,ROLE['D']:24}
assert {n for n in data}=={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p!=dest}
stamp_date=dt.datetime.fromisoformat(max(v['at'] for v in data.values()))
assert all(dt.datetime.fromisoformat(v['at']).date()==stamp_date.date() for v in data.values())
details={
 DOC['U']:('U-REPORT','Nghiệm thu 7 US, 15 AC, đối chiếu quy trình và 8 phát hiện.'),
 DOC['D']:('D-REPORT','Kiến trúc, dữ liệu, truy vết, đóng góp và hai sửa đổi L2.'),
 'U-CASES.md':('U-CASES','U01–U50. Loại U38 do tiêu chí không phù hợp. 35 đạt và 14 trượt trên 49 lượt còn lại.'),
 'U-SUPP.md':('U-SUPP','U51–U57. Sáu lượt đạt. U57 trượt ở bước chọn đơn đã thu.'),
 'D-BASE.md':('D-BASE','D01–D14 trên bản gốc. Đạt 11/14. D10, D11 và D12 trượt.'),
 'D-FIX.md':('D-FIX','Cùng D01–D14 trên bản sửa. Đạt 14/14.'),
 'F-EXTRA.md':('F-EXTRA','Chỉ chạy trên bản sửa. Đạt 4/4 ca D15–D18 về phân trang, xử lý chậm và thử lại.'),
 'D-PATCH-notifications.patch':('D-PATCH-notifications','Bản vá chuông thông báo trong header.js. Đã kiểm khả năng áp dụng trên bản gốc.')}
for key in 'UBF':
 details[key+'-SUITES.txt']=(key+'-SUITES','Kết quả chạy lại 144 kiểm thử nội bộ và 15 E2E.' if key=='U' else 'Kết quả 20 ca frontend, 87 ca pytest và 155 ca hệ thống.')
 details[key+'-HTTP.txt']=(key+'-HTTP','Nhật ký phương thức, đường dẫn và trạng thái HTTP đã lọc.')
descriptions={
 'U01':'Đơn chuẩn 1.000 g và COD 240.000 đ','U02':'Khối lượng 1.001 g, cước sang bậc tiếp','U03':'Kiện nhỏ nhất trong mẫu','U04':'Ngưỡng đúng 50.000 g','U05':'Quy đổi 1.000,4 g, thu thiếu 5.000 đ','U06':'Đối chứng quy đổi đúng 1.000 g','U08':'Nhập 50.001 g, phiếu vẫn phát hành','U09':'COD âm trở thành khoản thu dương','U10':'COD 50.000.001 đ bị chặn','U15':'Cước tự tính 16.010.000 đ vẫn được lưu','U16':'Đối chiếu đơn trên danh sách','U17':'Nhân viên thiếu lựa chọn người giao','U18':'Quản lý gán được ba đơn','U21':'Nhập kho với mã không có','U22':'Chuyến giao và kiểm tra tiền thu sai','U23':'Chặn địa chỉ ảnh giao hàng không hợp lệ','U24':'Xác nhận giao, ảnh thử và tọa độ giả lập','U25':'Lịch sử công khai đã che thông tin','U26':'Mã tra cứu không hợp lệ','U27':'Phản hồi khi không tra được mã','U28':'Đối chiếu trạng thái và ba mốc giao','U29':'Quét lại đơn đã kết thúc','U30':'Nhãn mới nhất của đơn đã giao','U31':'Nhãn mới nhất của đơn đang giao','U32':'Đơn chỉ có một mốc làm đối chứng','U33':'Lập phiên COD 240.000 đ','U34':'Chặn phiên trùng trong lúc chờ','U35':'Duyệt đúng quản lý cùng trạm','U36':'Chặn nộp lại sau khi xác nhận','U37':'Bỏ số 0 đứng đầu khi nhập tiền','U38':'Kiểm menu tại trang chủ, thay bằng U48','U40':'Nhập kho từ trạng thái CREATED','U41':'Quét lại theo trình tự slide, xem thêm U49','U43':'Lặp với nhân viên và hai người giao hợp lệ','U48':'Phiên vẫn hợp lệ khi trở về bàn làm việc','U49':'Đợi đủ phản hồi khi quét lại đơn tại kho','U50':'Tìm đơn theo tên khách trong dữ liệu thử','U57':'Hai đơn đã thu vẫn cộng 250.000 đ vào tổng. Đã che phần liên hệ.',
 'D04':'Hoàn tất trao đồ và kiểm đếm đánh giá','D05':'Trạng thái cuối từ phía người nhận','D08':'Phản hồi khi phiên hết hạn giả lập','D10':'Khả năng xem thông báo thứ 13','D11':'Lọc theo trạng thái đọc và giữ tổng chưa đọc','D12':'Xử lý khi đánh dấu đã đọc nhận lỗi 503 giả lập'}
suffix={'input':'dữ liệu nhập','result':'kết quả','route':'tuyến giao','cod':'nhập tiền','ready':'trước xác nhận','done':'sau xác nhận','complete':'trước đánh giá','rated':'sau đánh giá','bell':'trang đầu','page2':'trang hai','read':'đã đọc','unread':'chưa đọc'}
def row(path,item):
 p=P(path);k='U' if p.parts[0]==ROLE['U'] else 'D';n=p.name
 v='U' if k=='U' else 'B+F' if n==DOC['D'] or n.endswith('.patch') else 'F' if n.startswith(('D-FIX','F-')) else 'B'
 if n in details:code,desc=details[n]
 else:
  code=p.stem;key=re.search('[UD][0-9]{2}',code)[0];x=case[v][key]
  assert x['sha']==dict(U=u,B=b,F=f)[v]
  tag=suffix.get(code.split('-')[-1]);result=x['result'] if key!='U38' else 'LOẠI'
  desc=result+' • '+descriptions[key]+(' ('+tag+')' if tag else '')
 return dict(code=code,role=k,version=v,name=n,path=path,description=desc,**item)
rows=sorted((row(n,v)for n,v in data.items()),key=lambda x:(x['role']!='U',x['name'] not in DOC.values(),x['name'].endswith('.png'),x['name']))
assert len({x['code']for x in rows})==75
def lookup(n):
 return next(x for x in rows if x['name']==n)
def cite(n):
 x=lookup(n);return link(x['code'],x['url'])
def t(h):return dt.datetime.fromisoformat(h).strftime('%H:%M:%S')
parts=['# Danh mục minh chứng SE_02 của hồ sơ 202416568',
 'Ngày '+stamp_date.strftime('%d/%m/%Y')+' theo giờ Việt Nam (UTC+7). Mã danh mục **EV-INDEX**. Bản này thống kê 75 tệp thành phần ở hai vai. Danh mục được kiểm tra riêng sau khi đăng.',
 'Đọc '+cite(DOC['U'])+' để xem 7 US và 15 AC của SE_15. Đọc '+cite(DOC['D'])+' để xem truy vết, kết quả kiểm thử và bản vá SE_08. Các ca do tác nhân hỗ trợ chạy bằng dữ liệu thử. Sinh viên cần tự xác minh.',
 '## Mốc mã nguồn',
 table(['Ký hiệu','Vai và nhóm','Bản được kiểm tra','Commit SHA'],[['U','UR SE_15','DeliveryHub, bản khảo sát',u],['B','DR SE_08','Cho & Nhận, bản gốc dùng để đối chứng',b],['F','DR SE_08','Bản sửa cục bộ từ B, chưa đẩy lên kho nhóm',f]]),
 'Ký hiệu B+F áp dụng cho tệp đối chiếu cả hai bản DR. Mốc V1 của hai nhóm là NOT PROVIDED, mốc V2 là AMBIGUOUS. Chưa thể kết luận mã nào là bản nộp chính thức.',
 '## Tra cứu theo Finding ID',
 'UR có 41 PASS và 15 FAIL trong 56 lượt hợp lệ. U38 được loại vì kỳ vọng không phù hợp. Có tám sai lệch, trong đó hai mục cuối đối chiếu với slide demo. Ở DR, D10 và D11 cùng nguyên nhân. D12 mô phỏng lỗi 503 khi ghi. Bản gốc đạt 11/14, bản sửa đạt 14/14. D15–D18 đạt 4/4 riêng trên bản sửa.']
findrows=[]
for k in 'UD':
 for i in items(k):
  links=[i['image']]
  if k=='D':links.extend([i['afterpic'],'D-BASE.md','D-FIX.md','D-PATCH-notifications.patch','F-EXTRA.md'])
  else:links.append('U-SUPP.md' if 'U57' in i['cases'] else 'U-CASES.md')
  findrows.append([i['id'],i['r'],', '.join(i['cases']),i['name'],', '.join(cite(n) for n in links)])
parts+=[table(['Finding ID','Dòng Findings','Ca','Nội dung','Minh chứng chính'],findrows),
 '## Kiểm tra quyền xem và nội dung',
 f"Đã mở độc lập 75/75 liên kết tệp từ {t(min(v['at'] for v in data.values()))} đến {t(max(v['at'] for v in data.values()))}. Mỗi dòng ghi giờ kiểm trong ngày. “Đạt” nghĩa là người có liên kết xem được mà không cần đăng nhập, tiêu đề khớp và SHA-256 của tệp tải về trùng bản đã lọc. Cột cuối hiển thị 12 ký tự đầu của SHA-256. PASS và FAIL trong mô tả là kết quả nghiệp vụ, tách khỏi kết quả kiểm quyền xem.",
 'Ảnh đã qua rà soát. U57 được che trường liên hệ. Nhật ký bỏ thông tin phiên và dữ liệu cấu hình. Báo cáo chia sẻ lược danh tính thành viên, phân bổ cá nhân và địa chỉ nội bộ. Bản vá chỉ chứa phần thay đổi của thành phần chuông thông báo.']
for k in 'UD':
 relevant=[x for x in rows if x['role']==k]
 parts+=['## '+('UR SE_15' if k=='U' else 'DR SE_08')+' ('+str(len(relevant))+' tệp)',
 ', '.join(link(d.split('/')[-1],url)for d,url in dirs.items() if d.startswith(ROLE[k]))]
 for pics in [False,True]:
  parts+=['### '+('Ảnh theo ca' if pics else 'Báo cáo, kết quả và nhật ký'+(' kèm bản vá' if k=='D' else ''))]
  vals=[]
  for x in relevant:
   if x['name'].endswith('.png')!=pics:continue
   vals.append([x['code'],x['version'],link(x['name'],x['url']),x['description'].replace(' • ','. '),'Viewer, đạt lúc '+t(x['at']),x['sha256'][:12]])
  parts+=[table(['Evidence ID','Mốc','Mở tệp','Mô tả','Kiểm tra ẩn danh','SHA-256 rút gọn'],vals)]
restricted=[]
for line in rd(A/'restricted-screens.txt').splitlines():
 if not line.strip():continue
 item=line.split(' · ')[0]
 v={'after1':'F','before2':'B','urverify1':'U'}[item.split('/')[0]]
 cid=P(item).stem.split('-')[0]
 restricted.append(['R-'+v+'-'+cid,{'U':'UR SE_15','B':'DR SE_08','F':'DR SE_08'}[v],v,cid,'RESTRICTED',cite({'U':'U-CASES.md','B':'D-BASE.md','F':'D-FIX.md'}[v])])
assert len(restricted)==8 and len(set(x[0]for x in restricted))==8
parts+=['## Ảnh gốc giữ riêng','Tám ảnh sau có trường thông tin liên hệ thử. Không đăng ảnh hoặc đường dẫn cục bộ. Dùng phần kết quả đã lọc để đối chiếu. Những ảnh này không nằm trong 75 tệp ở trên.',table(['Mã loại trừ','Vai và nhóm','Mốc','Ca','Quyền','Bản đối chiếu'],restricted)]
body='\n\n'.join(parts)+'\n'
validate_public(body)
assert set(re.findall(r'\]\((https://drive.google.com/file/d/[^)]+)\)',body))=={x['url'] for x in rows}
assert 'None' not in body and all(i['id']in body for k in 'UD' for i in items(k))
if dest.exists() and manifest in files:assert rd(dest)==body
else:dest.write_text(body,encoding='utf8')
put('manifest-rows',rows)
print(dest,sha(dest),len(rows),'unique files,',len(findrows),'findings,',len(restricted),'restricted.')
print('verified',sum(x['ok'] for x in rows),':',min(x['at'] for x in rows),max(x['at'] for x in rows))
