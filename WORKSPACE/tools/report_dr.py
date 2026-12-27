from report_common import *
from dr_extra import etable
from csv import DictReader
import io
head=rev('D','bb662d0')
mid=rev('D','4bf6b48')
treesha=rev('D',b+'^{tree}')
assert treesha==rev('D',head+'^{tree}')=='4839d8f855401c9c89416670c826b624422eb663'
assert git('fix08','rev-parse','HEAD^')==b and git('fix08','rev-parse','HEAD')==f
assert git('fix08','diff','--name-only',b,f)=='frontend/js/components/header.js'
assert len(DPR)==20 and sum(v['included'] for v in DPR.values())==19 and not sum(v['review_count'] for v in DPR.values())
assert set(ID['D'])=={i for i,v in case['B'].items() if v['result']=='FAIL'}
assert len(case['B'])==len(case['F'])==14 and all(v['result']=='PASS' for v in log['F'])
def dc(c):return commit('D',c)
def pr(n):return link('#'+str(n),urlpr(n))
def co(tag,path,line=''):return cit('D',tag,path,line)
def ap(tag,path,line=''):return co(tag,'backend/app/'+path+'.py',line)
def dstart(public):
 x=header('D',public)
 x+=['## Kết luận bảo trì','**Có thể hoàn tất luồng trao tặng trên mã khảo sát.** Chỉ chủ bài được xác nhận hoàn thành. Người nhận kiểm tra lịch hẹn, kết quả và lịch sử từ tài khoản của mình. Chuông thông báo có hai lỗi logic cục bộ. Bản vá cho phép xem đủ danh sách và giữ người dùng ở lại khi ghi trạng thái đọc thất bại.',
 table(['Phép kiểm','Bản gốc','Bản sửa cục bộ','Chứng cứ'],[
 ['Bộ tự động của nhóm','262/262','262/262',evidence('B-SUITES.txt','F-SUITES.txt')],
 ['Cùng 14 ca độc lập','11 PASS, 3 FAIL','14 PASS',evidence('D-BASE.md','D-FIX.md')],
 ['Hồi quy D15–D18','Không chạy','4/4',evidence('F-EXTRA.md')],
 ['Sửa đổi','2 nguyên nhân L2','1 tệp, thêm 75 dòng, bỏ 18 dòng',evidence('D-PATCH-notifications.patch')]]),
 'Ba lượt trượt tạo hai ID. D10 và D11 cùng thiếu điều khiển danh sách, D12 là lỗi xử lý kết quả ghi. Các con số trên chưa xác nhận đạt điều kiện sửa trên V2 chính thức.']
 x+=context('D',public)
 x+=[table(['Mốc','Tham chiếu','Căn cứ sử dụng'],[
 ['Mã chạy',dc(b),'14/12/2026 lúc 21:09:15. Merge PR #19, chứa các thay đổi đóng lỗi và tài liệu thiết kế ở PR #18, #20. Giữ riêng bản gốc.'],
 ['Sửa giới hạn 12',dc(mid),'26/12 lúc 17:46:11. Nội dung thêm tải trang tiếp, vẫn bỏ qua lỗi khi ghi trạng thái đọc. Có bằng chứng nhóm biết giới hạn 12.'],
 ['Đầu nhánh main',dc(head),'26/12 lúc 20:50:40. Hoàn tác thay đổi trên. Cùng cây Git với mã đã kiểm, kể cả header.js.'],
 ['Bản sửa thử',f,'27/12 lúc 04:29:37. Cha là mã chạy. Nhánh review/202416568-notifications chỉ ở máy cục bộ.']]),
 'Cùng mã cây **'+treesha+'** cho bản chạy và HEAD. Tính đồng nhất nội dung không xác định được thời điểm nộp. Đã tách bản lưu chỉ đọc, bản chạy và bản thử sửa. Không ghi lên kho nhóm, không push hay mở PR.',
 'Dùng tab ver2 của 172880_SE_08_Checklistv2.xlsx. Giá trị, liên kết và công thức trùng với ver2 trong 172880_SE_08_Checklist.xlsx. So ver1 có thay đổi ở dòng 4, 6, 56 và 57. Dòng Update và liên kết prototype củng cố lựa chọn này. Hai tab lịch sử PR và đóng góp ở tệp nhiều tab vẫn là căn cứ đối chiếu. Tên ver2 là thông tin của checklist.',
 'Đã đọc Product Vision O2, Product Backlog O3, ba Sprint O4, 52 User Story trong O5 và mười hình prototype O6. Đối chiếu với '+', '.join([co('ma trận','docs/increment/traceability-matrix.md'),co('triển khai','docs/increment/deployment-guide.md'),co('thiết kế dữ liệu','docs/database_ERD/data-design.md'),co('báo cáo mẫu thiết kế','docs/design_pattern/README.md'),co('kế hoạch test','tests/README.md'),co('báo cáo cuối','tests/report/README.md'),co('bug report','tests/report/01-bug-report.md'),co('hồi quy','tests/report/05-regression-checklist.md')])+'. Có slide PDF 13 trang trong kho và bốn video đã kiểm 12 khung hình mỗi tệp. Chưa đọc được nội dung đằng sau liên kết O54. Không suy SHA từ video.']
 if not public:x+=['Đã đối chiếu thêm [bản nhiều tab]('+cold+') và [bản ver2 độc lập]('+CH['D']+'). Bản gốc được lưu riêng tại WORKSPACE/sources/original08.zip.']
 x+=['## DR01 · Dựng, chạy và đối chứng',
 'Môi trường Windows, Python 3.12.10, pytest 9.2.0, FastAPI 0.162.7, Uvicorn 0.54.0, psycopg 3.3.9, Node.js 26.13.1, npm 11.20.0, PostgreSQL 16.16 và Chrome 159.0.8154.113 ở chế độ không hiển thị. Dùng mã HTML, CSS và ES Modules tĩnh, không có bước đóng gói frontend riêng. Cài Python trong môi trường ảo rồi khởi động ASGI và kiểm các trang bằng HTTP.',
 table(['Mục','Thiết lập đã kiểm'],[
 ['Dữ liệu','Cụm riêng trên cổng 56568. Tạo hai CSDL UTF-8 với ICU vi-VN. Nạp database/init.sql. Bộ kiểm thử hệ thống có schema cách ly.'],
 ['Dịch vụ','API và web gốc ở 46569 và 46570, bản sửa ở 46571 và 46572. Máy chủ tĩnh đổi địa chỉ API trong phản hồi cấu hình. Tệp nguồn trên đĩa giữ nguyên.'],
 ['Kiểm tra chạy','API và trang web của cả hai bản trả HTTP 200. D01–D05 xác nhận tạo bài, yêu cầu, chọn người, đặt lịch, hoàn tất và đối soát lịch sử.'],
 ['Sai khác môi trường','Locale C so tên hàng tiếng Việt sai khi đổi chữ hoa thường. POST-11 trượt, bộ hệ thống đạt 154/155. Lượt pytest đầu còn ba lỗi gồm hai phép kiểm CORS. Lượt kế dùng chuỗi CORS sai JSON, dừng khi đọc cấu hình.'],
 ['Khắc phục','ICU vi-VN cho phép so Áo khoác và ÁO KHOÁC đúng. Truyền danh sách origin dạng JSON hợp lệ theo bộ test cho cổng 5500 trong riêng tiến trình kiểm. Dịch vụ web vẫn dùng cổng đã tách. Hai cảnh báo phụ thuộc của pytest được giữ trong log.']])]
 if public:x+=['Các lệnh chính gồm uv venv và uv pip install với backend/requirements.txt, chạy Uvicorn cho app.main:app, máy chủ tĩnh cho frontend, npm run test:posts, python -m pytest -p no:cacheprovider -v --tb=short và trình chạy tests/system/run_system_tests.py. Nhật ký HTTP đã lọc tại '+evidence('B-HTTP.txt','F-HTTP.txt')+'.']
 else:
  x+=['Lệnh dưới đây tóm tắt lượt thực thi từ WORKSPACE. run08 dùng drvn202416568 và fix08 dùng fixvn202416568. Thông số kết nối được cấp trong tiến trình riêng. Chỉ kiểm khi đã trỏ vào đúng CSDL thử. Không chạy lại thao tác khởi tạo trên dữ liệu có sẵn.',
 r"""~~~powershell
. ./tools/env.ps1
. ./tools/db.ps1
uv venv --python (Get-Command python).Source venv08
uv pip install --python venv08/Scripts/python.exe -r run08/backend/requirements.txt
# Bốn tiến trình riêng, mỗi lệnh chạy từ thư mục backend hoặc frontend tương ứng
python -m uvicorn app.main:app --host 127.0.0.1 --port 46569
python -u ../../tools/static08.py 46570
python -m uvicorn app.main:app --host 127.0.0.1 --port 46571
python -u ../../tools/static08.py 46572
# Từ WORKSPACE, nhãn sau là nhãn lịch sử đã dùng
./tools/test08.ps1 run08 icu
./tools/test08.ps1 fix08 fixicu
node tools/review08.cjs run08 before2
node tools/review08.cjs fix08 after1
node tools/edge08.cjs fix08 edgefix1
~~~""",
 'Trong từng cây mã, bộ lệnh test chạy npm run test:posts tại frontend, python -m pytest -p no:cacheprovider -v --tb=short tại backend và gọi tests/system/run_system_tests.py qua tools/suite.py. Trình bọc chuyển ba tệp đầu ra về AUDIT để bảo toàn bản nộp. Các nhãn log đã tồn tại, khi tái hiện phải dùng nhãn mới. Xem AUDIT/commands.txt, services.txt, health2.log, pytest-resume.log, system-orig.log, pytest-vn.log và các log có hậu tố icu hoặc fixicu. Nhật ký HTTP đã lọc tại '+evidence('B-HTTP.txt','F-HTTP.txt')+'.']
 return x

