from report_common import *
CI=json.loads(rd('sources/CI.json'))
pr13=rev('U','12d9233')
urcases=case['U']
def upath(name,p,line=''):return cit('U',name,p,line)
def proof(*codes):
 r=[]
 for c in codes:
  opts=sorted(n for n in files if n.startswith(c+'-') and n.endswith('.png'))
  if opts:r.append(link(c,ev(opts[-1])))
  else:r.append(c)
 return ' · '.join(r)
def ul(i):return list(items('U'))[i-1]['id']
matrix=[
('03.01.01','Tạo ở quầy, không nhập phí. Sinh mã, tính đúng và lưu kèm log.','U01 có mã TRK, phí 20.000 đ, một log. U05 và U47 tính thiếu 5.000 đ. U15 và U46 vượt trần. Kiểm được trạng thái lưu thành công, chưa tạo lỗi giữa giao dịch để đo rollback.','FAIL','U01 U05 U15 U46 U47'),
('03.01.02','Từ chối cân ngoài khoảng, COD âm hoặc quá mức, số điện thoại sai và ghi chú không hợp lệ.','Chặn 0 g, COD 50.000.001 đ, số sai và ghi chú có thẻ. Chấp nhận giá trị cân bị thay và COD mất dấu âm.','FAIL','U07 U08 U09 U10 U11 U12 U44 U45'),
('03.01.03','Khách và người giao không tạo được đơn.','Mở trang tạo đơn dẫn khách về đăng nhập và người giao về danh sách giao. Đánh giá ở mức giao diện.','PASS','U19 U20'),
('03.02.01','Nhân sự cùng trạm lọc được đơn, mở chi tiết và đọc đúng lịch sử.','Tìm thấy đơn khi nhập kho. Sau giao, danh sách và chi tiết cùng trạng thái với ba log. Tìm theo số người nhận thử trả 15/15 khớp nguồn dữ liệu.','PASS','U16 U28 U50'),
('03.02.02','Giới hạn danh sách cho người giao được phân công.','U06 đang giao chỉ xuất hiện ở người giao 01. U01 cũng vắng ở người giao 02. Chỉ thử nhánh hai người giao, chưa kiểm mọi cặp trạm.','PASS','U20 U51'),
('04.01.01','Đơn chưa kết thúc có mã đúng chuyển sang AT_HUB và thêm log.','Đơn CREATED ở U40 nhận đúng trạm. Đơn quầy đã ở AT_HUB bị từ chối. Phạm vi AC và slide 17 cần thu hẹp.','FAIL','U40 U41 U49'),
('04.01.02','Chặn người giao, mã lạ và đơn kết thúc.','Mã lạ và đơn DELIVERED bị từ chối. Người giao được đưa lại danh sách giao.','PASS','U21 U29 U42'),
('04.02.01','Nhân viên hoặc quản lý chọn người giao hoạt động cùng trạm, xuất lô và ghi log.','Nhân viên không chọn được ai trong hai người hợp lệ. Quản lý gán thành công ba đơn, mỗi đơn thêm một log OUT_FOR_DELIVERY.','FAIL','U17 U18 U43'),
('04.03.01','Người giao đúng đơn, đủ COD và POD, lưu GPS và trạng thái giao.','U01 và U06 chuyển DELIVERED. Kiểm lại log thứ ba, GPS và đường dẫn POD mẫu.','PASS','U24 U28 U52'),
('04.03.02','Chặn người khác, tiền sai hoặc địa chỉ ảnh không được phép.','Người khác không thấy đơn. Thu 239.999 đ hoặc dùng URL ngoài danh sách đều không hoàn tất.','PASS','U20 U22 U23'),
('05.02.01','Lập phiên chờ đúng đơn, chi tiết và tổng.','U01 tạo một chi tiết 240.000 đ. U06 tạo phiên 10.000 đ và cho nộp lại sau từ chối.','PASS','U33 U53 U55'),
('05.02.02','Quản lý cùng trạm xác nhận hoặc từ chối và lưu người duyệt.','U01 được xác nhận. U06 qua hai phiên, phiên đầu REJECTED, phiên mới CONFIRMED. Cả hai lưu đúng quản lý.','PASS','U35 U54 U56'),
('05.02.03','Không ghi phiên mới khi đơn đã có phiên chờ hoặc đã xác nhận.','Cả hai lần thử lại U01 chỉ còn một dòng chi tiết. Danh sách chọn sai ở U57 là sai lệch giao diện riêng.','PASS','U34 U36'),
('06.01.01','Tra mã có thật, thấy đúng tiến độ cùng lịch sử, che tên và số.','Tên và số được che. Tìm được mã đã chuẩn hóa và ba mốc, nhưng nhãn mới nhất chỉ vào mốc cũ ở cả đơn đang giao và đã giao.','FAIL','U25 U30 U31 U32'),
('06.01.02','Báo khi mã không tồn tại hoặc sai định dạng.','Mã không tồn tại và chuỗi 12 đều cho thông báo kiểm lại mã.','PASS','U26 U27')]
def ac_table():
 source='\n'.join(rd(x) for x in P('run15/docs/specs').glob('F0*.md'))
 chosen={a[:5] for a,*other in matrix}
 truth={code for code in re.findall(r'\*\*AC-(\d+\.\d+\.\d+):',source) if code[:5] in chosen}
 assert {m[0] for m in matrix}==truth and len(matrix)==15
 success={us for us in chosen if all(m[3]=='PASS' for m in matrix if m[0].startswith(us+'.'))}
 assert success=={'03.02','04.03','05.02'} and sum(m[3]=='PASS' for m in matrix)==10
 return table(['AC','Kỳ vọng theo đặc tả','Quan sát','Kết quả','Ca đối chiếu'],[['AC-'+a,e,o,s,proof(*ids.split())] for a,e,o,s,ids in matrix])
