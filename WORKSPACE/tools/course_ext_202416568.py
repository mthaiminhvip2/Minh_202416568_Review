"""Bổ sung căn cứ có quyền đọc vào hai báo cáo nội bộ, giữ nguyên bản chứng cứ đã lọc."""
from facts import *
def insert(text,token,items):
 assert text.count(token)==1,token
 return text.replace(token,'\n\n'.join(items)+'\n\n'+token)
def sources(k):
 y=js('timeline-M30')['15' if k=='U' else '08']
 ix='14' if k=='U' else '18'
 assert y['checked']['sha']==(u if k=='U' else b)
 assert all(t in rd(A/'COURSE_RECHECK_202416568.md') for t in js('timeline-M30')['teams'])
 stamp=y['by_cutoff']['at'][11:19]
 shared=['### Đối chiếu với hạn nộp sản phẩm nhóm',
 f'Giảng viên thông báo hạn giao sản phẩm nhóm là 23:59 ngày 14/12/2026 trên Teams, kênh General, bài 1796093901396. Ngày 27/12 lúc 12:04–12:06, tác nhân kiểm tra bảng Excel trực tuyến từ bài 1797300370014. Phân công dòng 15 trùng với mẫu RR. Trong trang liên kết GitHub, J{ix} thuộc cột V2 sau 14.12 vẫn trống.']
 if k=='U':
  shared+=['Trên nhánh chính, commit cuối trước hạn theo giờ Git ghi nhận là bản chạy CI #58 lúc '+stamp+'. Cả **465/465 đường dẫn** ở mốc này giữ nguyên kiểu tệp, chế độ và mã đối tượng Git trên bản khảo sát. Đường dẫn thứ 466 là `docs/product-vision.md`, thêm lúc 00:08:33 ngày 15/12. Có thể dùng tài liệu này để phân tích yêu cầu, nhưng chưa chứng minh được nhóm đã nộp nó trước hạn.',
  'Nhánh `sprint3/final-submission` dừng từ 29/11 ở `'+y['alternative_tip']['sha']+'`. Có 14 đường dẫn khác bản khảo sát. Tin nhắc của lớp ngày 21/12 (1797843535839) chỉ yêu cầu thêm tab v2 khi sửa checklist sau khi nộp. Workbook SE_15 không có tab như vậy. Tên nhánh, giờ commit và số tab đều chưa xác định được mã đã nộp.']
 else:
  assert y['common_code_and_test_files_deploy_vs_checked']==211
  shared+=['Commit '+y['by_cutoff']['sha'][:7]+' lúc '+stamp+' là mốc gần hạn nhất trên dòng lịch sử chính. Sau cặp sửa và hoàn tác ngày 26/12, **248/248 đường dẫn** vẫn trùng mốc này về kiểu tệp, chế độ và mã đối tượng Git. So thêm nhánh `deploy` tại `'+y['alternative_tip']['sha']+'`, cả 211 tệp trong `frontend`, `backend`, `database` và `tests` đều khớp. Bảy khác biệt thuộc cấu hình, công cụ triển khai và slide. Chưa thể xác định cây mã đang phục vụ trên mạng từ phép so này.',
  'Lời nhắc của lớp ngày 21/12 (1797843535839) yêu cầu thêm tab v2 và giải thích thay đổi khi sửa checklist sau khi nộp. Dòng 56 của hai tab ver2 đều nêu sửa Prototype/Wireframe và phần đóng góp trong Sprint Backlog. Dòng 57 chỉ dẫn đến kho. Các dữ kiện này xác nhận cách chọn checklist. Giờ commit không chứng minh ngày đẩy mã hoặc mã được bàn giao.']
 return shared
