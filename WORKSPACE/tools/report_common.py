from rollup import *
from findings import *
from urllib.parse import quote
def evidence(*names):
 return ' · '.join(link(n.split('.')[0],ev(n)) for n in names)
def cit(k,name,path,line='',tree=False):return link(name,anchor(k,quote(path,safe='/'),line,tree))
def commit(k,c):return link(c, GB[k]+'/commit/'+c)
def header(k,public):
 t='User Review · SE_15 · DeliveryHub' if k=='U' else 'Developer Review · SE_08 · Cho & Nhận'
 who='SE_02 · Hồ sơ 202416568 · Bản minh chứng đã lọc' if public else 'Trần Thái Minh · MSSV 202416568 · SE_02 · UR SE_15 · DR SE_08'
 return [f'# {t}',f'**{who}**  \nIT3180 · Lớp 172880 · 27/12/2026 · giờ Việt Nam (UTC+7)', 'Các phép đo dưới đây do tác nhân hỗ trợ thực hiện trong môi trường thử cô lập. Sinh viên cần tự tái hiện, giải thích kết quả và tự nộp RR. Chưa có xác nhận sinh viên đã kiểm trực tiếp.']
def context(k,public):
 x=['## Phạm vi và nguồn kiểm tra']
 if not public:
  x+=['Phân công ở dòng 15 bảng lớp khớp Định danh!A13 của [mẫu RR]('+ori+'). Căn cứ đánh giá gồm Context v4, REVIEW_TTM_v4, [hướng dẫn giảng viên]('+guide+') và các ô hướng dẫn trong mẫu. Liên kết đích Nhóm 2 chỉ dùng để đồng bộ khi có quyền ghi.']
 x+=['Cột J'+('14' if k=='U' else '18')+' của bảng liên kết lớp để trống. Đã kiểm thư mục nhóm, các tab checklist, nhánh, tag, release, lịch sử và tài liệu triển khai. Kiểm lại ngày 27/12 lúc 10:18 cho thấy SHA ở đầu nhánh chính không đổi, không có tag. Nội dung ba tệp checklist và hướng dẫn lớp có cùng SHA-256 với lần tải đầu.']
 x+=['**V1 — NOT PROVIDED. V2 — AMBIGUOUS.** Chưa có căn cứ ghép bản bàn giao với commit ở từng mốc. Các trạng thái PASS và FAIL chỉ áp dụng cho mã đã chạy. Việc gắn nhãn V2_CURRENT, V2_REGRESSION, PRE_EXISTING_ORIGIN_UNKNOWN và các nhãn V1 còn chờ xác nhận. Các phép kiểm lịch sử được tách khỏi số lỗi mới có thể tính điểm.']
 return x
def foot(k,public):
 if not public:
  from closure_202416568 import close_report
  return close_report(k)
 x=['## Giới hạn và việc cần xác minh']
 if k=='U':
  x+=['Cần quyền đọc Sprint Backlog ở N3 hoặc bản xuất được phép đọc, xác nhận mốc bàn giao và Bug Report tương ứng. Cần chạy lại các ca liên quan trên đúng bản nộp nếu mã khác. Bản báo lỗi đã chuẩn bị, chưa gửi cho nhóm và chưa có phản hồi. Cột L để trống.']
 else:
  x+=['Cần đối chiếu mốc bàn giao, hai hướng dẫn riêng cho HD-DR05 và HD-DR09, cùng tài liệu O54 yêu cầu đăng nhập. Sau khi xác nhận V2, cần so cây mã, áp dụng lại phép thử trước và sau nếu có thay đổi. Chưa có phản hồi của nhóm. Cột L để trống.']
 x+=['**Cách đối chiếu ID.** Mã gồm MSSV, Subtask ID ở cột C và số thứ tự bằng dòng Findings trừ 6, viết đủ hai chữ số. Cột G của Review Record và các mục bên trên ghi rõ mã để tra ngược. Mẫu Excel dùng hàm đặc thù Google Sheets qua `__xludf.DUMMYFUNCTION`. Khi tính lại, tiêu đề có thể thiếu tên nhóm, A của Findings có thể trống và E của Review Record có thể hiện dấu gạch dù có lỗi. Vẫn giữ công thức gốc. Các ID trong văn bản là kết quả đối chiếu quy tắc, chưa xác nhận qua bản Sheets cá nhân.']
 if not public:x+=['**Đồng bộ và nộp.** Chưa xác minh được quyền tạo bản sao hoặc sửa đúng RR 202416568 trong [Nhóm 2]('+group+'). Chưa cấp được quyền xem RR cho giảng viên. Khi có quyền, cần sao chép đúng mẫu, đồng bộ các ô nhập, kiểm lại B2, tên nhóm, ID, danh sách chọn, tỷ lệ, link và quyền xem trước khi sinh viên tự gửi. Ba tệp cục bộ không xác nhận việc nộp.']
 x+=['Xem '+link('thư mục minh chứng '+ROLE[k],dirs[ROLE[k]])+' và '+link('thư mục danh mục',index)+'.']
 return x
def fileout(k,body):
 for public in (True,False):
  v=('\n\n'.join(body(public))+'\n').replace(' \n\n','\n\n').replace('\r','')
  if not public:
   from course_ext_202416568 import apply_course
   v=apply_course(k,v.replace('Kiểm lại ngày 27/12 lúc 10:18','Kiểm lại ngày 27/12 lúc 11:58'))
   if k=='U':
    prev='Đã chạy mã trên nhánh main tại '+commit('U',u)+' ngày 15/12/2026 lúc 00:08:33.'
    assert prev in v
    v=v.replace(prev,'Ngày 27/12/2026, tác nhân hỗ trợ chạy bản sao của nhánh main tại '+commit('U',u)+'. Git ghi thời điểm commit là 00:08:33 ngày 15/12/2026.')
  if public:validate_public(v)
  else:scan(v)
  for x in items(k):
   assert x['id'] in v
  assert 'example.invalid' not in v and 'file:///' not in v
  p=(root/ROLE[k] if public else FINAL)/DOC[k]
  if public and DOC[k] in files:assert p.read_text('utf8')==v
  else:p.write_text(v,encoding='utf8')
  print(k,'filtered' if public else 'local',p.name,len(v),sha(p),len(re.findall('https://',v)))