def ustart(public):
 assert len(urcases)==57 and Counter(x['result'] for j,x in urcases.items() if j!='U38')=={'PASS':41,'FAIL':15}
 assert set(ID['U'])=={j for j,x in urcases.items() if x['result']=='FAIL' and j!='U38'}
 x=header('U',public)
 x+=['## Kết luận nghiệm thu trên bản khảo sát','**Chưa đề nghị nghiệm thu trọn luồng tại quầy.** Quản lý đã điều phối được ba đơn, còn nhân viên trạm không chọn được người giao. Bốn sai lệch khi nhập đơn ảnh hưởng trực tiếp đến cước hoặc khoản thu hộ. Cần ưu tiên sửa bước tính và xác nhận tiền, sau đó kiểm lại phân quyền điều phối, lịch sử tra cứu và hướng dẫn nhập kho.',
 table(['Phạm vi','Kết quả','Căn cứ'],[
 ['Nghiệm thu','3/7 US đạt trong phạm vi mẫu, 10/15 AC đạt','Bốn phân hệ F03–F06. Có năm AC không đạt.'],
 ['Thử độc lập','57 lượt, loại U38. Còn 41 PASS và 15 FAIL trên 56 phép đo hợp lệ.',evidence('U-CASES.md','U-SUPP.md','U-HTTP.txt')],
 ['Kiểm thử của nhóm','144/144 ca nội bộ và 15/15 ca E2E chạy lại đạt.',evidence('U-SUITES.txt')],
 ['Sai lệch','8 Finding ID trên snapshot, 3 thay đổi lịch sử được kiểm lại.','Chưa thể xác nhận số lỗi mới của V2 hay lỗi tồn đọng từ V1.']])]
 x+=context('U',public)
 x+=['Đã chạy mã trên nhánh main tại '+commit('U',u)+' ngày 15/12/2026 lúc 00:08:33. Bản cuối Sprint 3 trong PR #13 có commit '+commit('U',pr13)+'. '+link('CI #58',CI['html_url'])+' thành công ở '+commit('U',CI['head_sha'])+'. So hai cây mã cuối chỉ thấy tài liệu Product Vision được bổ sung. CI không thay thế 15 ca E2E chạy cục bộ. Đầu mối Render phản hồi, chưa có thông tin định danh bản triển khai nên không tạo đơn trên website đó.',
 'Nguồn chính gồm '+', '.join([upath('Product Vision 1.0','docs/product-vision.md'),cit('U','đặc tả F01–F07','docs/specs',tree=True),upath('ma trận truy vết','docs/specs/traceability-matrix.md'),upath('use case','docs/system/use_cases.md'),upath('prototype','docs/prototype-wireframe.html'),upath('thiết kế dữ liệu','docs/system/database_design.md'),upath('slide Sprint 3','docs/presentation/Sprint3_Final_DeliveryHub_Report.pptx')])+'. Đã kiểm tra thêm slide Sprint 2, sơ đồ hoạt động N8 và O8 cho UC09, 10, 15, 16, 17, 18, 22, 23, sơ đồ lớp N9, video N51 và báo cáo CI. O9 trùng sơ đồ hoạt động N8. Không dùng O9 làm bằng chứng lớp.',
 'Checklist 172880_SE_15_Checklist.xlsx có ba tab. Dùng Checklist cho phép đếm, Commits & PRs và Thành viên & Đóng góp cho dấu vết. N2 dẫn đến đặc tả theo tính năng. N3 bị SharePoint từ chối nên chưa thể so mức ưu tiên, lịch Sprint và trạng thái từng PBI từ bảng đó. N22 dẫn CI, chưa tìm thấy danh sách Bug ID riêng.']
 x+=['## UR01 · Từ nhu cầu đến tiêu chí','Product Vision yêu cầu truy vết từng lần bàn giao, phân công theo trạm, thu đúng COD và cho khách xem hành trình an toàn. Đếm trong bảy tệp được 26 US, 58 AC, 58 TC. Chọn bảy US để theo cùng bưu kiện từ quầy đến đối soát và tra cứu.',
 table(['Phân hệ','US đã chọn','Giá trị cần kiểm','Điểm cần làm rõ'],[
 [upath('F03 · Quầy','docs/specs/F03-order-management.md'),'US-03.01, US-03.02','Định phí, phát hành đúng và tra lại đơn trong đúng phạm vi.','BR-03.01.04 quy định làm tròn số bậc. Cần nêu rõ thứ tự làm tròn khối lượng và kiểm trần sau khi tự tính.'],
 [upath('F04 · Điều phối','docs/specs/F04-shipment-operations.md'),'US-04.01, US-04.02, US-04.03','Nhập trạm, gán đúng người và ghi bằng chứng giao.','BR-03.01.05 đặt sẵn AT_HUB khi có trạm. AC-04.01.01 chỉ yêu cầu chưa kết thúc, còn slide 17 lại yêu cầu quét ngay sau tạo.'],
 [upath('F05 · COD','docs/specs/F05-cod-and-reporting.md'),'US-05.02','Giữ chi tiết thu, từ chối và lập lại đúng phiên.','Phân biệt chặn ghi trùng với lọc trước khi chọn. Slide 8 yêu cầu loại đơn đã thu, đồng thời cho nộp lại sau từ chối.'],
 [upath('F06 · Khách','docs/specs/F06-public-tracking.md'),'US-06.01','Hiển thị tiến độ và che thông tin người nhận.','BR-06.01.03 cần chỉ rõ chiều hiển thị và nhãn dành cho mốc thời gian lớn nhất.']])]
 return x