def practice(k):
 urole=k=='U'
 x=['### Chuẩn bị tự kiểm chứng khi bảo vệ']
 x+=['Bảng lớp trực tuyến ngày 27/12 khớp lịch trong INPUT. Theo thông báo 1798031015440 và cập nhật 1798206097341 ngày 25/12, cần dự đủ buổi sáng 29/12, theo dõi điểm danh từ 06:30. Bảng ghi 06:40–06:44, form đóng trước 06:45. Giảng viên có thể chọn ngẫu nhiên một nội dung đã báo hoàn thành. Chỉ giữ lựa chọn ở cột K sau khi tự làm lại được. Các bước sau là gợi ý tập trên dữ liệu thử.']
 if urole:
  x+=['**UR SE_15 · 19:48–20:12 ngày 30/12.** Vào phòng trước hoặc lúc 19:33. Với 2 phút cho U05, dành 20 giây nêu BR-03.01.04, 60 giây đối chiếu hai phiếu và 40 giây giải thích sai số. Dùng POS cục bộ, khối lượng thật 500 g, để trống cước thủ công. U06 có kích thước 40 × 25 × 5 cm, vừa đúng 1.000 g quy đổi. U05 dùng 41 × 61 × 2 cm, bằng 1.000,4 g. Khi tính theo bậc, U05 phải tăng lên 25.000 đồng nhưng phiếu và bản ghi vẫn là 20.000 đồng. Chỉ ra phép làm tròn trước khi tính bậc và đối chiếu lại U47.',
  'Với năm mục còn lại đã chọn ở K, hãy thực hiện riêng từng ca. U09 kiểm dấu âm trên số tiền đã lưu. U15 kiểm trần phí tự tính. U17 đổi vai trong cùng trạm. U30 so nhãn với thời gian sự kiện. U57 đối chiếu hai khoản đã xác nhận, tổng hiển thị và việc máy chủ chặn ghi lần hai. Không phát hành đơn trên Render.']
 else:
  x+=['**DR SE_08 · 12:30–12:54 ngày 29/12.** Vào phòng trước hoặc lúc 12:15. Với 3 phút, dành 30 giây nêu yêu cầu trong Product Backlog và điều kiện ban đầu, 60 giây tái hiện bản gốc, 45 giây chỉ đúng nhánh xử lý trong `header.js`, 45 giây thực hiện lại trên bản sửa và nêu phép thử hồi quy. Dùng phiên trình duyệt và dữ liệu thử tách riêng cho mỗi bản.',
  'D10–D11 cần 13 thông báo, trong đó chỉ mục 11 đã đọc. Tìm mục 01 ở trang hai rồi lọc lần lượt. Kỳ vọng 1 đã đọc, 12 chưa đọc, số trên chuông bằng kết quả API. D12 cần một mục chưa đọc và đúng một lần giả lập PATCH trả 503 trong trình duyệt. So đường dẫn, trạng thái đọc và thông báo lỗi trước khi thử lại thành công ở D13. Dùng dữ liệu mới khi D14 đã đánh dấu tất cả. Đây là lỗi phản ứng của giao diện trước lỗi ghi mô phỏng, không có căn cứ nói máy chủ tự phát sinh 503.']
 return x
