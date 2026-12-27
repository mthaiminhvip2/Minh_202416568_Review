"""Append a verified reconciliation to the two audit documents, retaining their prior bytes."""
from facts import *
from history_notes_202416568 import evidence
from rechecked_links_202416568 import verified_links,verified_drive
import sys
def run(label):
 assert re.fullmatch('R[0-9]+',label)
 folder=A/('inventory-'+label)
 target={A/'INPUT_INVENTORY.md':'edeb82205100de0ba7a059a90afaaec59290504dc1fea2b552a51261714ddde7',A/'RESOLVED_ASSIGNMENT.md':'89b612516df83ae1712f420121357cd61afae41bf70cea532e9012b4418a9660'}
 assert not folder.exists() and all(sha(path)==digest for path,digest in target.items())
 hist,ci=evidence()
 proof=verified_drive()
 ledger=verified_links()
 q=js('quality-verify58');pre=js('preflight-R60')
 assert pre['identity']==q['student']==idn
 assert not pre['online_verified'] and pre['after_DR_expansion_overlaps']==[]
 assert q['output']=={p.name:dict(bytes=p.stat().st_size,sha256=sha(p))for p in FINAL.iterdir()}
 assert q['links']['source_total']==len(ledger)==168
 assert q['links']['source_ok']==sum(t['status']=='HTTP_OK'for t in ledger)==166
 assert len(proof['files'])==76 and len(proof['dirs'])==11
 assert q['links']['drive_targets_used']==86
 assert set(pre['sheets'])==set(t[0]for t in tab[1:])
 assert all(z in rd(A/'EXECUTION_LOG.md')for z in ['12:53:05','12:53:21','12:54:01','health49','preflight60'])
 stamp=now()
 def at(t):
  return dt.datetime.fromisoformat(t).astimezone(dt.timezone(dt.timedelta(hours=7))).strftime('%d/%m/%Y %H:%M:%S')
 def cref(key):
  obj=ci[key]
  return ['SE_15'if key.startswith('U')else 'SE_08',link(key[1:]+' · '+obj['head_branch'],obj['html_url']),obj['head_sha'],at(obj['created_at']),at(obj['updated_at']),obj['conclusion']]
 pr=js('jobs-R50')['pr']
 pv=[]
 for n in ['18','29','17','33']:
  x=pr[n]
  pv.append([link('#'+n,x['html_url']),x['title'].split('] ')[-1],x['head_sha'],at(x['created_at']),str(x['ci'][0])])
 inv=[
  '## Căn cứ bổ sung ngày 27/12/2026',
  stamp+' · Giờ Việt Nam. Nội dung dưới đây bổ sung cho lượt đầu. Các trạng thái truy cập mới nhất có trong RESOLVED_ASSIGNMENT.md.',
  'Đối chiếu bảng lớp trực tuyến và 10 thông báo trong COURSE_RECHECK_202416568.md. Hạn sản phẩm nhóm là 23:59 ngày 14/12, hạn RR là 23:59 ngày 27/12. Bảng lớp lúc 12:04–12:06 chưa điền J14 và J18. Thông báo sửa checklist ngày 21/12 nêu cách đánh dấu thay đổi tài liệu, không chỉ định commit bàn giao.',
  'Kiểm lại 12 điểm truy cập lúc 12:41:53–12:41:57, xem recheck-R47.json. Ba checklist và hướng dẫn giảng viên khớp SHA-256 lượt đầu. Hai bản xuất Excel của mẫu Google khớp INPUT về giá trị, biểu thức, liên kết, vùng gộp và danh sách chọn ở 7 trang. Không dùng sai khác nhị phân của ZIP để suy ra khác nội dung. Không thấy tag hay thay đổi đầu nhánh.',
  '### GitHub Actions và mốc chạy',
  'deploy-R48.json lưu 9 truy vấn công khai, 61 lần chạy SE_15 và 28 lần SE_08. jobs-R50.json xác minh chi tiết sáu lần chạy và bốn PR. Hai kho đều trả danh sách deployments trống ở lượt tra. Ngày và giờ dưới đây là thời điểm tạo và cập nhật của GitHub Actions.',
  table(['Nhóm','Tác vụ và nhánh','Full SHA','Tạo','Cập nhật','Kết quả'],[cref(k)for k in ['UCI58','UCI59','DCI24','DCI25','DCD1','DCI27']]),
  'SE_15 giữ nguyên 465 mục so với CI #58, thêm duy nhất docs/product-vision.md sau hạn. SE_08 giữ 248 mục qua cặp sửa và hoàn tác. 211 tệp frontend, backend, database và tests trùng nhánh deploy. Hành động CD #1 kiểm container thành công nhưng bỏ qua kiểm website thật. '+link('Quy trình triển khai',hist['Dfile']['url'])+' cho phép thoát thành công khi thiếu cấu hình. Không có chứng cứ website đang phục vụ SHA nào. Xem timeline-M30.json, cross-R40.json và rounds-R41.json.',
  '### Lỗi có mô tả từ trước trên kho SE_15',
  table(['PR','Nội dung đề xuất','SHA nhánh đề xuất','Giờ tạo','CI'],pv),
  'Cả bốn PR nhắm main ở '+rev('U','12d9233')+', đóng cùng ngày 14/12 lúc 18:22:28, chưa gộp. Chỉ đọc thông tin trên kho được phân công. Hai tệp staff.actions.ts và cod-settlement/page.tsx có cùng mã đối tượng ở base, CI #58 và bản chạy. PR #18 và #29 mô tả hành vi tương ứng U17/U43 và U57. Không cộng lại thành phát hiện mới. PR #17 và #33 có điều kiện khác. Xem history-urls-R51.json.',
  '### Mức xác minh',
  'Cả hai kho giữ V1 NOT PROVIDED và V2 AMBIGUOUS. Cần bản ghi bàn giao liên hệ nhóm, phiên bản, SHA và ngày, cùng Bug Report V1 nếu có. Chưa gắn nhãn hồi quy hay số lỗi mới trên V2. Tài liệu Git 68 trang và bài tập xây dựng 18 trang là nguồn bổ trợ. Hướng dẫn chính có nhắc nhưng không kèm đường dẫn riêng cho HD-DR05 và HD-DR09.',
  'Phép kiểm lưu trong persisted-R38.json xác nhận 15 đơn trên CSDL thử, riêng COD U01 và U06 là 250.000 đ, U57 hiển thị 500.000 đ. SE_08 sử dụng before2, after1 và edgefix1. Bản sửa cục bộ '+f+' chỉ thay frontend/js/components/header.js. health49.log xác nhận dịch vụ, SHA tệp vá và phép thử áp dụng hai chiều. Không push.',
  'Có 166/168 địa chỉ nguồn trả nội dung, gồm 156/158 trong url-audit-M32.jsonl và 10/10 bổ sung. Trong checklist có 137 lượt tham chiếu, 89 địa chỉ riêng và 87 truy cập được. Hai nguồn thiếu đã thử bằng tab riêng Chrome Tiến Nam. N3 SE_15 liên hệ dòng 9 của UR - Checklist. O54 SE_08 liên hệ dòng 54 của DR - Checklist. Xem preflight-R60.json và quality-verify58.json.'
 ]
 rr=[
  '## Trạng thái xác minh bổ sung',
  stamp+' · Trần Thái Minh · 202416568 · UR SE_15 · DR SE_08. Giờ Việt Nam. Đã kiểm lại dòng 15, cột J14/J18 bên bảng liên kết, giờ bảo vệ và điểm danh trong Excel web. Không đổi phân công hoặc lịch. Xem COURSE_RECHECK_202416568.md và phần bổ sung của INPUT_INVENTORY.md.',
  '### Quyền và bước bị chặn',
  'Có quyền ghi tại thư mục minh chứng qua lần tạo thư mục và tải tệp thực tế. Đã kiểm trên giao diện quyền Bất kỳ ai có đường liên kết – Người xem cho ba thư mục con lúc 11:31–11:32. Lúc 12:54:39–12:55:34 mở lại ẩn danh thành công 11/11 thư mục kể cả gốc và 76/76 tệp đúng ID, tiêu đề và SHA-256. Có 86 đích minh chứng dẫn trực tiếp, thư mục gốc kiểm riêng. Đối chiếu ba lượt drive-Final14.json, drive-Proof31.json, drive-Proof52.json. Tám ảnh nhạy cảm giữ riêng, không tải lên.',
  link('UR_SE_15',dirs['UR_SE_15'])+' · 51 tệp. '+link('DR_SE_08',dirs['DR_SE_08'])+' · 24 tệp. '+link('Danh mục',ev('EVIDENCE_MANIFEST.md'))+' · 75 mục được chia sẻ, một tệp danh mục và tám mục hạn chế. Hai báo cáo lọc chỉ chứa phần có thể chia sẻ. Các đối chiếu nội bộ bổ sung giữ trên máy.',
  '12:53:05 · Tệp Sprint Backlog Nhóm 15 tại N3 trả You need access, AccessDenied.aspx. 12:53:21 · Liên kết O54 SE_08 chuyển sang đăng nhập Claude. Cần cấp quyền hoặc bản xuất được phép đọc. Không tạo tài khoản, không gửi yêu cầu truy cập.',
  '12:54:01 · Đúng Chrome Tiến Nam, tài khoản hiển thị Nguyễn Danh Tiến Nam, đúng ID '+link('Nhóm 2',group)+'. Chưa thấy RR 202416568. Thư mục mới, tải tệp, tải thư mục và Google Trang tính đều vô hiệu hóa. Cần chủ thư mục cho phép tạo bản sao hoặc cấp quyền sửa đúng bản cá nhân trong Nhóm 2. Chưa có link Sheets cá nhân, chưa cấp Viewer cho giảng viên, chưa nộp. Không dùng thư mục minh chứng thay thế.',
  '### Kiểm tra trước khi đồng bộ',
  'Bản chờ RR_PENDING_SYNC_202416568.json, SHA-256 '+pre['pending_sha256']+'. Chỉ tiếp tục sau khi kiểm tra lại tài khoản, đích, tên, MSSV, bản đã có và nội dung thật. Nếu chưa có thì sao chép mẫu gốc vào Nhóm 2. Đối chiếu Định danh!A13 và UR - Review Record!B2. Nếu đúng mẫu 4 cột, thêm bốn cột trước J của DR - Checklist, kiểm F–M, N–U và công thức E/S/T. Giữ UR ở F–I kèm bảng đủ tám tên trong báo cáo. Không dán cả vùng dữ liệu lên sheet.',
  table(['Trang','Ô chờ','Vị trí ví dụ','Ô trống ban đầu','Liên kết','Công thức giữ nguyên'],[[k,x['touched'],x['filled_examples'],x['new_inputs'],x['links'],x['protected']]for k,x in pre['sheets'].items()]),
  'Nếu chưa thêm cột DR, 86 địa chỉ O/P trùng ô công thức. Với bố cục đã mở rộng, cả 949 ô nằm ngoài 2.335 vị trí công thức. 85 ô chỉ được thay khi còn đúng dữ liệu mẫu, gồm bốn ô L đang ghi Chờ nhóm phản hồi. Không xóa phản hồi thật. Kiểm thêm 89 ghi chú, 255 liên kết nhập và hai A5, tệp có 257 liên kết. Danh sách liên kết thành phần ở allLinks.',
  'Mở lại Sheets để kiểm 10 cặp A/B và 8 ô E với cross-R40.json, tiêu đề, tỷ lệ, lựa chọn, định danh và liên kết. Excel giữ công thức gốc có __xludf.DUMMYFUNCTION nên thiếu ID, E hoặc tên nhóm khi tính lại. Kiểm Viewer giangvth@soict.hust.edu.vn. Xuất lại tệp và đối chiếu trước khi thay RR cục bộ. Không gửi form hoặc nhắn nhóm. Sinh viên cần tự kiểm chứng và nộp một link Sheets trước 23:59 ngày 27/12/2026.',
  '### Ba tệp đã mở lại',
  table(['Tên tệp','Byte','SHA-256'],[[n,v['bytes'],v['sha256']]for n,v in q['output'].items()]),
  'Mốc đối chiếu quality-verify58.json, markdown56.log, book57.log và preflight-R60.json. Mục 7 còn vướng quyền RR, xác nhận V1/V2 và nguồn còn thiếu. Đã thông báo trong chat. Không có lịch nền trong Persistent.'
 ]
 folder.mkdir()
 for pp,content in zip(target,[inv,rr]):
  before=pp.read_bytes();assert sha(pp)==target[pp]
  (folder/pp.name).write_bytes(before)
  appendix=('\n\n'+'\n\n'.join(content)+'\n').encode('utf8')
  with pp.open('ab')as handle:handle.write(appendix)
  assert pp.read_bytes()==before+appendix and sha(folder/pp.name)==target[pp]
  print(pp.name,sha(pp),len(appendix),flush=True)
 print('Full prior documents preserved. All three final SHA-256 values, 76 files, 11 folders and 168 reference checks reconciled.')
if __name__=='__main__':run(sys.argv[1])