def ubody(public):
 x=ustart(public)
 x+=['## UR02 · Nghiệm thu từng AC','Một US đạt khi mọi AC đã chọn đều đạt trong các nhánh đã đo. US-03.02, US-04.03 và US-05.02 đạt trong mẫu. US-03.01, US-04.01, US-04.02 và US-06.01 còn ít nhất một AC trượt. Việc nhóm ghi đủ 26/26 US ở dòng 4 chỉ xác nhận số đặc tả. Kết quả này không đủ để suy ra tỷ lệ nghiệm thu cho cả 26 US.',
 'Các liên kết ở mã ca mở ảnh. Chi tiết vai, điều kiện, dữ liệu, giờ kiểm, bước và kết quả từng ca có tại '+evidence('U-CASES.md','U-SUPP.md')+'. Ca thiếu ảnh được kiểm qua nhật ký hoặc kết quả đối chiếu dữ liệu.',ac_table(),
 '## UR03 · Giao diện, vai và chuyển trạng thái',
 table(['Màn hình trong prototype','Đối chiếu khi thao tác','Kết luận và chứng cứ'],[
 ['01 · Danh sách','Nhập số thử ở ô tìm kiếm, kiểm 15 dòng, mở chi tiết trước và sau giao.','Bảng và chi tiết cùng mã, đúng ba mốc ở đơn U01. '+proof('U16','U28','U50')],
 ['02 · Tạo tại quầy','Đối chiếu vùng người nhận, kích thước, COD, cước và phiếu phát hành.','Có đủ thao tác. Cân và COD có thể bị đổi trước khi phát hành. '+proof('U01','U08','U09')],
 ['03 · Quét nhập','Thử mã lạ, đơn mới, đơn đã nhập và đơn đã giao bằng Enter.','Có phản hồi theo trạng thái. Bước sau tạo khác demo. '+proof('U21','U29','U40','U49')],
 ['04 · Tra cứu','Nhập mã từ phiên khách, đổi chữ hoa thường, so tên che và lịch sử.','Có che thông tin. Nhãn mới nhất sai khi có nhiều mốc. '+proof('U25','U30','U31','U32')]]),
 'Bốn màn hình có đối ứng với prototype. Các khác biệt về chữ hoặc bố cục đơn lẻ không được tính là lỗi. UC15 kiểm tra đơn chưa kết thúc nhưng chưa tách trường hợp đã ở kho. UC16 cho nhân viên trạm và quản lý chọn người giao. U17/U43 làm gián đoạn thao tác của nhân viên dù U18 chứng minh có người giao hợp lệ. UC22 tách kiểm tra trùng lúc ghi, UC23 yêu cầu lịch sử và dữ liệu đã che.',
 table(['Điểm bắt đầu','Vai và hành động','Kết quả kiểm'],[
 ['Phiếu mới có trạm','Nhân viên phát hành','AT_HUB ngay, thêm log đầu. U01'],
 ['CREATED','Nhân viên nhập kho','AT_HUB, cập nhật trạm và thêm một log. U40'],
 ['AT_HUB','Nhân viên quét lại hoặc điều phối','Quét bị từ chối. Danh sách người giao trống ở vai nhân viên. U49, U17, U43'],
 ['AT_HUB','Quản lý gán lô','OUT_FOR_DELIVERY, ba đơn cùng người nhận giao. U18'],
 ['OUT_FOR_DELIVERY','Người giao nhập sai rồi sửa COD, POD','Giữ trạng thái khi sai. DELIVERED khi đúng. U22–U24'],
 ['DELIVERED','Nhân viên thử quét, khách tra cứu, người giao nộp COD','Không nhập lại kho. Xem được lịch sử. Phiên tiền có trạng thái riêng. U25, U29, U33'],
 ['PENDING','Quản lý duyệt hoặc từ chối','CONFIRMED hoặc REJECTED. Chỉ trường hợp bị từ chối mới nộp lại thành công. U34–U36, U54–U56']]),
 '## UR04 · Kiểm thử độc lập',
 'Đã đọc các test trong đặc tả, bộ tự động và dữ liệu mẫu trước khi mở rộng. 57/58 TC dẫn AC, còn TC-07.04.03 dẫn BR. Có 159 lời gọi kiểm thử tự động và năm tệp dữ liệu giả. Bộ này không kiểm đủ sự khác nhau giữa ô đang nhập và số được lưu, hoặc nhãn hiển thị sau khi đảo thứ tự lịch sử.',
 'Dùng PostgreSQL 16.16 riêng. Chạy cài đặt qua npm ci, sinh Prisma Client, chuẩn bị schema và dữ liệu mẫu, sau đó chạy npm run test và npm run test:e2e trên dữ liệu thử. Next.js chạy cục bộ qua webpack. Trình duyệt tự động tách phiên từng vai. Chỉ đọc CSDL để so mã đơn, log, trạm, tiền và chi tiết phiên. Ảnh POD là URL mẫu, GPS là giá trị giả lập. Không gửi đơn hoặc thu tiền trên hệ thống công khai.',
 table(['Ca bổ sung','Thiết kế và dữ liệu','Kết quả nổi bật'],[
 ['U01–U06, U13–U15','Cân 1, 999, 1.000, 1.001, 1.501, 50.000 g. So cước thực và quy đổi.','U06 đúng 1.000 g quy đổi. U05 vượt 0,4 g không tăng bậc. U15 vượt trần cước.'],
 ['U07–U12, U44–U47','Giá trị 0, quá giới hạn, dấu âm, số điện thoại và ghi chú sai. Đổi cách nhập và kích thước.','Chặn nhiều giá trị sai, nhưng đổi cân hoặc mất dấu. Tái hiện cả bốn sai lệch tính tiền và dữ liệu.'],
 ['U16–U29, U40–U43, U49–U52','So hai vai, ba đơn, hai người giao, trạng thái trước và sau, tìm theo khách.','Phân công được qua quản lý. U49 xác nhận thông báo lỗi sau khi chờ xử lý xong.'],
 ['U30–U36, U53–U57','So một đến ba sự kiện, giao/thu, nộp lại khi bị từ chối và sau khi đã duyệt.','Nhãn tiến độ sai, danh sách thu còn đơn đã đối soát. Không có phiên trùng được ghi.'],
 ['U37–U39, U48','Thử lại ba thay đổi lịch sử và sửa điều kiện kiểm cho U38.','U38 giữ ở log thô. U48 xác minh phiên còn hiệu lực.']]),
 'U01–U50 có 35 PASS và 15 FAIL thô. U38 đòi trang chủ phải có cùng menu với màn hình nội bộ. Điều kiện đó không phản ánh mục tiêu giữ phiên, nên loại khỏi phép tính và dùng U48. U51–U57 thêm 6 PASS, 1 FAIL. Sau loại trừ còn 41 PASS, 15 FAIL. Nhiều ca kiểm cùng nguyên nhân dùng chung một ID. Bốn ảnh U44–U47 có thông tin liên hệ thử được giữ riêng. Dữ liệu đã lọc nằm trong U-CASES.',
 '## UR05 · Vòng đời một đơn từ phát hành đến thu tiền',
 '1. U01 tạo **TRK-20261227-ELIUIU**, 1.000 g, 20 × 15 × 5 cm, khối lượng quy đổi 300 g, phí 20.000 đ và COD 240.000 đ. Đơn ở AT_HUB và có một log.\n2. Nhân viên bị chặn ở U17. Để kiểm phần sau, quản lý gán U01, U02 và U06 tại U18. Mỗi đơn chuyển OUT_FOR_DELIVERY và tăng một log. Vì phải đổi vai, kịch bản nhân viên tự điều phối không đạt trọn vẹn.\n3. U22 và U23 từ chối sai tiền hoặc sai miền ảnh. U24 dùng đúng 240.000 đ, đường dẫn POD mẫu và GPS giả lập. U28 xác nhận DELIVERED ở danh sách, chi tiết và log. U25 tra được mã nhưng U30 chỉ sai sự kiện mới nhất.\n4. U33 tạo **COD-20261226-4W9C**. U35 lưu người duyệt và CONFIRMED đúng 240.000 đ. Giữ nguyên mã do ứng dụng sinh. U34 và U36 xác nhận không tạo chi tiết trùng trước hoặc sau duyệt.\n5. Dùng U06 làm đối chứng. U54 từ chối **COD-20261227-42ZS**. U55 lập phiên mới và U56 duyệt **COD-20261227-6N3J** đúng 10.000 đ. U57 thấy cả hai đơn đã duyệt được cộng vào số cần nộp trên màn hình.',
 'Đối chiếu video N51 dài 657,175 giây qua 12 khung mẫu. Thấy màn hình tạo đơn ở khoảng 77,8 giây, bảng đơn ở 132,5 giây, giao diện hẹp của người giao ở 242,1 và 296,8 giây, tra cứu ở 570,6 giây và danh sách COD ở 625,4 giây. Khung hình không chứng minh các màn thuộc cùng mã đơn, vai hay bản triển khai. Slide 17 bước 3 và slide 8 bước 1 là hai điểm cần chỉnh theo U49 và U57.',
 '## UR06 · Kiểm lại lịch sử và xác minh phát hiện',
 'Các commit sau mô tả điều tác giả đã sửa. Dùng SHA làm tham chiếu lịch sử do chưa có Bug ID chính thức từ V1. Không tính ba mục này vào tám phát hiện.',
 table(['Tham chiếu thay đổi','Nội dung kiểm lại','Kết quả trên bản khảo sát'],[
 [commit('U',rev('U','60934bb')),'Số 0 dẫn khi nhập số tại quầy.','U37 gõ 00012500, kết quả 12.500. PASS.'],
 [commit('U',rev('U','ad74a54')),'Giữ phiên khi đi qua trang tra cứu và trang chủ.','U38 không dùng làm bằng chứng mất phiên. U48 vào lại bàn làm việc đúng vai. PASS cho giữ phiên.'],
 [commit('U',rev('U','b9b6ab0')),'Bỏ nút đăng nhập nhanh bằng tài khoản mẫu.','U39 đếm được 0 nút nạp nhanh. PASS.']]),
 'Chưa xác định được lỗi nào thuộc Bug Report V1 hay hồi quy từ V1. Có tám sai lệch tái hiện hoặc có đối chứng trực tiếp ở bản khảo sát. Trong đó mục 07 liên quan hướng dẫn thao tác và mục 08 liên quan khả năng chọn nhầm. Không dùng hai mục này để khẳng định hệ thống ghi log hay thu tiền trùng.',
 table(['ID','Ca','Đối chiếu mã nguồn'],[[i['id'],', '.join(i['cases']),upath(t,p,line)] for i,(t,p,line) in zip(items('U'),[
 ('Quy đổi','src/domain/value-objects/package-dimensions.vo.ts',90),('Giới hạn cân','src/presentation/components/ui/kiot-numeric-input.tsx',99),('Định dạng tiền','src/presentation/components/ui/kiot-numeric-input.tsx',81),('Tính phí','src/application/use-cases/orders/create-order.use-case.ts',123),('Vai xem danh sách','src/presentation/actions/staff.actions.ts',35),('Nhãn thời gian','src/presentation/components/orders/order-timeline.tsx',95),('Chuyển trạng thái','src/domain/constants/order-status.constant.ts',44),('Chọn đơn COD','src/app/shipper/cod-settlement/page.tsx',35)])]),finding_report('U')]
 if not public:x+=['Bản dự thảo thông báo ở WORKSPACE/AUDIT/UR_DRAFT_NOT_SENT.md. Chưa liên hệ nhóm.']
 x+=foot('U',public)+[appendix('U',public)]
 return x
if __name__=='__main__':fileout('U',ubody)