def architecture():
 proofs=js('timeline-M30')['08']['code_proofs']
 assert len(proofs)==12
 assert proofs['backend/app/handovers/service.py']['lines']['133']=='conn.execute'
 assert 'pending_reqs = conn.execute(' in rd('run08/backend/app/handovers/service.py').splitlines()[132]
 return ['### Kiểm đường đi của ba thao tác',
 'Đối chiếu thêm với bài của giảng viên ngày 15/12 trên Teams, mã 1797308327275, tệp *bài tập xây dựng.pdf*, trang 5–8 và 12–18. Áp dụng cách xác định trách nhiệm, hướng gọi và phần dễ thay đổi cho sơ đồ 05–06. Các mô-đun Python ở đây dùng hàm và kết nối PostgreSQL. Không mặc định từng mô-đun phải là một lớp giống ví dụ trên lớp.',
 table(['Nghiệp vụ','Đường gọi đã đọc ở mã gốc','Điểm kiểm chứng'],[
 ['Duyệt một yêu cầu','`post-requests.js:68` → `requests.api.js:11` → `receive_requests/router.py:54–57` → `service.py:123–146`.','Trình duyệt gửi lựa chọn. Máy chủ kiểm chủ bài, khóa, ghi accepted và reserved rồi tạo bàn giao pending trong một giao dịch. D01 xác nhận yêu cầu thứ hai còn chờ. D06 có một lần duyệt 200, một lần 409.'],
 ['Chốt bàn giao','`handover.js:181` → `handovers.api.js:10` → `handovers/router.py:47–50` → `service.py:112–164`.','Kiểm vai người cho và bộ trạng thái trước khi ghi completed và given, sau đó từ chối các yêu cầu còn chờ. D02 trả 403 khi người nhận thử chốt. D05 xác nhận trạng thái ở cả ba vai.'],
 ['Đọc thông báo','`header.js:118,137–141,167` → `api/notifications.js:7,16–19,38,42`. Đối chiếu `notifications/service.py:43–65`.','Sơ đồ 05 ghi rõ đường gọi fetch riêng. Mã xử lý 401/403 và cập nhật mỗi 30 giây như sơ đồ. D09 cho thấy API trả đủ dữ liệu. D10–D12 hỏng ở nơi hiển thị và xử lý kết quả ghi.']]),
 'Có thể kiểm thử bộ lọc và phân trang riêng với quy tắc duyệt yêu cầu và xác nhận bàn giao. Bản sửa chỉ chạm thành phần chuông. Nếu tách truy vấn chọn yêu cầu còn chờ tại `handovers/service.py:133–136`, cần truyền cùng kết nối để các lần cập nhật và thông báo vẫn cùng phạm vi giao dịch. Đây là đề xuất bảo trì, chưa sửa trong bản vá. Chưa có tài liệu gắn từng đoạn mã với một công cụ AI. Chưa xác minh được hướng dẫn chuyên biệt HD-DR05 từ bài tập chung này.']
def gitwork():
 data=js('timeline-M30')['08']['author_details']
 groups=[['Nguyễn Việt Dũng','DevVoid-echo'],['Le Khanh Ngoc'],['Johnluyf'],['Thái Sơn'],['Littlecloud7'],['Binh Ngo','Bình Ngô'],['Hoàng Huy'],['tuanpham8c12-droid']]
 assert {n for row in groups for n in row}==set(data)
 rows=[]
 for col,names in zip('FGHIJKLM',groups,strict=True):
  paths=set().union(*(data[n]['paths'] for n in names))
  counts=Counter()
  for n in names: counts.update(data[n]['areas'])
  rows.append([col+(' *' if col in 'LM' else ''),str(sum(len(data[n]['commits']) for n in names)),str(len(paths))]+[str(counts[n])for n in ['frontend','backend','database','tests','docs']])
 assert sum(int(row[1]) for row in rows)==72
 return ['### Kiểm chéo phạm vi đóng góp và cách duy trì kho',
 'Bài Git trên Teams (1797295291263, ngày 15/12) gợi ý kiểm cấu trúc, tài liệu, quy trình Git, kiểm thử, CI và đối chiếu đóng góp theo người. Tệp thực hành phần 1 có 68 trang, mô tả năm bài lab. Phần 2 lấy ví dụ một đồ án khóa trước. Chưa xác minh hướng dẫn chấm riêng HD-DR09. Phản hồi 1798015140012 về tổng 100 điểm áp dụng cho nhóm tự chia. Không tự phân điểm thay nhóm.',
 'Bảng dưới dùng đúng thứ tự cột ver2 đã đối chiếu, gộp bí danh như bảng tác giả ở trên. Với mỗi commit không gộp, so danh sách tệp đổi với cha trực tiếp, tính cả commit đầu. Cột đường dẫn đếm tệp duy nhất theo người trong toàn kho. Năm cột cuối đếm số commit chạm tới từng thư mục. Một commit có thể góp mặt ở nhiều cột. Dấu * chỉ hai trường hợp chưa có dòng tự khai.',
 table(['Cột','Commit','Đường dẫn','frontend','backend','database','tests','docs'],rows),
 'Ví dụ, 17 trong 31 commit ở G chạm thư mục tests. Ở I, 5 trong 12 commit chạm tests, 4 chạm backend. Việc một con số trùng số tự khai không chứng minh nhóm đã dùng cách lọc đó. Cần đối chiếu thay đổi thực, người mở PR và mục tiêu Sprint trước khi xác nhận trách nhiệm.',
 '**Ba điểm có thể cải thiện**',
 '1. Ghi SHA của từng lần giao, link CI và các mục thay đổi vào checklist. Sơ đồ 06 ghi 78 ca backend, bộ pytest trên mã khảo sát chạy 87. Gắn mỗi con số với đúng commit để người nhận biết trường hợp nào cần kiểm tra lại.',
 '2. Ghi rõ người đọc thay đổi và kết quả rà soát trên từng PR. Với các thay đổi xuyên lớp như #7 và #9, cần chỉ ra ai kiểm hợp đồng API và kết quả khi hai thao tác đến gần nhau. API GitHub không có bản ghi review chính thức cho 20 PR đã đọc.',
 '3. Bổ sung kiểm thử chuông và luồng hệ thống vào CI trên CSDL thử. `.github/workflows/ci.yml` chạy pytest với Python 3.13 và PostgreSQL 16, cùng `npm run test:posts` trên Node 20. Lệnh frontend chỉ gọi `posts/tests/api-contract.test.mjs`. Chưa thấy job gọi `tests/system/run_system_tests.py`. Đề xuất chạy ca 13 thông báo, lọc hai trạng thái và lỗi ghi 503 ở mỗi PR thay đổi chuông.']