def dend(public):
 x=['## Sửa lỗi trên bản sao và kiểm hồi quy',
 'Nhánh thử chỉ thay đổi '+co('frontend/js/components/header.js','frontend/js/components/header.js',118)+'. Dấu vết sửa ngày 26/12 cho thấy nhóm từng nhận diện giới hạn 12 thông báo và đã hoàn tác lần sửa đó. Chưa có căn cứ xác nhận họ đã biết thiếu bộ lọc hoặc nhánh lỗi 503 trong V1. Không gán nhãn lỗi mới cho phần giới hạn 12. Hai lỗi L2 tách biệt vì một lỗi ở tải và lọc dữ liệu, lỗi kia ở luồng ghi rồi chuyển trang.',
 'Chạy cùng trình kiểm thử trên hai bản. Trước sửa, D10 không đến mục 01, D11 thiếu bộ lọc, D12 chuyển tới danh sách yêu cầu dù trạng thái chưa đổi. Sau sửa D10 đọc được mục cuối, D11 lọc độc lập với số trên chuông, D12 ở lại và báo thử lại. D13 dùng phản hồi thật để kiểm đường dẫn. D14 đưa số chưa đọc về 0. Không có thay đổi ở backend, schema hay tệp kiểm thử của nhóm.',
 table(['Phép đối chiếu','Trước','Sau'],[
 ['Mã và thời gian đo',b+' · 04:27:02–04:27:15',f+' · 04:29:56–04:30:08'],
 ['D10, D11',evidence('B-D10-bell.png'),evidence('F-D10-page2.png','F-D11-read.png','F-D11-unread.png')],
 ['D12 · giả lập đúng một lần 503 cho PATCH',evidence('B-D12-write-failed.png'),evidence('F-D12-write-failed.png')],
 ['Trạng thái sau thao tác',evidence('D-BASE.md','B-HTTP.txt'),evidence('D-FIX.md','F-HTTP.txt')],
 ['Hồi quy tự động',evidence('B-SUITES.txt'),evidence('F-SUITES.txt')]]),
 finding_report('D'),
 '### Kiểm bổ sung chỉ trên bản sửa',
 'D15–D18 dùng 25 bài thử. Đã đánh dấu trước một mục. D16 giữ lại phản hồi của bộ lọc cũ cho đến khi danh sách mới hiển thị. D17 mô phỏng một sự cố khi ghi toàn bộ, D18 kết nối lại API thật. Không cộng các ca này vào mẫu trước sửa. '+evidence('F-EXTRA.md')+'.',etable(),
 'Bản vá '+link('D-PATCH-notifications.patch',ev('D-PATCH-notifications.patch'))+' có SHA-256 '+sha(A/'notifications.patch')+'. Đã kiểm khả năng áp dụng trên bản gốc bằng git apply --check. Muốn tái lập cần tạo bản sao từ commit gốc, nạp lược đồ thử riêng, kiểm ba ca lỗi, áp patch vào bản sao và chạy lại cùng dữ liệu logic, sau đó kiểm D01–D09, D13–D14 và bộ tự động. Chỉ so kết quả khi API và web cùng trỏ đúng bản.',
 '## Phụ lục đối chiếu hướng dẫn giảng viên',
 'Mã HD dưới đây dùng trong báo cáo. Địa chỉ dòng tham chiếu bản DR của RR. Không thay đổi danh sách chọn của mẫu.',
 table(['Mục','Căn cứ tương ứng','Vị trí RR và giới hạn'],[
 ['HD-DR01','DR01, D01–D05, cài và chạy trực tiếp từ mã.','DR01-01 dòng 7. Mốc V2 còn chờ.'],
 ['HD-DR02','DR07, O3/O4 Sprint 2, PB42/48/49 và sáu task.','DR07-KHAC dòng 20. Các nhiệm vụ có bằng chứng đối ứng.'],
 ['HD-DR03','DR07, năm chuỗi US qua AC, UML, code, CSDL và kết quả.','DR07-01 dòng 19. Hai US thông báo còn sai ở mã gốc.'],
 ['HD-DR04','DR04, Activity 02 và Sequence 04A. ERD 07 với bài, yêu cầu và bàn giao.','DR04-01 dòng 13 và DR04-KHAC dòng 14.'],
 ['HD-DR05','DR02, luồng frontend → FastAPI → PostgreSQL.','DR02-01 dòng 9. Hướng dẫn riêng NOT PROVIDED.'],
 ['HD-DR06','DR06, Repository, Dependency Injection và cơ chế sự kiện.','DR06-01 dòng 17. Có mẫu với mã thực thi.'],
 ['HD-DR07','DR05, 155 ID khớp bản nhóm và 11 ví dụ có thời gian.','DR05-01 dòng 15. 48 UI không tính vào lượt chạy lại.'],
 ['HD-DR08','DR08, diff của #7, #9, #11, #18.','DR03-KHAC dòng 12 và DR08-01 dòng 21.'],
 ['HD-DR09','DR08, tám cột, sáu dòng khai, 20 PR và dữ liệu tác giả.','DR08-01 dòng 21. Thiếu hướng dẫn riêng và hai dòng tự khai.'],
 ['HD-DR10','D10–D12 trên gốc. Tách danh sách và điều hướng.','Findings dòng 7–8, DR07-01 và DR03-01.'],
 ['HD-DR11','Hai L2. 11/14 → 14/14, 262/262 trên mỗi bản, thêm 4/4 sau sửa.','Findings M7:S8. Đã kiểm trên bản khảo sát, chưa chứng nhận V2.']])]
 x+=foot('D',public)+[appendix('D',public)]
 return x
