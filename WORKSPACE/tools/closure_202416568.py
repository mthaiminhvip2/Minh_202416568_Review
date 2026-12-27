"""Phần đối chiếu nội bộ của hai báo cáo. Không phát hành lại bản lọc."""
from facts import *
def close_report(k):
 sync=js('RR_PENDING_SYNC_202416568')
 rr=js('rr-xml-final')
 records=js('findings-final')[k]
 mapping=sync['checks'][k]
 assert rr['sha']==sha(FINAL/(RR+'.xlsx'))
 assert sync['identity']==idn and sync['status']=='BLOCKED' and not sync['online_id']
 assert sync['manifest']==ev('EVIDENCE_MANIFEST.md')
 from rechecked_links_202416568 import verified_drive,verified_links
 view=verified_drive()
 assert len(view['files'])==len(files)==76 and not view['missing']
 assert all(t['ok'] and t['same'] and t['preview'] and t['download']==sha(root/p) for p,t in view['files'].items())
 assert min(t['at'] for t in view['files'].values())=='2026-12-27T12:54:54+07:00'
 assert max(t['at'] for t in view['files'].values())=='2026-12-27T12:55:34+07:00'
 assert js('resume_sources15')['A5']['matches']==[49,49]
 urls=verified_links()
 assert len(urls)==168 and sum(entry['status']=='HTTP_OK' for entry in urls)==166
 assert js('resume_sources15')['A5']['url'] in {entry['url'] for entry in urls}
 edges=js('RR-boundaries')
 assert len(edges['tests'])==14 and all(v['pass'] for v in edges['tests'])
 role=rfull[k]
 x=['## Tra cứu lỗi và minh chứng']
 x+=[link('Danh mục minh chứng',ev('EVIDENCE_MANIFEST.md'))+' · '+link('Báo cáo '+role+' đã lọc',ev(DOC[k]))+' · '+link('Thư mục '+ROLE[k],dirs[ROLE[k]])]
 x+=['Mỗi dòng dưới đây ứng với một phát hiện. Cột G của Review Record liên kết đến báo cáo đã lọc. Trong Findings, cột G ghi mã và sai lệch, cột J mở ảnh đối chứng. Nhiều ca có cùng nguyên nhân chỉ tính một lần.']
 rows=[]
 for q,t in zip(mapping,records,strict=True):
  i=q['r']
  assert t['id']==q['id'] and t['cases']==q['cases']
  fv=sync['sheets'][role+' - Findings']
  rv=sync['sheets'][role+' - Review Record']
  pos='G'+str(q['record'])
  assert t['id'] in rv[pos]['label'] and t['id'] in fv['G'+str(i)]
  assert fv['J'+str(i)]['url']==ev(t['image'])
  pic=link(t['image'].split('.')[0],ev(t['image']))
  if k=='D':
   post=['F-D10-page2.png','F-D11-read.png','F-D11-unread.png'] if i==7 else ['F-D12-write-failed.png']
   pic+=' → '+' · '.join(link(n.split('.')[0],ev(n)) for n in post)
  rows.append([q['id'],t['name'],', '.join(t['cases']),pos,'G'+str(i)+' / J'+str(i),pic])
 x.append(table(['Finding ID','Phát hiện','Ca','Review Record','Findings','Ảnh' if k=='U' else 'Ảnh trước → sau'],rows))
 if k=='U':
  x+=['Mười lăm lượt FAIL hợp lệ quy về tám phát hiện. U38 được giữ trong log để giải thích việc sửa tiêu chí. Với U57, tổng hiển thị sai nhưng thao tác ghi trùng vẫn bị chặn. Khi trình bày, cần tách số tiền hiển thị khỏi số tiền thực ghi.']
 else:
  x+=['Cột M ghi L2 cho cả hai dòng. Cột O dẫn tới mã gốc, P tới bản vá, Q và R tới ca trước và sau sửa, S tới bộ hồi quy. D10 và D11 cùng kiểm danh sách. D12 kiểm việc xử lý khi yêu cầu ghi thất bại. Đã kiểm bản vá theo cả hai chiều bằng `git apply --check` trên bản gốc và `git apply --reverse --check` trên bản sửa.']
 x+=['### Kết quả kiểm tra hồ sơ ngày 27/12/2026']
 n=rr['samples'][k]
 rowText=f"Trong 49 dòng, {n['quantity_rows']} dòng có số đếm độc lập và {n['sample_rows']} dòng có mẫu kiểm. Có {n['all_pass_rows']} dòng đạt toàn bộ mẫu và {n['fail_rows']} dòng có mẫu không đạt. Các số này đếm dòng checklist, tách biệt với số ca kiểm thử."
 if k=='U':
  rowText+=' UR giữ bố cục bốn cột tên F–I theo mẫu. Phụ lục giữ tám cột gốc để tra cứu trong khi chờ xác nhận cách trình bày.'
  calc='Trong UR - Findings, A7 trống sau khi tính lại, B7:B9 hiện UR04. G7 ghi đúng 202416568-UR04-B03-01. UR - Review Record!E7 hiện dấu gạch. Kiểm tra ID tại các dòng có phát hiện bằng bảng trên.'
 else:
  rowText+=' DR có đủ tám cột tên F–M. Các ô S53:T53 trống, S54:S55 bằng 0 và T54:T55 bằng 100% khi kiểm tra bằng Excel.'
  calc='Trong DR - Findings, A7:A8 trống sau khi tính lại, B7:B8 lần lượt hiện DR07 và DR03. G7:G8 ghi đúng hai mã ở bảng trên. Tên nhóm chưa hiện trong tiêu đề tự tính.'
 x+=[rowText,calc+' Microsoft Excel mở được tệp. Mẫu dùng `__xludf.DUMMYFUNCTION` cho một số công thức từ Sheets. Tiêu đề có thể thiếu nhóm, A của Findings để trống và E của Review Record chỉ hiện dấu gạch. Đã bảo toàn công thức gốc. Mã trong bảng được đối chiếu theo MSSV, Subtask ID và số thứ tự dòng trừ 6, chưa xác nhận bằng Google Sheets cá nhân.',
 'Đã mở lại bản Excel cuối, so Định danh!A13 với B2 của sáu sheet tác nghiệp và kiểm 14/14 tình huống biên của hai checklist trong bộ nhớ. Dữ liệu thử không được lưu vào RR. Liên kết mẫu A5 của hai checklist cùng mở được và khớp tên, thứ tự của cả 49 dòng, kể cả dòng trống 35.',
 'Từ 12:54:54 đến 12:55:34, đã mở lại ẩn danh và đối chiếu tên, thư mục chứa, ID và SHA-256 của **76/76 tệp**, gồm 51 tệp UR, 24 tệp DR và danh mục. Giao diện chia sẻ ba thư mục xác nhận quyền Người xem lúc 11:31–11:32. Tám ảnh có trường liên hệ được giữ riêng và đánh dấu RESTRICTED. Danh mục dẫn đến kết quả đã lọc thay cho các ảnh này.',
 'Trong lượt kiểm từ 12:22 đến 12:27, **156/158** địa chỉ nguồn trả nội dung, tính cả một URL mẫu dùng chung ở A5. Trong 136 liên kết GitHub có 102 đường dẫn tệp hoặc thư mục, 26 commit, 6 PR, một kho và một lần chạy CI. Đã so đường dẫn và mã commit với lịch sử tải về. Khi thử lại bằng hồ sơ Chrome được chỉ định ngày 27/12, N3 của SE_15 chuyển tới trang từ chối quyền SharePoint lúc 12:53:05. O54 của SE_08 yêu cầu đăng nhập Claude lúc 12:53:21. Hai liên kết này chưa xác nhận được nội dung.']
 x+=['### Việc còn thiếu trước khi nộp']
 if k=='U':
  x+=['Cần bản Sprint Backlog ở N3 có quyền đọc và xác nhận V1, V2 cùng Bug Report tương ứng của SE_15. Nếu commit được xác nhận có thay đổi, cần kiểm lại các ca chịu ảnh hưởng. Bản thông báo chỉ ở dạng dự thảo. Chưa gửi cho nhóm và chưa có phản hồi nên cột L được để trống.']
 else:
  x+=['Cần xác nhận V1, V2 và Bug Report tương ứng của SE_08, nội dung O54 có quyền đọc và hướng dẫn riêng cho HD-DR05, HD-DR09. Nếu mã bàn giao khác, cần chạy lại cùng ca trước và sau sửa trên bản sao của đúng mốc. Chưa gửi thông báo cho nhóm và chưa có phản hồi nên cột L được để trống.']
 x+=['**Đồng bộ RR đang bị chặn.** Khi kiểm lại lúc 12:54 ngày 27/12, '+link('Nhóm 2',group)+' chưa hiển thị RR 202416568 và vô hiệu hóa tạo Trang tính, tải tệp. Cần quyền tạo bản sao mẫu tại đây hoặc sửa bản riêng đúng MSSV. Chưa có liên kết Sheets cá nhân, chưa cấp quyền xem cho giảng viên và chưa nộp biểu mẫu.',
 'Khi có quyền, cần đối chiếu dữ liệu chờ đồng bộ ở `WORKSPACE/AUDIT/RR_PENDING_SYNC_202416568.json`, giữ nguyên công thức, kiểm lại định danh, tiêu đề, ID tự tính, liên kết, danh sách chọn và tỷ lệ. Sau khi xác nhận quyền xem của giảng viên, sinh viên tự kiểm chứng và tự gửi một liên kết RR trước 23:59 ngày 27/12/2026.']
 return x