def stored_proof(k):
 proof=js('cross-R40')
 assert proof['RR']==sha(FINAL/(RR+'.xlsx')) and proof['student']==idn
 if k=='U':
  assert proof['stored']['U']==dict(orders=15,confirmed=250000)
  return ['### Đối chiếu với CSDL sau khi chạy',
  'Lúc 12:32:01 ngày 27/12, truy vấn chỉ đọc trên `ur202416568` đối chiếu mã vận đơn của U01–U06, U08, U09, U13–U15 và U44–U47. Cả 15 đơn khớp log về cân, cước và tiền thu hộ. Cước cho U05 và U47 là 20.000 đ như U06, dù hai đơn này vượt ngưỡng. U15 và U46 cùng lưu 16.010.000 đ, vượt trần 6.010.000 đ. U09 và U45 lưu COD dương 125.000 đ và 80.000 đ sau khi nhập số âm.',
  'U01 và U06 đều có ba mốc từ AT_HUB đến DELIVERED. Số đã xác nhận là 240.000 + 10.000 = 250.000 đ. Không cộng thêm phiên 10.000 đ của U06 đã bị từ chối. Trong tổng 500.000 đ đang hiện ở U57 có 250.000 đ đã được xác nhận. Các dòng đã lưu và phép thử ghi U34, U36 cho thấy vấn đề ở số tiền gợi ý trên màn hình.']
 assert proof['stored']['B']['matched_post']==2 and proof['stored']['F']['matched_post']==1
 return ['### Kiểm lại dữ liệu sau D01–D18',
 'Truy vấn chỉ đọc lúc 12:32:01 ngày 27/12 đối chiếu ID từ D01 và nhật ký HTTP với khóa bài, yêu cầu và bàn giao. Bài số 2 trên bản gốc và bài số 1 trên bản sửa đều có một yêu cầu được duyệt, một bị từ chối, lịch 06:30 ngày 12/01/2027, một bàn giao hoàn tất và một đánh giá. Bài số 1 trùng tên ở cơ sở gốc thuộc lần chạy dở trước đó nên được loại bằng ID.',
 'Sau D06, mỗi bản có một lượt bàn giao đã hủy và một lượt mới còn chờ. D07 còn một lượt chờ trên bản gốc và không có lượt nào trên bản sửa, khớp thứ tự thắng khác nhau ở hai log. Khi kết thúc D14, cả 13 thông báo trong từng bộ đã đọc. D18 có 25/25 đã đọc trên bản sửa. Không có bản ghi nào trong các tập này lệch giữa cờ đã đọc và thời điểm đọc. Đây là kiểm tra trạng thái cuối. Để kiểm lại phản ứng ngay khi PATCH trả 503, dùng ảnh và log D12 trước lần thử lại.']