def dbody(public):
 return dstart(public)+dreview()+dtrace(public)+dend(public)

def dtrace(public):
 x=['## DR06 · Mẫu thiết kế trong mã',
 'Báo cáo thiết kế đếm 54 vị trí thuộc chín mẫu. Đã đối chiếu cụ thể các trường hợp dưới đây. Số vị trí dùng không tương đương số mẫu độc lập hay số lớp.',
 table(['Mẫu','Cơ chế và chứng cứ','Giới hạn hoặc khuyến nghị'],[
 ['Repository',ap('receive_requests/repository','receive_requests/repository',110)+' tách cập nhật có điều kiện, khóa và truy vấn khỏi accept_request. D06, D07 kiểm trạng thái cuối.','Còn SQL trực tiếp ở dịch vụ bàn giao. Chưa thể kết luận mọi truy vấn đều được tách.'],
 ['Dependency Injection',ap('get_conn','core/db',70)+' cung cấp kết nối cho get_current_user. require_admin nhận người dùng qua Depends. Lời gọi trong router dùng chung phạm vi request.','Ưu điểm là chủ động kiểm soát vòng đời kết nối. Cần giữ cùng kết nối cho các thao tác trong một giao dịch.'],
 ['Singleton',ap('get_settings','core/config')+', pool trong core/db.py và pollTimer ở header.js.','Đây là cache, pool theo tiến trình và bộ định giờ theo trang. Không bảo đảm chỉ một thực thể giữa nhiều worker hoặc tab.'],
 ['Observer',co('header.js','frontend/js/components/header.js',223)+' phát và lắng nghe pending-reviews-changed. D04 xác nhận số thay đổi sau đánh giá.','Sự kiện có bên phát và bên nhận độc lập. Hỏi số chưa đọc theo chu kỳ là polling, tự nó chưa chứng minh Observer.'],
 ['State Machine',ap('_can_finish','handovers/service',120)+' kiểm bộ ba trạng thái. D05–D07 thử chuyển tiếp và xung đột.','Có điều kiện chuyển trạng thái trong service và ràng buộc ở CSDL. Không thấy căn cứ cần thêm lớp State chỉ để đủ mẫu.']]),
 '## DR07 · Sprint 2 và truy vết qua các lớp',
 'Đối chiếu O3 với O4 theo mã US và trạng thái. Sprint 1 có 9, Sprint 2 có 22, Sprint 3 có 24. Ba mục US13.1–US13.3 của Sprint 3 ở To Do. 52 mục Done trùng tập ID trong O5 và ma trận. Vision O2 tập trung vào lần trao đồ có thể kiểm chứng. Chọn ba công việc của Sprint 2 có quan hệ trực tiếp với kết quả đó.',
 table(['Product Backlog ↔ Sprint 2','Nhiệm vụ nhóm ghi Done','Bằng chứng đối chiếu','Kết luận trên mẫu'],[
 ['PB42 · US9.2 ↔ dòng 48','T9.2-1 · dòng 49, chấp nhận yêu cầu trong giao dịch.','receive_requests/service.py:123, APR-03 đến APR-05, DB-05, D01 và D06.','Đạt. Một người được chọn, bài giữ riêng.'],
 ['PB48 · US10.3 ↔ dòng 65','T10.3-1 và T10.3-2 · dòng 66–67, lưu phương thức, lịch hẹn và API.','handovers.meeting_time, meeting_location, receive_method và update_handover. HO-06, D02, D03.','Đạt. B đọc được thay đổi của A và giờ hẹn khớp.'],
 ['PB49 · US10.4 ↔ dòng 69','T10.4-1, T10.4-2, T10.4-3 · dòng 70–72, API, nút xác nhận và test xuyên luồng.','Nút gọi completeHandover ở handover.js:181. HO-10, HO-11, E2E-01 và D04–D05.','Đạt. B không tự xác nhận được, A xác nhận và hai bên thấy kết quả.']]),
 table(['Yêu cầu và AC','Thiết kế','Mã và dữ liệu','Ca, kết quả'],[
 ['US9.2 · chỉ chủ bài chấp nhận mục đang chờ','Activity v_20, sequence 4A bước 14–17','post-requests.js:68 → PATCH /api/requests/{id}/accept → accept_request. receive_requests, posts, handovers.','APR-03, DB-05, D01/D06 đạt.'],
 ['US10.3 · hai bên xem được lịch đã lưu','Activity v_23, sequence 4A phần 3','PATCH /api/handovers/{id} → handovers/service.py:77 → repository.update. handovers, notifications.','HO-06, NOTI-15, D02/D03 đạt.'],
 ['US10.4 · chỉ người cho chốt bài đã có người nhận','Activity v_26–27, sequence 4A bước 31–35','PATCH /api/handovers/{id}/complete → service.py:124. handovers, posts, receive_requests, notifications.','HO-10, HO-11, D04/D05 đạt.'],
 ['US11.4 · xem đủ, lọc được, số chưa đọc độc lập','Sequence 4B và thành phần chuông. Điều kiện chi tiết lấy ở PB56.','GET /api/users/me/notifications → service.py:43 → notifications. header.js chỉ lấy trang 1.','NOTI-09 và D09 đạt ở API. D10/D11 trượt ở UI rồi đạt sau sửa.'],
 ['US11.6 · ghi đã đọc trước khi mở đích','Thông báo và điều hướng, điều kiện thứ tự lấy ở PB58.','PATCH /api/notifications/{id}/read → service.py:56. Kiểm is_read và read_at trước khi chuyển.','NOTI-10 kiểm ghi thành công. D12 trượt khi 503 rồi đạt sau sửa. D13 kiểm thử lại.']]),
 '## DR08 · Lịch sử tích hợp và công sức đóng góp',
 'Tại commit khảo sát có 72 commit không phải merge. Lấy danh sách PR, đối chiếu SHA với lịch sử và kiểm phản hồi qua API reviews cho từng PR. Trong 20 PR, 19 đã gộp và có trong lịch sử. PR #15 không gộp. Cả 16 SHA ngắn trong các dòng có số PR của tab Commits & PRs khớp SHA gộp. Tab này chưa liệt kê #15, #18, #19 và #20. Không thấy bản ghi review chính thức trong dữ liệu API. Không suy rằng đã có người phản biện độc lập hoặc không có trao đổi ngoài GitHub.',
 '### Đọc thay đổi so với cha thứ nhất',
 table(['PR và commit gộp','Mục đích và thay đổi đã kiểm','Nhận xét đối chiếu'],[
 [pr(7)+' · '+dc(DPR[7]['sha']),'Frontend Sprint 2. requests.api.js và handovers.api.js thêm lệnh PATCH, trang duyệt gọi acceptRequest, trang bàn giao gọi completeHandover.','Khớp thao tác US9.2 và US10.4. Thay đổi xuyên trang cần kiểm cả cập nhật menu sau khi hoàn tất, nội dung được điều chỉnh thêm tại #18.'],
 [pr(9)+' · '+dc(DPR[9]['sha']),'Backend Sprint 2. Thêm kiểm chủ bài, khóa khi duyệt, tạo bản ghi bàn giao và chốt các yêu cầu chờ.','D06 và D07 cho kết quả tương thích với khóa và điều kiện trạng thái. Truy vấn danh sách chờ đang đặt ở service làm khó tái dùng.'],
 [pr(11)+' · '+dc(DPR[11]['sha']),'Backend và giao diện chuông. Hàm gọi nhận page, limit và isRead. Thành phần tiêu thụ cố định page=1, limit=12. Nhánh bấm bỏ qua lỗi ghi.','Khoảng trống so với PB56 và PB58. Đã đối chiếu ở D09–D13. Người viết thay đổi không mặc nhiên chịu trách nhiệm toàn bộ cho lỗi.'],
 [pr(18)+' · '+dc(DPR[18]['sha']),'Cập nhật múi giờ thông báo, điều hướng khi hết phiên và sự kiện làm mới số đánh giá. Bổ sung kiểm thử.','D03, D04 và D08 xác nhận ba hành vi. Phạm vi đó chưa bao phủ lỗi 503 khi đánh dấu.']]),
 '### Đóng góp theo cột ver2',
 'Bảng khai có tám tên. Tab Thành viên & Đóng góp có sáu dòng dữ liệu, thứ tự hai cột giữa khác ver2. Đối chiếu theo tên và bí danh, không theo số hàng. Số commit chỉ dùng để tìm chênh lệch. Chưa có hướng dẫn chấm công sức riêng HD-DR09.']
 parts=[
 ('16','16','PR #1, #12, #14. Chức năng tài khoản, quản trị và tài liệu Increment. Hai tên tác giả khớp bí danh được khai.'),
 ('31','31','PR #13, #16, #17. Đánh giá, kiểm thử hệ thống và đối chiếu hồi quy.'),
 ('2','2','ea33588 sửa CSDL, 84f65a5 thêm UML và ERD. Tác giả commit con có thể khác người mở PR #2.'),
 ('5','12','PR #3, #9, #18, #20. API, dữ liệu, sửa lỗi và tài liệu. Cần chốt mốc đếm hoặc cách lọc trước khi giải thích phần lệch.'),
 ('7','7','PR #4, #7, #8, #10. Danh sách bài, bàn giao, hồ sơ và hợp đồng API.'),
 ('2','2','PR #11 và cấu hình giao diện. Gộp hai biến thể tên theo khai báo trong tab đóng góp.'),
 ('—','1*','a93b0ed sửa số chờ đánh giá, có trong lịch sử #18. Không tính #15 là đã gộp.'),
 ('—','1*','8297117 bổ sung slide trong PR #19. Dấu vết tệp không xác định số giờ làm.')]
 names=membernames('D')
 x+=[table(['Cột ver2','Khai','Đếm','Căn cứ và giới hạn'],[[(chr(70+i) if public else chr(70+i)+' · '+names[i]),declared,verified,why] for i,(declared,verified,why) in enumerate(parts)]),
 'Dấu * chỉ tương ứng dự kiến theo tên tác giả hoặc tài khoản và tệp. Thiếu dòng tự khai của hai người nên chưa đủ căn cứ chốt chủ thể hoặc mức công sức. Không dùng số lần bấm merge để thay người làm hoặc người review.']
 if not public:
  x+=[table(['PR','Người mở','Tác giả commit con theo Git','Tên trên commit gộp','Bản ghi review'],[[pr(j),DPR[j]['author'],', '.join(dict.fromkeys(DPR[j]['authors'])),DPR[j]['merger_name'],DPR[j]['review_count']] for j in [7,9,11,18,19,20]]),
  'Các tên trên commit chỉ là metadata trong Git. PR #18 chứa cả commit của người khác. Những nhánh gộp lồng nhau không được cộng lại thành nhiều sản phẩm.']
 return x