def team_rounds():
 data=js('rounds-R41')['DR']
 assert data['same_paths']==153 and len(data['team_ui_ids'])==17 and data['earlier_ui_kept']==31
 refs=data['revisions']
 return ['### Vì sao slide và báo cáo có số ca khác nhau',
 'PDF trong kho ở PR #19 có 13 trang. Trang 5 mô tả vòng đời từ đăng bài đến đánh giá. Trang 6–9 mô tả kiến trúc, 44 thao tác API và bảy bảng. Trang 11 ghi 99,7% và 1.072 lần gọi API. Các số này khớp vòng 1 trong lịch sử của `tests/report/README.md` và `02-system-test-results.md`. Chưa thể xác nhận liên kết O54 yêu cầu đăng nhập có cùng nội dung với PDF.',
 table(['Mốc của nhóm','Hệ thống','Backend','Frontend','Giao diện','Tổng đạt','Lần gọi API hệ thống'],[
 ['Vòng 1 ngày 12/12','150','78','20','47','294/295','1.072'],
 ['Vòng 2 ngày 13–14/12','155','87','20','48','310/310','1.103']]),
 'Vòng đầu có 46/47 UI đạt. Nhóm ghi BUG-01 ở lần này. Bảng tổng hợp sau sửa tăng 5 ca hệ thống, 9 backend và 1 UI. Đối chiếu từng ID trong `03-ui-test-results.md` với `evidence/ui-regression-run.log` cho thấy 17 ca UI được kiểm lại, 31 ca giữ kết quả cũ. Vì vậy 48 là tổng kết quả gần nhất theo ID. Phần chạy lại độc lập trên mỗi bản gồm 155 + 87 + 20 = 262 ca tự động của nhóm. Các phép đo D01–D18 được trình bày riêng.',
 'Hai lần ghi báo cáo ở `'+refs['27dae16']+'` và `'+refs['6d3fb41']+'`. Mốc mã được nhóm dùng ở vòng 1 là `'+refs['84f65a5']+'`. Mốc mã cuối vòng 2 là `'+refs['405671e']+'`. Cả 153 tệp thuộc frontend, backend, database và tests/system ở mốc sau trùng bản khảo sát. Riêng báo cáo chạy hệ thống và pytest của nhóm nêu mã `fefd0e1217fcd498dc5265ab02340d53ea9232be`. Trong cùng phạm vi 153 tệp, chỉ `frontend/js/api/notifications.js` thay đổi từ mốc này đến bản khảo sát.',
 'So tĩnh `header.js` ở hai mốc mã trên cho thấy dòng 118 đều tải trang đầu với giới hạn 12, dòng 137 đều bỏ qua lỗi ghi và dòng 141 vẫn cho chuyển trang. Dấu vết này giúp định vị mã cần kiểm lại. Chưa có căn cứ gắn hai vòng thử với V1/V2 hoặc khẳng định nhóm từng ghi nhận cả hai sai lệch. Reviewer chỉ đọc mã ở hai mốc cũ.']
def ur_plan():
 rec=js('rounds-R41')['UR']
 assert rec['spreadsheet_in_available_git_history']==False and rec['CI58']['updated_at'].startswith('2026-12-14T16:25:17')
 return ['### Đối chiếu cam kết Sprint với ca kiểm',
 'H14 trong bảng lớp nêu điều phối và vận hành. Slide Sprint 2 trang 6–7 và 11 mô tả UC15–UC20. UC16 cho phép nhân viên và quản lý điều phối. Đúng cặp vai đó cho kết quả khác nhau ở U17, U18 và U43. Slide Sprint 3 trang 16–17 vẫn giao bước này cho nhân viên. Không thể dùng kết quả đạt ở vai quản lý thay cho nhân viên.',
 'I14 nêu đối soát tiền và tra cứu. Đối chiếu trang 8 của Sprint 3 với U33–U36 và U53–U57, trang 9 với U25–U27 và U30–U32. Máy chủ chặn nộp trùng nhưng giao diện cộng sai. Thông tin người nhận được che nhưng nhãn thời gian lại sai.',
 'Trang 16 còn nêu 103/103 kịch bản. Trên bản khảo sát, bộ nội bộ và E2E có tổng cộng 159 ca. So với nhánh Sprint 3, Git ghi nhận thay đổi hoặc thêm ba tệp kiểm thử về tạo đơn, tính cước và cập nhật trạng thái. CI #58 ghi thành công lúc 23:25 ngày 14/12 theo giờ Việt Nam. Thiếu ánh xạ từng ca với số 103 nên không suy ra số ca nhóm đã thêm. Trong lịch sử các nhánh đã tải không có bản Excel Sprint Backlog. Các slide và mô tả trong bảng lớp chỉ giúp kiểm phạm vi, chưa chứng minh trạng thái chi tiết ở N3.']
def check_guide(k):
 evs=js('cross-R40')['expected'][rfull[k]]
 result=evs['record']
 scope='UR - Review Record' if k=='U'else 'DR - Review Record'
 return ['### Khi mở được bản sao Google Sheets',
 'Sau khi chọn định danh ở B2, kiểm cả ba tiêu đề của vai này. Tên nhóm dự kiến là **'+('SE_15' if k=='U'else 'SE_08')+'**. Đọc A và B của Findings trước khi đối chiếu E của Review Record với G cùng hàng. Bảng dưới suy từ biểu thức mẫu, chưa phải giá trị đã tính trên Sheets. Giữ công thức ở các ô này.',
 table([scope,'ID dự kiến ở cột E'],[[p,item['expected']]for p,item in result.items()])]
def apply_course(k,text):
 assert k in ('U','D')
 rechecks={v['key']:v for v in js('recheck-T29')}
 assert len(rechecks)==12 and all(v['ok'] for v in rechecks.values())
 assert all(rechecks[n]['same'] for n in ['15.xlsx','08.xlsx','08v2.xlsx','guide.docx'])
 assert rechecks['git15']['time'][11:16]==rechecks['git08']['time'][11:16]=='11:58'
 from history_notes_202416568 import extras,extra_count
 text=insert(text,'## '+rfull[k]+'01 ·',sources(k)+(extras(k) if k=='D' else []))
 assert text.count('### Việc còn thiếu trước khi nộp')==1
 if k=='D':
  text=insert(text,'## DR03 ·',architecture())
  text=insert(text,'## DR04 ·',stored_proof(k))
  text=insert(text,'### Kiểm lại lỗi đã ghi nhận',team_rounds())
  text=insert(text,'## Sửa lỗi trên bản sao và kiểm hồi quy',gitwork())
 else:
  text=insert(text,'## UR02 ·',ur_plan())
  text=insert(text,'## UR06 ·',stored_proof(k))
  text=insert(text,'| ID | Ca | Đối chiếu mã nguồn |',extras(k)+['### Vị trí mã nguồn liên quan'])
 text=insert(text,'### Việc còn thiếu trước khi nộp',[extra_count()]+check_guide(k))
 return insert(text,'### Việc còn thiếu trước khi nộp',practice(k))