def systemrows():
 rows={r[0]:r for r in list(__import__('csv').reader(io.StringIO(rd(A/'DR-system-compare.tsv')),delimiter='\t'))[1:]}
 assert len(rows)==155 and all(row[1:3]==['True','True'] and int(row[3])>=0 and int(row[4])>=0 for row in rows.values())
 tests={v.split('|')[1].strip():v.split('|')[3].strip() for v in rd('run08/tests/cases/02-system-test-cases.md').splitlines() if v.startswith('| ') and v.split('|')[1].strip() in rows}
 return table(['ID của nhóm','Điều kiện','Báo cáo nhóm','Gốc (ms)','Sửa (ms)'],[[c,tests[c],'PASS','PASS · '+rows[c][3],'PASS · '+rows[c][4]] for c in ['APR-03','APR-04','APR-05','HO-06','HO-10','HO-11','NOTI-09','NOTI-10','DB-05','DB-06','E2E-01']])
def dreview():
 x=['## DR02 · Kiến trúc và dòng dữ liệu',
 'Sơ đồ 05 tách ứng dụng web, API và cơ sở dữ liệu. Sơ đồ 06 còn mô tả triển khai, Supabase và CI. Đã kiểm các biên giao tiếp trên máy cục bộ. Chưa xác nhận hạ tầng vận hành hay xuất xứ do AI sinh của từng đoạn mã. Hướng dẫn chuyên biệt cho phần này là NOT PROVIDED.',
 table(['Lớp hoặc đường đi','Vị trí đã đọc','Kết quả đối chiếu'],[
 ['Trình duyệt',co('post-requests.js','frontend/js/pages/post-requests.js',68)+' và '+co('handover.js','frontend/js/pages/handover.js',181),'Thao tác duyệt và hoàn tất qua mô-đun API. Tình trạng nút sau khi đổi người chỉ là chỉ báo. Quyết định cuối cùng ở máy chủ.'],
 ['Biên HTTP',ap('main','main',50)+' và '+ap('phụ thuộc','auth/dependencies',18),'Đếm chín router, 44 thao tác nghiệp vụ và một health. Kiểu dữ liệu đầu vào ở schemas. FastAPI cấp người dùng và kết nối cho lời gọi.'],
 ['Nghiệp vụ',ap('duyệt','receive_requests/service',123)+' và '+ap('bàn giao','handovers/service',124),'Tám mô-đun service. Kiểm quyền, trạng thái và giao dịch nằm tại đây. Một số đường đi đơn giản như categories không cần service riêng.'],
 ['Dữ liệu',ap('truy vấn yêu cầu','receive_requests/repository',27)+' và '+ap('khóa bàn giao','handovers/repository',29),'Tám mô-đun repository. Truy vấn lấy danh sách đang chờ tại handovers/service.py dòng 133 đi thẳng qua conn.execute. Có thể chuyển truy vấn này về repository trong cùng giao dịch để thống nhất nơi bảo trì SQL.'],
 ['Thông báo',ap('dịch vụ thông báo','notifications/service',43)+' và '+co('chuông','frontend/js/components/header.js',118),'API hỗ trợ trạng thái đọc, trang và tổng. Giao diện bỏ thông tin phân trang. D09 tách hành vi API khỏi D10–D12 ở trình duyệt.']]),
 'Điểm cần bảo trì ở dòng 133 được ghi nhận qua đọc mã. Không có bằng chứng truy vấn ấy gây sai dữ liệu ở D01–D07. Không cộng nó vào chỉ tiêu sửa lỗi.',
 '## DR03 · Logic, quyền và cập nhật đồng thời',
 'Dữ liệu đều do trình chạy tạo trong cơ sở thử. A đăng sách, B và C xin nhận. D và E tạo một tập bài riêng để kiểm chuông. Mỗi lần dựng lại sinh ID mới. So kết quả theo quan hệ giữa ID và trạng thái, không đòi hai CSDL cấp cùng số.',
 table(['Ca','Kỳ vọng và phạm vi','Quan sát trên hai bản'],[
 ['D01','Chủ bài chọn B khi có hai yêu cầu chờ.','B accepted, bài reserved và bàn giao pending. C vẫn pending. Chưa được từ chối C ở bước này.'],
 ['D02, D03','B không có quyền hoàn tất. A được sửa lịch. Hai bên đọc cùng nội dung.','B nhận 403 khi tự chốt và 409 khi rút yêu cầu đã duyệt. Đặt lại cùng lịch không tăng số thông báo. Hiển thị 06:30 ngày 12/01/2027, Cổng A.'],
 ['D04, D05','A hoàn tất, B kiểm kết quả, C không nhận đồ.','Bàn giao completed, bài given. C rejected có lý do. Lịch sử A/B/C tương ứng 1/1/0. Số chờ đánh giá 0 → 1 → 0.'],
 ['D06','Hai lệnh chấp nhận đồng thời chỉ được một kết quả 200.','Một 200 và một 409. Người đã chọn hủy bàn giao, bài về available. Có thể chọn người kia.'],
 ['D07','Rút yêu cầu và duyệt cùng lúc. Chỉ một lệnh thắng.','Bản gốc trả 409/200, accepted và reserved. Bản sửa trả 200/409, cancelled và available. Thứ tự thắng khác nhau nhưng hai liên kết đều nhất quán.'],
 ['D08','Phiên hết hạn khi cập nhật chuông.','Giả lập một phản hồi 401. Trả về đăng nhập kèm expired=1 và đích Bài đăng của tôi.'],
 ['D09–D14','13 thông báo, một đã đọc. Kiểm phân trang, lọc và ghi trạng thái.','D09, D13 và D14 đạt cả hai. D10, D11, D12 chuyển từ FAIL sang PASS. Xem phân tích lỗi và bản vá bên dưới.']]),
 'Khi duyệt, accept_request mở giao dịch, kiểm chủ bài, yêu cầu pending và bài available còn hiển thị. Nó đổi yêu cầu, giữ bài, tạo bàn giao và gửi thông báo trong cùng giao dịch. Xung đột duy nhất được quy về 409. Khi hoàn tất, _lock_for_finish khóa bài trước rồi khóa bàn giao. _can_finish kiểm cùng lúc pending, reserved và accepted. complete_handover kiểm chủ bài, đánh dấu hoàn tất rồi từ chối các yêu cầu còn chờ. D06 và D07 là hai phép thử tranh chấp cụ thể. Chúng không chứng minh mọi thứ tự thực thi đều an toàn.',
 '## DR04 · UML, ERD và cấu trúc thật',
 table(['Thiết kế','Đối chiếu','Đánh giá'],[
 [co('01 · Use case','docs/UML_diagrams/01-use-case-diagram.drawio'),'Chủ, người xin và người ngoài. Đối chiếu service và HO-11.','D02 xác nhận chính chủ mới chốt được. Người nhận xem hoặc hủy theo trạng thái.'],
 [co('02 · Activity','docs/UML_diagrams/02-activity-diagram.drawio'),'Nút v_20 giữ bài. v_27 chỉ từ chối các yêu cầu còn chờ khi hoàn thành. v_28 có nhánh hủy.','Khớp D01, D05, D06. Không được gộp bước duyệt với hoàn tất.'],
 [co('04A · Sequence','docs/UML_diagrams/images/04A-sequence-diagram.png'),'Các bước 14–17 tạo bàn giao và thông báo. Bước 34–35 chốt bài và gửi thông báo.','Khớp hai giao dịch ở service. D01–D05 kiểm được kết quả quan sát. Không đo thứ tự mọi truy vấn riêng lẻ.'],
 [co('03 · Class','docs/UML_diagrams/03-class-diagram.drawio')+' và '+co('05 · Component','docs/UML_diagrams/05-component-diagram.drawio'),'Đếm tám service và chín router. Có bảy bảng quan hệ.','Mã có các hàm theo mô-đun. Không thể hiểu mỗi khối trong hình là một lớp ORM.'],
 [co('06 · Deployment','docs/UML_diagrams/06-deployment-diagram.drawio'),'Trình duyệt gọi FastAPI rồi tới PostgreSQL.','Đã dựng cục bộ. Không xác nhận được máy chủ công khai.']]),
 'So '+co('ERD 07','docs/database_ERD/07-database-erd.png')+', '+co('schema','database/schema.sql')+', '+co('tệp khởi tạo','database/init.sql')+' và ba tệp sprint2.sql, sprint3.sql, sprint3_reviews.sql với siêu dữ liệu PostgreSQL. Hai CSDL đều có **7 bảng, 70 cột, 56 ràng buộc và 25 chỉ mục**. Đã nạp lược đồ mới từ init.sql. Việc đọc migration chỉ kiểm cấu trúc, chưa diễn tập nâng cấp dữ liệu cũ.',
 table(['Quan hệ','Ràng buộc đọc lại','Căn cứ kiểm'],[
 ['users, categories → posts','Chủ bài và danh mục được tham chiếu bởi bài. Các bảng có khóa chính id.','DB-03 và nghiệp vụ tạo bài D01.'],
 ['posts, users → receive_requests','Khóa ngoại post_id, requester_id. Chỉ mục uq_requests_active_per_requester và uq_requests_one_accepted_per_post.','DB-04, DB-05, D06. Phòng tranh chấp ở dữ liệu ngay cả khi giao diện bấm gần đồng thời.'],
 ['receive_requests → handovers','Khóa ngoại cặp request_id, post_id tới id, post_id. request_id duy nhất. Có uq_handovers_active_per_post.','Buộc bàn giao đi cùng bài đã xin. chk_handovers_completed_at yêu cầu completed khớp completed_at. D01, D05 và DB-06.'],
 ['handovers → reviews','Duy nhất theo handover_id, reviewer_id.','D04 và DB-07 đối chiếu đánh giá sau bàn giao.'],
 ['users → notifications','Khóa ngoại người nhận. chk_notifications_read_at giữ is_read nhất quán với read_at.','D09 đánh dấu hai lần không đổi mốc đã đọc. D12 cho thấy giao diện có thể chuyển dù dữ liệu chưa đổi.']]),
 '## DR05 · Kế hoạch, ca nhóm và kết quả thực chạy',
 'Báo cáo nhóm vòng cuối tổng hợp 310 ca gồm 155 hệ thống, 87 pytest, 20 hợp đồng frontend và 48 UI. Mỗi bản đã chạy lại 262 ca tự động. Không cộng 48 UI vào số chạy lại. Mẫu giao diện dùng Playwright riêng. Không cộng 8 phép kiểm CSDL bên trong 155 ca lần nữa. Mốc ver2 vẫn khai 150 ca hệ thống, 47 UI và 106 tích hợp. Phụ lục giữ số nhóm khai cạnh số đếm được.',
 'Đã ghép ID của 155 ca giữa đặc tả, báo cáo và hai lượt chạy. Bảng dưới chọn 11 ca. Thời gian là của lượt chạy cục bộ, không dùng để xếp hạng hiệu năng.',systemrows(),
 'Các phép kiểm API xác nhận lọc và đánh dấu riêng lẻ. Chúng không chứng minh có thể sang trang hai trên chuông hay xử lý thất bại khi bấm. Cần thêm bài kiểm tra qua trình duyệt có ít nhất 13 mục và một phản hồi ghi lỗi trước khi kết luận US11.4 và US11.6 đạt. Đối chiếu '+evidence('B-SUITES.txt','F-SUITES.txt','D-BASE.md','D-FIX.md')+'.',
 '### Kiểm lại lỗi đã ghi nhận',
 table(['Bug đã đóng theo nhóm','Mốc sửa trên Git','Kiểm trên bản chạy và bản sửa'],[
 ['BUG-01 · số chờ đánh giá',dc(rev('D','a93b0ed')),'D04 đạt. Sau hoàn tất rồi gửi đánh giá, số đổi 0 → 1 → 0 mà không phải tải lại.'],
 ['BUG-02 · giờ hẹn lệch 7 tiếng',dc(rev('D','3b33a17')),'D03 đạt với giờ Việt Nam và thông báo 06:30 ở cả hai. Kiểm thêm NOTI-15 ở bộ hệ thống.'],
 ['BUG-03 · mất đường trở lại',dc(rev('D','405671e')),'D08 đạt với 401 mô phỏng tại yêu cầu số chưa đọc. Không suy ra mọi nguyên nhân hết phiên đều đã thử.']]),
 'Ba mục này có căn cứ nhóm biết lỗi trong Bug Report và PR #18. Không tái hiện trong mẫu nên không tính vào hai lỗi sửa thử. Chưa có cơ sở gán các mục cho bản V1 đã nộp.']
 return x
if __name__=='__main__':fileout('D',dbody)
