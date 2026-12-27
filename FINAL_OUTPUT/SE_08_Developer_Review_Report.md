# Developer Review · SE_08 · Cho & Nhận

**Trần Thái Minh · MSSV 202416568 · SE_02 · UR SE_15 · DR SE_08**  
IT3180 · Lớp 172880 · 27/12/2026 · giờ Việt Nam (UTC+7)

Các phép đo dưới đây do tác nhân hỗ trợ thực hiện trong môi trường thử cô lập. Sinh viên cần tự tái hiện, giải thích kết quả và tự nộp RR. Chưa có xác nhận sinh viên đã kiểm trực tiếp.

## Kết luận bảo trì

**Có thể hoàn tất luồng trao tặng trên mã khảo sát.** Chỉ chủ bài được xác nhận hoàn thành. Người nhận kiểm tra lịch hẹn, kết quả và lịch sử từ tài khoản của mình. Chuông thông báo có hai lỗi logic cục bộ. Bản vá cho phép xem đủ danh sách và giữ người dùng ở lại khi ghi trạng thái đọc thất bại.

| Phép kiểm | Bản gốc | Bản sửa cục bộ | Chứng cứ |
| --- | --- | --- | --- |
| Bộ tự động của nhóm | 262/262 | 262/262 | [B-SUITES](https://drive.google.com/file/d/1O5zdNmey27yVGCr-B9riUxrlH893hF8x/view) · [F-SUITES](https://drive.google.com/file/d/1LP7IA-ukYVQO0Jaf6eWSFwNlqmqeAjjx/view) |
| Cùng 14 ca độc lập | 11 PASS, 3 FAIL | 14 PASS | [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) · [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) |
| Hồi quy D15–D18 | Không chạy | 4/4 | [F-EXTRA](https://drive.google.com/file/d/1HmOjI2ir6YezK_Y4OU9GL_zPhQUwHoMB/view) |
| Sửa đổi | 2 nguyên nhân L2 | 1 tệp, thêm 75 dòng, bỏ 18 dòng | [D-PATCH-notifications](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view) |

Ba lượt trượt tạo hai ID. D10 và D11 cùng thiếu điều khiển danh sách, D12 là lỗi xử lý kết quả ghi. Các con số trên chưa xác nhận đạt điều kiện sửa trên V2 chính thức.

## Phạm vi và nguồn kiểm tra

Phân công ở dòng 15 bảng lớp khớp Định danh!A13 của [mẫu RR](https://docs.google.com/spreadsheets/d/1dColpzZAImzJr6DfYBqeHf_qmDTK0fMxehGuweaL5bc/edit). Căn cứ đánh giá gồm Context v4, REVIEW_TTM_v4, [hướng dẫn giảng viên](https://docs.google.com/document/d/1Th31pCUD_C3ojJhbYKCHD8w8RVzZA4KC/edit) và các ô hướng dẫn trong mẫu. Liên kết đích Nhóm 2 chỉ dùng để đồng bộ khi có quyền ghi.

Cột J18 của bảng liên kết lớp để trống. Đã kiểm thư mục nhóm, các tab checklist, nhánh, tag, release, lịch sử và tài liệu triển khai. Kiểm lại ngày 27/12 lúc 11:58 cho thấy SHA ở đầu nhánh chính không đổi, không có tag. Nội dung ba tệp checklist và hướng dẫn lớp có cùng SHA-256 với lần tải đầu.

**V1 — NOT PROVIDED. V2 — AMBIGUOUS.** Chưa có căn cứ ghép bản bàn giao với commit ở từng mốc. Các trạng thái PASS và FAIL chỉ áp dụng cho mã đã chạy. Việc gắn nhãn V2_CURRENT, V2_REGRESSION, PRE_EXISTING_ORIGIN_UNKNOWN và các nhãn V1 còn chờ xác nhận. Các phép kiểm lịch sử được tách khỏi số lỗi mới có thể tính điểm.

| Mốc | Tham chiếu | Căn cứ sử dụng |
| --- | --- | --- |
| Mã chạy | [2f6260ba6b6f9f1749ac702234a8c35f2227d2f0](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0) | 14/12/2026 lúc 21:09:15. Merge PR #19, chứa các thay đổi đóng lỗi và tài liệu thiết kế ở PR #18, #20. Giữ riêng bản gốc. |
| Sửa giới hạn 12 | [4bf6b48350af5ce057b59f1a189dbf1a50032d0a](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/4bf6b48350af5ce057b59f1a189dbf1a50032d0a) | 26/12 lúc 17:46:11. Nội dung thêm tải trang tiếp, vẫn bỏ qua lỗi khi ghi trạng thái đọc. Có bằng chứng nhóm biết giới hạn 12. |
| Đầu nhánh main | [bb662d04e9b9673e8765afcc195c103a25efaf49](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/bb662d04e9b9673e8765afcc195c103a25efaf49) | 26/12 lúc 20:50:40. Hoàn tác thay đổi trên. Cùng cây Git với mã đã kiểm, kể cả header.js. |
| Bản sửa thử | 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8 | 27/12 lúc 04:29:37. Cha là mã chạy. Nhánh review/202416568-notifications chỉ ở máy cục bộ. |

Cùng mã cây **4839d8f855401c9c89416670c826b624422eb663** cho bản chạy và HEAD. Tính đồng nhất nội dung không xác định được thời điểm nộp. Đã tách bản lưu chỉ đọc, bản chạy và bản thử sửa. Không ghi lên kho nhóm, không push hay mở PR.

Dùng tab ver2 của 172880_SE_08_Checklistv2.xlsx. Giá trị, liên kết và công thức trùng với ver2 trong 172880_SE_08_Checklist.xlsx. So ver1 có thay đổi ở dòng 4, 6, 56 và 57. Dòng Update và liên kết prototype củng cố lựa chọn này. Hai tab lịch sử PR và đóng góp ở tệp nhiều tab vẫn là căn cứ đối chiếu. Tên ver2 là thông tin của checklist.

Đã đọc Product Vision O2, Product Backlog O3, ba Sprint O4, 52 User Story trong O5 và mười hình prototype O6. Đối chiếu với [ma trận](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/traceability-matrix.md), [triển khai](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/deployment-guide.md), [thiết kế dữ liệu](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/database_ERD/data-design.md), [báo cáo mẫu thiết kế](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/design_pattern/README.md), [kế hoạch test](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/README.md), [báo cáo cuối](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/README.md), [bug report](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/01-bug-report.md), [hồi quy](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/05-regression-checklist.md). Có slide PDF 13 trang trong kho và bốn video đã kiểm 12 khung hình mỗi tệp. Chưa đọc được nội dung đằng sau liên kết O54. Không suy SHA từ video.

Đã đối chiếu thêm [bản nhiều tab](https://drive.google.com/file/d/12EKXmbElzCopf43nmz0G3ramEF5gfnNi/view) và [bản ver2 độc lập](https://drive.google.com/file/d/1C1IiGQUlYj78OfUwYOe19hLp__B1nqGP/view). Bản gốc được lưu riêng tại WORKSPACE/sources/original08.zip.

### Đối chiếu với hạn nộp sản phẩm nhóm

Giảng viên thông báo hạn giao sản phẩm nhóm là 23:59 ngày 14/12/2026 trên Teams, kênh General, bài 1796093901396. Ngày 27/12 lúc 12:04–12:06, tác nhân kiểm tra bảng Excel trực tuyến từ bài 1797300370014. Phân công dòng 15 trùng với mẫu RR. Trong trang liên kết GitHub, J18 thuộc cột V2 sau 14.12 vẫn trống.

Commit 2f6260b lúc 21:09:15 là mốc gần hạn nhất trên dòng lịch sử chính. Sau cặp sửa và hoàn tác ngày 26/12, **248/248 đường dẫn** vẫn trùng mốc này về kiểu tệp, chế độ và mã đối tượng Git. So thêm nhánh `deploy` tại `09b7d639eb6e7666070341105ef5beea987dea2c`, cả 211 tệp trong `frontend`, `backend`, `database` và `tests` đều khớp. Bảy khác biệt thuộc cấu hình, công cụ triển khai và slide. Chưa thể xác định cây mã đang phục vụ trên mạng từ phép so này.

Lời nhắc của lớp ngày 21/12 (1797843535839) yêu cầu thêm tab v2 và giải thích thay đổi khi sửa checklist sau khi nộp. Dòng 56 của hai tab ver2 đều nêu sửa Prototype/Wireframe và phần đóng góp trong Sprint Backlog. Dòng 57 chỉ dẫn đến kho. Các dữ kiện này xác nhận cách chọn checklist. Giờ commit không chứng minh ngày đẩy mã hoặc mã được bàn giao.

### Phạm vi xác nhận của CI và CD

Trên GitHub ngày 14/12, [CI #24](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/49305298754) của 2f6260b được tạo lúc 21:09:18 trên main. [CI #25](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/49309606395) của 09b7d63 được tạo lúc 21:30:07 trên deploy. Cả hai chạy đạt hai phần backend và frontend. [CI #27](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/51956941947) của bb662d0 sau hoàn tác ngày 26/12 cũng đạt. Các lần này phân biệt được hai nhánh tại hạn nộp, nhưng chưa xác nhận nhóm đã bàn giao nhánh nào.

Ở [CD #1](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/49309606041) trên deploy (21:30:07–21:32:53 ngày 14/12), bước chạy thử container đạt. GitHub ghi bước kiểm tra website thật là **skipped**. Trong [quy trình triển khai, dòng 118–132](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/09b7d639eb6e7666070341105ef5beea987dea2c/.github/workflows/deploy.yml#L118-L132), bước gọi triển khai có thể thoát thành công khi chưa cấu hình đích, còn bước chờ bản mới có điều kiện chạy riêng. Vì vậy trạng thái thành công của CD chưa chứng minh Render đã nhận hay đang phục vụ 09b7d63. Tài liệu chỉ đưa địa chỉ minh họa. Tất cả phép kiểm trước và sau sửa trong báo cáo đều chạy cục bộ.

## DR01 · Dựng, chạy và đối chứng

Môi trường Windows, Python 3.12.10, pytest 9.2.0, FastAPI 0.162.7, Uvicorn 0.54.0, psycopg 3.3.9, Node.js 26.13.1, npm 11.20.0, PostgreSQL 16.16 và Chrome 159.0.8154.113 ở chế độ không hiển thị. Dùng mã HTML, CSS và ES Modules tĩnh, không có bước đóng gói frontend riêng. Cài Python trong môi trường ảo rồi khởi động ASGI và kiểm các trang bằng HTTP.

| Mục | Thiết lập đã kiểm |
| --- | --- |
| Dữ liệu | Cụm riêng trên cổng 56568. Tạo hai CSDL UTF-8 với ICU vi-VN. Nạp database/init.sql. Bộ kiểm thử hệ thống có schema cách ly. |
| Dịch vụ | API và web gốc ở 46569 và 46570, bản sửa ở 46571 và 46572. Máy chủ tĩnh đổi địa chỉ API trong phản hồi cấu hình. Tệp nguồn trên đĩa giữ nguyên. |
| Kiểm tra chạy | API và trang web của cả hai bản trả HTTP 200. D01–D05 xác nhận tạo bài, yêu cầu, chọn người, đặt lịch, hoàn tất và đối soát lịch sử. |
| Sai khác môi trường | Locale C so tên hàng tiếng Việt sai khi đổi chữ hoa thường. POST-11 trượt, bộ hệ thống đạt 154/155. Lượt pytest đầu còn ba lỗi gồm hai phép kiểm CORS. Lượt kế dùng chuỗi CORS sai JSON, dừng khi đọc cấu hình. |
| Khắc phục | ICU vi-VN cho phép so Áo khoác và ÁO KHOÁC đúng. Truyền danh sách origin dạng JSON hợp lệ theo bộ test cho cổng 5500 trong riêng tiến trình kiểm. Dịch vụ web vẫn dùng cổng đã tách. Hai cảnh báo phụ thuộc của pytest được giữ trong log. |

Lệnh dưới đây tóm tắt lượt thực thi từ WORKSPACE. run08 dùng drvn202416568 và fix08 dùng fixvn202416568. Thông số kết nối được cấp trong tiến trình riêng. Chỉ kiểm khi đã trỏ vào đúng CSDL thử. Không chạy lại thao tác khởi tạo trên dữ liệu có sẵn.

~~~powershell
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
~~~

Trong từng cây mã, bộ lệnh test chạy npm run test:posts tại frontend, python -m pytest -p no:cacheprovider -v --tb=short tại backend và gọi tests/system/run_system_tests.py qua tools/suite.py. Trình bọc chuyển ba tệp đầu ra về AUDIT để bảo toàn bản nộp. Các nhãn log đã tồn tại, khi tái hiện phải dùng nhãn mới. Xem AUDIT/commands.txt, services.txt, health2.log, pytest-resume.log, system-orig.log, pytest-vn.log và các log có hậu tố icu hoặc fixicu. Nhật ký HTTP đã lọc tại [B-HTTP](https://drive.google.com/file/d/1073oGwjDV_MxUP5O3YRarnn4jCgVoUz8/view) · [F-HTTP](https://drive.google.com/file/d/1pyePWsTso4ebohJPm35nQ8Yfhb1f1KhT/view).

## DR02 · Kiến trúc và dòng dữ liệu

Sơ đồ 05 tách ứng dụng web, API và cơ sở dữ liệu. Sơ đồ 06 còn mô tả triển khai, Supabase và CI. Đã kiểm các biên giao tiếp trên máy cục bộ. Chưa xác nhận hạ tầng vận hành hay xuất xứ do AI sinh của từng đoạn mã. Hướng dẫn chuyên biệt cho phần này là NOT PROVIDED.

| Lớp hoặc đường đi | Vị trí đã đọc | Kết quả đối chiếu |
| --- | --- | --- |
| Trình duyệt | [post-requests.js](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/frontend/js/pages/post-requests.js#L68) và [handover.js](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/frontend/js/pages/handover.js#L181) | Thao tác duyệt và hoàn tất qua mô-đun API. Tình trạng nút sau khi đổi người chỉ là chỉ báo. Quyết định cuối cùng ở máy chủ. |
| Biên HTTP | [main](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/main.py#L50) và [phụ thuộc](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/auth/dependencies.py#L18) | Đếm chín router, 44 thao tác nghiệp vụ và một health. Kiểu dữ liệu đầu vào ở schemas. FastAPI cấp người dùng và kết nối cho lời gọi. |
| Nghiệp vụ | [duyệt](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/receive_requests/service.py#L123) và [bàn giao](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/handovers/service.py#L124) | Tám mô-đun service. Kiểm quyền, trạng thái và giao dịch nằm tại đây. Một số đường đi đơn giản như categories không cần service riêng. |
| Dữ liệu | [truy vấn yêu cầu](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/receive_requests/repository.py#L27) và [khóa bàn giao](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/handovers/repository.py#L29) | Tám mô-đun repository. Truy vấn lấy danh sách đang chờ tại handovers/service.py dòng 133 đi thẳng qua conn.execute. Có thể chuyển truy vấn này về repository trong cùng giao dịch để thống nhất nơi bảo trì SQL. |
| Thông báo | [dịch vụ thông báo](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/notifications/service.py#L43) và [chuông](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/frontend/js/components/header.js#L118) | API hỗ trợ trạng thái đọc, trang và tổng. Giao diện bỏ thông tin phân trang. D09 tách hành vi API khỏi D10–D12 ở trình duyệt. |

Điểm cần bảo trì ở dòng 133 được ghi nhận qua đọc mã. Không có bằng chứng truy vấn ấy gây sai dữ liệu ở D01–D07. Không cộng nó vào chỉ tiêu sửa lỗi.

### Kiểm đường đi của ba thao tác

Đối chiếu thêm với bài của giảng viên ngày 15/12 trên Teams, mã 1797308327275, tệp *bài tập xây dựng.pdf*, trang 5–8 và 12–18. Áp dụng cách xác định trách nhiệm, hướng gọi và phần dễ thay đổi cho sơ đồ 05–06. Các mô-đun Python ở đây dùng hàm và kết nối PostgreSQL. Không mặc định từng mô-đun phải là một lớp giống ví dụ trên lớp.

| Nghiệp vụ | Đường gọi đã đọc ở mã gốc | Điểm kiểm chứng |
| --- | --- | --- |
| Duyệt một yêu cầu | `post-requests.js:68` → `requests.api.js:11` → `receive_requests/router.py:54–57` → `service.py:123–146`. | Trình duyệt gửi lựa chọn. Máy chủ kiểm chủ bài, khóa, ghi accepted và reserved rồi tạo bàn giao pending trong một giao dịch. D01 xác nhận yêu cầu thứ hai còn chờ. D06 có một lần duyệt 200, một lần 409. |
| Chốt bàn giao | `handover.js:181` → `handovers.api.js:10` → `handovers/router.py:47–50` → `service.py:112–164`. | Kiểm vai người cho và bộ trạng thái trước khi ghi completed và given, sau đó từ chối các yêu cầu còn chờ. D02 trả 403 khi người nhận thử chốt. D05 xác nhận trạng thái ở cả ba vai. |
| Đọc thông báo | `header.js:118,137–141,167` → `api/notifications.js:7,16–19,38,42`. Đối chiếu `notifications/service.py:43–65`. | Sơ đồ 05 ghi rõ đường gọi fetch riêng. Mã xử lý 401/403 và cập nhật mỗi 30 giây như sơ đồ. D09 cho thấy API trả đủ dữ liệu. D10–D12 hỏng ở nơi hiển thị và xử lý kết quả ghi. |

Có thể kiểm thử bộ lọc và phân trang riêng với quy tắc duyệt yêu cầu và xác nhận bàn giao. Bản sửa chỉ chạm thành phần chuông. Nếu tách truy vấn chọn yêu cầu còn chờ tại `handovers/service.py:133–136`, cần truyền cùng kết nối để các lần cập nhật và thông báo vẫn cùng phạm vi giao dịch. Đây là đề xuất bảo trì, chưa sửa trong bản vá. Chưa có tài liệu gắn từng đoạn mã với một công cụ AI. Chưa xác minh được hướng dẫn chuyên biệt HD-DR05 từ bài tập chung này.

## DR03 · Logic, quyền và cập nhật đồng thời

Dữ liệu đều do trình chạy tạo trong cơ sở thử. A đăng sách, B và C xin nhận. D và E tạo một tập bài riêng để kiểm chuông. Mỗi lần dựng lại sinh ID mới. So kết quả theo quan hệ giữa ID và trạng thái, không đòi hai CSDL cấp cùng số.

| Ca | Kỳ vọng và phạm vi | Quan sát trên hai bản |
| --- | --- | --- |
| D01 | Chủ bài chọn B khi có hai yêu cầu chờ. | B accepted, bài reserved và bàn giao pending. C vẫn pending. Chưa được từ chối C ở bước này. |
| D02, D03 | B không có quyền hoàn tất. A được sửa lịch. Hai bên đọc cùng nội dung. | B nhận 403 khi tự chốt và 409 khi rút yêu cầu đã duyệt. Đặt lại cùng lịch không tăng số thông báo. Hiển thị 06:30 ngày 12/01/2027, Cổng A. |
| D04, D05 | A hoàn tất, B kiểm kết quả, C không nhận đồ. | Bàn giao completed, bài given. C rejected có lý do. Lịch sử A/B/C tương ứng 1/1/0. Số chờ đánh giá 0 → 1 → 0. |
| D06 | Hai lệnh chấp nhận đồng thời chỉ được một kết quả 200. | Một 200 và một 409. Người đã chọn hủy bàn giao, bài về available. Có thể chọn người kia. |
| D07 | Rút yêu cầu và duyệt cùng lúc. Chỉ một lệnh thắng. | Bản gốc trả 409/200, accepted và reserved. Bản sửa trả 200/409, cancelled và available. Thứ tự thắng khác nhau nhưng hai liên kết đều nhất quán. |
| D08 | Phiên hết hạn khi cập nhật chuông. | Giả lập một phản hồi 401. Trả về đăng nhập kèm expired=1 và đích Bài đăng của tôi. |
| D09–D14 | 13 thông báo, một đã đọc. Kiểm phân trang, lọc và ghi trạng thái. | D09, D13 và D14 đạt cả hai. D10, D11, D12 chuyển từ FAIL sang PASS. Xem phân tích lỗi và bản vá bên dưới. |

Khi duyệt, accept_request mở giao dịch, kiểm chủ bài, yêu cầu pending và bài available còn hiển thị. Nó đổi yêu cầu, giữ bài, tạo bàn giao và gửi thông báo trong cùng giao dịch. Xung đột duy nhất được quy về 409. Khi hoàn tất, _lock_for_finish khóa bài trước rồi khóa bàn giao. _can_finish kiểm cùng lúc pending, reserved và accepted. complete_handover kiểm chủ bài, đánh dấu hoàn tất rồi từ chối các yêu cầu còn chờ. D06 và D07 là hai phép thử tranh chấp cụ thể. Chúng không chứng minh mọi thứ tự thực thi đều an toàn.

### Kiểm lại dữ liệu sau D01–D18

Truy vấn chỉ đọc lúc 12:32:01 ngày 27/12 đối chiếu ID từ D01 và nhật ký HTTP với khóa bài, yêu cầu và bàn giao. Bài số 2 trên bản gốc và bài số 1 trên bản sửa đều có một yêu cầu được duyệt, một bị từ chối, lịch 06:30 ngày 12/01/2027, một bàn giao hoàn tất và một đánh giá. Bài số 1 trùng tên ở cơ sở gốc thuộc lần chạy dở trước đó nên được loại bằng ID.

Sau D06, mỗi bản có một lượt bàn giao đã hủy và một lượt mới còn chờ. D07 còn một lượt chờ trên bản gốc và không có lượt nào trên bản sửa, khớp thứ tự thắng khác nhau ở hai log. Khi kết thúc D14, cả 13 thông báo trong từng bộ đã đọc. D18 có 25/25 đã đọc trên bản sửa. Không có bản ghi nào trong các tập này lệch giữa cờ đã đọc và thời điểm đọc. Đây là kiểm tra trạng thái cuối. Để kiểm lại phản ứng ngay khi PATCH trả 503, dùng ảnh và log D12 trước lần thử lại.

## DR04 · UML, ERD và cấu trúc thật

| Thiết kế | Đối chiếu | Đánh giá |
| --- | --- | --- |
| [01 · Use case](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/01-use-case-diagram.drawio) | Chủ, người xin và người ngoài. Đối chiếu service và HO-11. | D02 xác nhận chính chủ mới chốt được. Người nhận xem hoặc hủy theo trạng thái. |
| [02 · Activity](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/02-activity-diagram.drawio) | Nút v_20 giữ bài. v_27 chỉ từ chối các yêu cầu còn chờ khi hoàn thành. v_28 có nhánh hủy. | Khớp D01, D05, D06. Không được gộp bước duyệt với hoàn tất. |
| [04A · Sequence](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/images/04A-sequence-diagram.png) | Các bước 14–17 tạo bàn giao và thông báo. Bước 34–35 chốt bài và gửi thông báo. | Khớp hai giao dịch ở service. D01–D05 kiểm được kết quả quan sát. Không đo thứ tự mọi truy vấn riêng lẻ. |
| [03 · Class](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/03-class-diagram.drawio) và [05 · Component](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/05-component-diagram.drawio) | Đếm tám service và chín router. Có bảy bảng quan hệ. | Mã có các hàm theo mô-đun. Không thể hiểu mỗi khối trong hình là một lớp ORM. |
| [06 · Deployment](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/06-deployment-diagram.drawio) | Trình duyệt gọi FastAPI rồi tới PostgreSQL. | Đã dựng cục bộ. Không xác nhận được máy chủ công khai. |

So [ERD 07](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/database_ERD/07-database-erd.png), [schema](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/schema.sql), [tệp khởi tạo](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/init.sql) và ba tệp sprint2.sql, sprint3.sql, sprint3_reviews.sql với siêu dữ liệu PostgreSQL. Hai CSDL đều có **7 bảng, 70 cột, 56 ràng buộc và 25 chỉ mục**. Đã nạp lược đồ mới từ init.sql. Việc đọc migration chỉ kiểm cấu trúc, chưa diễn tập nâng cấp dữ liệu cũ.

| Quan hệ | Ràng buộc đọc lại | Căn cứ kiểm |
| --- | --- | --- |
| users, categories → posts | Chủ bài và danh mục được tham chiếu bởi bài. Các bảng có khóa chính id. | DB-03 và nghiệp vụ tạo bài D01. |
| posts, users → receive_requests | Khóa ngoại post_id, requester_id. Chỉ mục uq_requests_active_per_requester và uq_requests_one_accepted_per_post. | DB-04, DB-05, D06. Phòng tranh chấp ở dữ liệu ngay cả khi giao diện bấm gần đồng thời. |
| receive_requests → handovers | Khóa ngoại cặp request_id, post_id tới id, post_id. request_id duy nhất. Có uq_handovers_active_per_post. | Buộc bàn giao đi cùng bài đã xin. chk_handovers_completed_at yêu cầu completed khớp completed_at. D01, D05 và DB-06. |
| handovers → reviews | Duy nhất theo handover_id, reviewer_id. | D04 và DB-07 đối chiếu đánh giá sau bàn giao. |
| users → notifications | Khóa ngoại người nhận. chk_notifications_read_at giữ is_read nhất quán với read_at. | D09 đánh dấu hai lần không đổi mốc đã đọc. D12 cho thấy giao diện có thể chuyển dù dữ liệu chưa đổi. |

## DR05 · Kế hoạch, ca nhóm và kết quả thực chạy

Báo cáo nhóm vòng cuối tổng hợp 310 ca gồm 155 hệ thống, 87 pytest, 20 hợp đồng frontend và 48 UI. Mỗi bản đã chạy lại 262 ca tự động. Không cộng 48 UI vào số chạy lại. Mẫu giao diện dùng Playwright riêng. Không cộng 8 phép kiểm CSDL bên trong 155 ca lần nữa. Mốc ver2 vẫn khai 150 ca hệ thống, 47 UI và 106 tích hợp. Phụ lục giữ số nhóm khai cạnh số đếm được.

Đã ghép ID của 155 ca giữa đặc tả, báo cáo và hai lượt chạy. Bảng dưới chọn 11 ca. Thời gian là của lượt chạy cục bộ, không dùng để xếp hạng hiệu năng.

| ID của nhóm | Điều kiện | Báo cáo nhóm | Gốc (ms) | Sửa (ms) |
| --- | --- | --- | --- | --- |
| APR-03 | Chấp nhận một yêu cầu | PASS | PASS · 1386 | PASS · 1455 |
| APR-04 | Chấp nhận yêu cầu thứ hai khi bài đã giữ | PASS | PASS · 1427 | PASS · 1535 |
| APR-05 | Người không phải chủ bài chấp nhận yêu cầu | PASS | PASS · 2071 | PASS · 1585 |
| HO-06 | Người cho cập nhật thời gian, địa điểm | PASS | PASS · 1056 | PASS · 1184 |
| HO-10 | Xác nhận đã bàn giao | PASS | PASS · 1544 | PASS · 1471 |
| HO-11 | Người nhận tự xác nhận đã bàn giao | PASS | PASS · 1074 | PASS · 946 |
| NOTI-09 | Xem danh sách, số chưa đọc và lọc theo đã đọc | PASS | PASS · 999 | PASS · 974 |
| NOTI-10 | Đánh dấu một thông báo đã đọc | PASS | PASS · 1074 | PASS · 1144 |
| DB-05 | Mỗi bài tối đa một yêu cầu được chấp nhận | PASS | PASS · 1506 | PASS · 1410 |
| DB-06 | Trạng thái bàn giao và thời điểm hoàn thành phải khớp | PASS | PASS · 1129 | PASS · 939 |
| E2E-01 | Một vòng trao tặng trọn vẹn | PASS | PASS · 1170 | PASS · 1115 |

Các phép kiểm API xác nhận lọc và đánh dấu riêng lẻ. Chúng không chứng minh có thể sang trang hai trên chuông hay xử lý thất bại khi bấm. Cần thêm bài kiểm tra qua trình duyệt có ít nhất 13 mục và một phản hồi ghi lỗi trước khi kết luận US11.4 và US11.6 đạt. Đối chiếu [B-SUITES](https://drive.google.com/file/d/1O5zdNmey27yVGCr-B9riUxrlH893hF8x/view) · [F-SUITES](https://drive.google.com/file/d/1LP7IA-ukYVQO0Jaf6eWSFwNlqmqeAjjx/view) · [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) · [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view).

### Vì sao slide và báo cáo có số ca khác nhau

PDF trong kho ở PR #19 có 13 trang. Trang 5 mô tả vòng đời từ đăng bài đến đánh giá. Trang 6–9 mô tả kiến trúc, 44 thao tác API và bảy bảng. Trang 11 ghi 99,7% và 1.072 lần gọi API. Các số này khớp vòng 1 trong lịch sử của `tests/report/README.md` và `02-system-test-results.md`. Chưa thể xác nhận liên kết O54 yêu cầu đăng nhập có cùng nội dung với PDF.

| Mốc của nhóm | Hệ thống | Backend | Frontend | Giao diện | Tổng đạt | Lần gọi API hệ thống |
| --- | --- | --- | --- | --- | --- | --- |
| Vòng 1 ngày 12/12 | 150 | 78 | 20 | 47 | 294/295 | 1.072 |
| Vòng 2 ngày 13–14/12 | 155 | 87 | 20 | 48 | 310/310 | 1.103 |

Vòng đầu có 46/47 UI đạt. Nhóm ghi BUG-01 ở lần này. Bảng tổng hợp sau sửa tăng 5 ca hệ thống, 9 backend và 1 UI. Đối chiếu từng ID trong `03-ui-test-results.md` với `evidence/ui-regression-run.log` cho thấy 17 ca UI được kiểm lại, 31 ca giữ kết quả cũ. Vì vậy 48 là tổng kết quả gần nhất theo ID. Phần chạy lại độc lập trên mỗi bản gồm 155 + 87 + 20 = 262 ca tự động của nhóm. Các phép đo D01–D18 được trình bày riêng.

Hai lần ghi báo cáo ở `27dae16e62084d8c68ef43b139219534762cb36b` và `6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d`. Mốc mã được nhóm dùng ở vòng 1 là `84f65a5d8062b1400d5e9a15416728ef52e10210`. Mốc mã cuối vòng 2 là `405671e7a388e0d25ae00a53710ac5ae84179ba2`. Cả 153 tệp thuộc frontend, backend, database và tests/system ở mốc sau trùng bản khảo sát. Riêng báo cáo chạy hệ thống và pytest của nhóm nêu mã `fefd0e1217fcd498dc5265ab02340d53ea9232be`. Trong cùng phạm vi 153 tệp, chỉ `frontend/js/api/notifications.js` thay đổi từ mốc này đến bản khảo sát.

So tĩnh `header.js` ở hai mốc mã trên cho thấy dòng 118 đều tải trang đầu với giới hạn 12, dòng 137 đều bỏ qua lỗi ghi và dòng 141 vẫn cho chuyển trang. Dấu vết này giúp định vị mã cần kiểm lại. Chưa có căn cứ gắn hai vòng thử với V1/V2 hoặc khẳng định nhóm từng ghi nhận cả hai sai lệch. Reviewer chỉ đọc mã ở hai mốc cũ.

### Kiểm lại lỗi đã ghi nhận

| Bug đã đóng theo nhóm | Mốc sửa trên Git | Kiểm trên bản chạy và bản sửa |
| --- | --- | --- |
| BUG-01 · số chờ đánh giá | [a93b0edb8259510ae9c42410f80c16b14abefc0c](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/a93b0edb8259510ae9c42410f80c16b14abefc0c) | D04 đạt. Sau hoàn tất rồi gửi đánh giá, số đổi 0 → 1 → 0 mà không phải tải lại. |
| BUG-02 · giờ hẹn lệch 7 tiếng | [3b33a179d2ffb353064108f42b57a1664726fe3f](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/3b33a179d2ffb353064108f42b57a1664726fe3f) | D03 đạt với giờ Việt Nam và thông báo 06:30 ở cả hai. Kiểm thêm NOTI-15 ở bộ hệ thống. |
| BUG-03 · mất đường trở lại | [405671e7a388e0d25ae00a53710ac5ae84179ba2](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/405671e7a388e0d25ae00a53710ac5ae84179ba2) | D08 đạt với 401 mô phỏng tại yêu cầu số chưa đọc. Không suy ra mọi nguyên nhân hết phiên đều đã thử. |

Ba mục này có căn cứ nhóm biết lỗi trong Bug Report và PR #18. Không tái hiện trong mẫu nên không tính vào hai lỗi sửa thử. Chưa có cơ sở gán các mục cho bản V1 đã nộp.

## DR06 · Mẫu thiết kế trong mã

Báo cáo thiết kế đếm 54 vị trí thuộc chín mẫu. Đã đối chiếu cụ thể các trường hợp dưới đây. Số vị trí dùng không tương đương số mẫu độc lập hay số lớp.

| Mẫu | Cơ chế và chứng cứ | Giới hạn hoặc khuyến nghị |
| --- | --- | --- |
| Repository | [receive_requests/repository](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/receive_requests/repository.py#L110) tách cập nhật có điều kiện, khóa và truy vấn khỏi accept_request. D06, D07 kiểm trạng thái cuối. | Còn SQL trực tiếp ở dịch vụ bàn giao. Chưa thể kết luận mọi truy vấn đều được tách. |
| Dependency Injection | [get_conn](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/core/db.py#L70) cung cấp kết nối cho get_current_user. require_admin nhận người dùng qua Depends. Lời gọi trong router dùng chung phạm vi request. | Ưu điểm là chủ động kiểm soát vòng đời kết nối. Cần giữ cùng kết nối cho các thao tác trong một giao dịch. |
| Singleton | [get_settings](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/core/config.py), pool trong core/db.py và pollTimer ở header.js. | Đây là cache, pool theo tiến trình và bộ định giờ theo trang. Không bảo đảm chỉ một thực thể giữa nhiều worker hoặc tab. |
| Observer | [header.js](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/frontend/js/components/header.js#L223) phát và lắng nghe pending-reviews-changed. D04 xác nhận số thay đổi sau đánh giá. | Sự kiện có bên phát và bên nhận độc lập. Hỏi số chưa đọc theo chu kỳ là polling, tự nó chưa chứng minh Observer. |
| State Machine | [_can_finish](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/app/handovers/service.py#L120) kiểm bộ ba trạng thái. D05–D07 thử chuyển tiếp và xung đột. | Có điều kiện chuyển trạng thái trong service và ràng buộc ở CSDL. Không thấy căn cứ cần thêm lớp State chỉ để đủ mẫu. |

## DR07 · Sprint 2 và truy vết qua các lớp

Đối chiếu O3 với O4 theo mã US và trạng thái. Sprint 1 có 9, Sprint 2 có 22, Sprint 3 có 24. Ba mục US13.1–US13.3 của Sprint 3 ở To Do. 52 mục Done trùng tập ID trong O5 và ma trận. Vision O2 tập trung vào lần trao đồ có thể kiểm chứng. Chọn ba công việc của Sprint 2 có quan hệ trực tiếp với kết quả đó.

| Product Backlog ↔ Sprint 2 | Nhiệm vụ nhóm ghi Done | Bằng chứng đối chiếu | Kết luận trên mẫu |
| --- | --- | --- | --- |
| PB42 · US9.2 ↔ dòng 48 | T9.2-1 · dòng 49, chấp nhận yêu cầu trong giao dịch. | receive_requests/service.py:123, APR-03 đến APR-05, DB-05, D01 và D06. | Đạt. Một người được chọn, bài giữ riêng. |
| PB48 · US10.3 ↔ dòng 65 | T10.3-1 và T10.3-2 · dòng 66–67, lưu phương thức, lịch hẹn và API. | handovers.meeting_time, meeting_location, receive_method và update_handover. HO-06, D02, D03. | Đạt. B đọc được thay đổi của A và giờ hẹn khớp. |
| PB49 · US10.4 ↔ dòng 69 | T10.4-1, T10.4-2, T10.4-3 · dòng 70–72, API, nút xác nhận và test xuyên luồng. | Nút gọi completeHandover ở handover.js:181. HO-10, HO-11, E2E-01 và D04–D05. | Đạt. B không tự xác nhận được, A xác nhận và hai bên thấy kết quả. |

| Yêu cầu và AC | Thiết kế | Mã và dữ liệu | Ca, kết quả |
| --- | --- | --- | --- |
| US9.2 · chỉ chủ bài chấp nhận mục đang chờ | Activity v_20, sequence 4A bước 14–17 | post-requests.js:68 → PATCH /api/requests/{id}/accept → accept_request. receive_requests, posts, handovers. | APR-03, DB-05, D01/D06 đạt. |
| US10.3 · hai bên xem được lịch đã lưu | Activity v_23, sequence 4A phần 3 | PATCH /api/handovers/{id} → handovers/service.py:77 → repository.update. handovers, notifications. | HO-06, NOTI-15, D02/D03 đạt. |
| US10.4 · chỉ người cho chốt bài đã có người nhận | Activity v_26–27, sequence 4A bước 31–35 | PATCH /api/handovers/{id}/complete → service.py:124. handovers, posts, receive_requests, notifications. | HO-10, HO-11, D04/D05 đạt. |
| US11.4 · xem đủ, lọc được, số chưa đọc độc lập | Sequence 4B và thành phần chuông. Điều kiện chi tiết lấy ở PB56. | GET /api/users/me/notifications → service.py:43 → notifications. header.js chỉ lấy trang 1. | NOTI-09 và D09 đạt ở API. D10/D11 trượt ở UI rồi đạt sau sửa. |
| US11.6 · ghi đã đọc trước khi mở đích | Thông báo và điều hướng, điều kiện thứ tự lấy ở PB58. | PATCH /api/notifications/{id}/read → service.py:56. Kiểm is_read và read_at trước khi chuyển. | NOTI-10 kiểm ghi thành công. D12 trượt khi 503 rồi đạt sau sửa. D13 kiểm thử lại. |

## DR08 · Lịch sử tích hợp và công sức đóng góp

Tại commit khảo sát có 72 commit không phải merge. Lấy danh sách PR, đối chiếu SHA với lịch sử và kiểm phản hồi qua API reviews cho từng PR. Trong 20 PR, 19 đã gộp và có trong lịch sử. PR #15 không gộp. Cả 16 SHA ngắn trong các dòng có số PR của tab Commits & PRs khớp SHA gộp. Tab này chưa liệt kê #15, #18, #19 và #20. Không thấy bản ghi review chính thức trong dữ liệu API. Không suy rằng đã có người phản biện độc lập hoặc không có trao đổi ngoài GitHub.

### Đọc thay đổi so với cha thứ nhất

| PR và commit gộp | Mục đích và thay đổi đã kiểm | Nhận xét đối chiếu |
| --- | --- | --- |
| [#7](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/7) · [8d6493ac47c1a22ebefd64649019ef6406511391](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/8d6493ac47c1a22ebefd64649019ef6406511391) | Frontend Sprint 2. requests.api.js và handovers.api.js thêm lệnh PATCH, trang duyệt gọi acceptRequest, trang bàn giao gọi completeHandover. | Khớp thao tác US9.2 và US10.4. Thay đổi xuyên trang cần kiểm cả cập nhật menu sau khi hoàn tất, nội dung được điều chỉnh thêm tại #18. |
| [#9](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/9) · [03ad3e7edd8a03d802f11e8cd89e8f09902be0b7](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/03ad3e7edd8a03d802f11e8cd89e8f09902be0b7) | Backend Sprint 2. Thêm kiểm chủ bài, khóa khi duyệt, tạo bản ghi bàn giao và chốt các yêu cầu chờ. | D06 và D07 cho kết quả tương thích với khóa và điều kiện trạng thái. Truy vấn danh sách chờ đang đặt ở service làm khó tái dùng. |
| [#11](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/11) · [12653ce9338af0d3b703cf062359a8975d3e4f95](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/12653ce9338af0d3b703cf062359a8975d3e4f95) | Backend và giao diện chuông. Hàm gọi nhận page, limit và isRead. Thành phần tiêu thụ cố định page=1, limit=12. Nhánh bấm bỏ qua lỗi ghi. | Khoảng trống so với PB56 và PB58. Đã đối chiếu ở D09–D13. Người viết thay đổi không mặc nhiên chịu trách nhiệm toàn bộ cho lỗi. |
| [#18](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/18) · [edff6712e8b6f9d1df89767bd6beb425b2ae650b](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/edff6712e8b6f9d1df89767bd6beb425b2ae650b) | Cập nhật múi giờ thông báo, điều hướng khi hết phiên và sự kiện làm mới số đánh giá. Bổ sung kiểm thử. | D03, D04 và D08 xác nhận ba hành vi. Phạm vi đó chưa bao phủ lỗi 503 khi đánh dấu. |

### Đóng góp theo cột ver2

Bảng khai có tám tên. Tab Thành viên & Đóng góp có sáu dòng dữ liệu, thứ tự hai cột giữa khác ver2. Đối chiếu theo tên và bí danh, không theo số hàng. Số commit chỉ dùng để tìm chênh lệch. Chưa có hướng dẫn chấm công sức riêng HD-DR09.

| Cột ver2 | Khai | Đếm | Căn cứ và giới hạn |
| --- | --- | --- | --- |
| F · Nguyễn Việt Dũng | 16 | 16 | PR #1, #12, #14. Chức năng tài khoản, quản trị và tài liệu Increment. Hai tên tác giả khớp bí danh được khai. |
| G · Lê Khánh Ngọc | 31 | 31 | PR #13, #16, #17. Đánh giá, kiểm thử hệ thống và đối chiếu hồi quy. |
| H · Phạm Quang Duy | 2 | 2 | ea33588 sửa CSDL, 84f65a5 thêm UML và ERD. Tác giả commit con có thể khác người mở PR #2. |
| I · Nguyễn Vi Thái Sơn | 5 | 12 | PR #3, #9, #18, #20. API, dữ liệu, sửa lỗi và tài liệu. Cần chốt mốc đếm hoặc cách lọc trước khi giải thích phần lệch. |
| J · Trần Khánh Huyền | 7 | 7 | PR #4, #7, #8, #10. Danh sách bài, bàn giao, hồ sơ và hợp đồng API. |
| K · Ngô Quang Bình | 2 | 2 | PR #11 và cấu hình giao diện. Gộp hai biến thể tên theo khai báo trong tab đóng góp. |
| L · Nguyễn Hoàng Huy | — | 1* | a93b0ed sửa số chờ đánh giá, có trong lịch sử #18. Không tính #15 là đã gộp. |
| M · Phạm Minh Tuấn | — | 1* | 8297117 bổ sung slide trong PR #19. Dấu vết tệp không xác định số giờ làm. |

Dấu * chỉ tương ứng dự kiến theo tên tác giả hoặc tài khoản và tệp. Thiếu dòng tự khai của hai người nên chưa đủ căn cứ chốt chủ thể hoặc mức công sức. Không dùng số lần bấm merge để thay người làm hoặc người review.

| PR | Người mở | Tác giả commit con theo Git | Tên trên commit gộp | Bản ghi review |
| --- | --- | --- | --- | --- |
| [#7](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/7) | Littlecloud7 | Littlecloud7 | Littlecloud7 | 0 |
| [#9](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/9) | tson295 | Thái Sơn | Nguyễn Vi Thái Sơn | 0 |
| [#11](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/11) | DuongTu17 | Binh Ngo | Bình Ngô | 0 |
| [#18](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/18) | tson295 | Thái Sơn, Hoàng Huy | Nguyễn Vi Thái Sơn | 0 |
| [#19](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/19) | tuanpham8c12-droid | tuanpham8c12-droid | DevVoid-echo | 0 |
| [#20](https://github.com/DevVoid-echoi/group_8_software_engineering/pull/20) | tson295 | Thái Sơn | Littlecloud7 | 0 |

Các tên trên commit chỉ là metadata trong Git. PR #18 chứa cả commit của người khác. Những nhánh gộp lồng nhau không được cộng lại thành nhiều sản phẩm.

### Kiểm chéo phạm vi đóng góp và cách duy trì kho

Bài Git trên Teams (1797295291263, ngày 15/12) gợi ý kiểm cấu trúc, tài liệu, quy trình Git, kiểm thử, CI và đối chiếu đóng góp theo người. Tệp thực hành phần 1 có 68 trang, mô tả năm bài lab. Phần 2 lấy ví dụ một đồ án khóa trước. Chưa xác minh hướng dẫn chấm riêng HD-DR09. Phản hồi 1798015140012 về tổng 100 điểm áp dụng cho nhóm tự chia. Không tự phân điểm thay nhóm.

Bảng dưới dùng đúng thứ tự cột ver2 đã đối chiếu, gộp bí danh như bảng tác giả ở trên. Với mỗi commit không gộp, so danh sách tệp đổi với cha trực tiếp, tính cả commit đầu. Cột đường dẫn đếm tệp duy nhất theo người trong toàn kho. Năm cột cuối đếm số commit chạm tới từng thư mục. Một commit có thể góp mặt ở nhiều cột. Dấu * chỉ hai trường hợp chưa có dòng tự khai.

| Cột | Commit | Đường dẫn | frontend | backend | database | tests | docs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F | 16 | 66 | 7 | 3 | 1 | 0 | 3 |
| G | 31 | 75 | 7 | 7 | 1 | 17 | 2 |
| H | 2 | 21 | 0 | 0 | 1 | 0 | 1 |
| I | 12 | 104 | 1 | 4 | 2 | 5 | 2 |
| J | 7 | 55 | 5 | 0 | 0 | 0 | 0 |
| K | 2 | 13 | 2 | 1 | 1 | 0 | 0 |
| L * | 1 | 3 | 1 | 0 | 0 | 0 | 0 |
| M * | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

Ví dụ, 17 trong 31 commit ở G chạm thư mục tests. Ở I, 5 trong 12 commit chạm tests, 4 chạm backend. Việc một con số trùng số tự khai không chứng minh nhóm đã dùng cách lọc đó. Cần đối chiếu thay đổi thực, người mở PR và mục tiêu Sprint trước khi xác nhận trách nhiệm.

**Ba điểm có thể cải thiện**

1. Ghi SHA của từng lần giao, link CI và các mục thay đổi vào checklist. Sơ đồ 06 ghi 78 ca backend, bộ pytest trên mã khảo sát chạy 87. Gắn mỗi con số với đúng commit để người nhận biết trường hợp nào cần kiểm tra lại.

2. Ghi rõ người đọc thay đổi và kết quả rà soát trên từng PR. Với các thay đổi xuyên lớp như #7 và #9, cần chỉ ra ai kiểm hợp đồng API và kết quả khi hai thao tác đến gần nhau. API GitHub không có bản ghi review chính thức cho 20 PR đã đọc.

3. Bổ sung kiểm thử chuông và luồng hệ thống vào CI trên CSDL thử. `.github/workflows/ci.yml` chạy pytest với Python 3.13 và PostgreSQL 16, cùng `npm run test:posts` trên Node 20. Lệnh frontend chỉ gọi `posts/tests/api-contract.test.mjs`. Chưa thấy job gọi `tests/system/run_system_tests.py`. Đề xuất chạy ca 13 thông báo, lọc hai trạng thái và lỗi ghi 503 ở mỗi PR thay đổi chuông.

## Sửa lỗi trên bản sao và kiểm hồi quy

Nhánh thử chỉ thay đổi [frontend/js/components/header.js](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/frontend/js/components/header.js#L118). Dấu vết sửa ngày 26/12 cho thấy nhóm từng nhận diện giới hạn 12 thông báo và đã hoàn tác lần sửa đó. Chưa có căn cứ xác nhận họ đã biết thiếu bộ lọc hoặc nhánh lỗi 503 trong V1. Không gán nhãn lỗi mới cho phần giới hạn 12. Hai lỗi L2 tách biệt vì một lỗi ở tải và lọc dữ liệu, lỗi kia ở luồng ghi rồi chuyển trang.

Chạy cùng trình kiểm thử trên hai bản. Trước sửa, D10 không đến mục 01, D11 thiếu bộ lọc, D12 chuyển tới danh sách yêu cầu dù trạng thái chưa đổi. Sau sửa D10 đọc được mục cuối, D11 lọc độc lập với số trên chuông, D12 ở lại và báo thử lại. D13 dùng phản hồi thật để kiểm đường dẫn. D14 đưa số chưa đọc về 0. Không có thay đổi ở backend, schema hay tệp kiểm thử của nhóm.

| Phép đối chiếu | Trước | Sau |
| --- | --- | --- |
| Mã và thời gian đo | 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0 · 04:27:02–04:27:15 | 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8 · 04:29:56–04:30:08 |
| D10, D11 | [B-D10-bell](https://drive.google.com/file/d/1gPxfMlOPPM2lNXp8VzJXrpmeKe3Vu-rt/view) | [F-D10-page2](https://drive.google.com/file/d/1kSRzy1K2CEUFpdzughDrnvc0h4UvxqAU/view) · [F-D11-read](https://drive.google.com/file/d/1Uddwcg7WxLRUQXDD-tyYgU0RkdMOhBGE/view) · [F-D11-unread](https://drive.google.com/file/d/1ABEZWRAO_VDKK-IwHVsa_tB1z_nfJUky/view) |
| D12 · giả lập đúng một lần 503 cho PATCH | [B-D12-write-failed](https://drive.google.com/file/d/16bArjDflcNCghrSN-YE5kehhC1BXwDAs/view) | [F-D12-write-failed](https://drive.google.com/file/d/1enhOx8ZmIjEf74m9FWYAbldzv7g_Xi-x/view) |
| Trạng thái sau thao tác | [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) · [B-HTTP](https://drive.google.com/file/d/1073oGwjDV_MxUP5O3YRarnn4jCgVoUz8/view) | [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) · [F-HTTP](https://drive.google.com/file/d/1pyePWsTso4ebohJPm35nQ8Yfhb1f1KhT/view) |
| Hồi quy tự động | [B-SUITES](https://drive.google.com/file/d/1O5zdNmey27yVGCr-B9riUxrlH893hF8x/view) | [F-SUITES](https://drive.google.com/file/d/1LP7IA-ukYVQO0Jaf6eWSFwNlqmqeAjjx/view) |

### 202416568-DR07-01-01 — Không xem được trang sau và không lọc được trạng thái đọc

Findings dòng 7, Review Record dòng 19. Kiểm lúc 27/12/2026 04:27:12 (UTC+7) trên 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0. Vị trí ở frontend/js/components/header.js dòng 118–134.

PB56, US11.4. Phải có phân trang, lọc trạng thái và tổng chưa đọc độc lập. Chỉ thấy 12 mục đầu, thiếu nút và bộ lọc dù API có đủ dữ liệu.

**Tái hiện** bằng D10 và D11. D nhận 13 thông báo từ 13 bài. Đánh dấu riêng số 11. Xem chuông, sang trang 2 tìm số 01, lọc đã đọc rồi chưa đọc và so số trên chuông.

**Ảnh hưởng**. Thông báo cũ bị khuất từ mục thứ 13. Người dùng không thể rà toàn bộ yêu cầu chưa xử lý.

header.js luôn lấy trang 1 với limit 12, không giữ page hoặc isRead, không dùng totalPages. D09 chứng minh API tách đúng 12 + 1.

**Mức L2.** Logic xử lý dữ liệu và trạng thái nằm trong thành phần chuông. Không đổi API, mô hình dữ liệu hay giao dịch phía máy chủ. Giữ trang, bộ lọc và số thứ tự truy vấn. Khi đổi lọc đặt lại trang đầu, dùng tổng trang máy chủ, bỏ kết quả cũ và lấy số chưa đọc riêng. Xem dòng 96–126 và 150–174 bản sửa.

D10, D11. Trước thiếu trang và lọc. Sau mở được số 01, lọc 1 đã đọc và 12 chưa đọc. Chuông vẫn 12. D09, D13, D14 và D01–D08 đạt. Đánh dấu tất cả đưa số chưa đọc về 0.

Bản sửa 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8. [Ảnh trước](https://drive.google.com/file/d/1gPxfMlOPPM2lNXp8VzJXrpmeKe3Vu-rt/view) · [Ảnh sau](https://drive.google.com/file/d/1kSRzy1K2CEUFpdzughDrnvc0h4UvxqAU/view) · [Ca gốc](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) · [Ca sau sửa](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) · [Bản vá](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view) · [Hồi quy](https://drive.google.com/file/d/1LP7IA-ukYVQO0Jaf6eWSFwNlqmqeAjjx/view)

### 202416568-DR03-01-02 — Chuyển trang dù thao tác đánh dấu thất bại

Findings dòng 8, Review Record dòng 11. Kiểm lúc 27/12/2026 04:27:12 (UTC+7) trên 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0. Vị trí ở frontend/js/components/header.js dòng 135–144.

PB58, US11.6. Phải đánh dấu đã đọc trước khi chuyển. Khi PATCH nhận 503 giả lập, trình duyệt vẫn mở trang yêu cầu, mục vẫn chưa đọc.

**Tái hiện** bằng D12. D bấm mục 13 chưa đọc. Mô phỏng một lần PATCH 503 trong trình duyệt. So URL, thông báo lỗi, trạng thái từ API. Thử lại khi dịch vụ sẵn sàng.

**Ảnh hưởng**. Người dùng tưởng thao tác xong nhưng chuông vẫn báo. Mất cơ hội thử lại ngay tại danh sách.

Nhánh catch rỗng biến lỗi ghi thành kết thúc bình thường. Mã tiếp tục tính URL và chuyển trang dù chưa có xác nhận ghi.

**Mức L2.** Logic xử lý dữ liệu và trạng thái nằm trong thành phần chuông. Không đổi API, mô hình dữ liệu hay giao dịch phía máy chủ. Chỉ mở đích từ nhánh thành công. Khi lỗi hiển thị lời nhắc, giữ trang và cho thử lại. Chặn gửi lặp trong lúc chờ. Xem dòng 130–143 và 184–192 bản sửa.

D12. Trước mở post-requests khi chưa ghi. Sau ở lại my-posts, báo chưa thể đánh dấu. D13 dùng API thật thành công. D08, D09, D13, D14 đạt. Điều hướng đúng bài sau thử lại và chuông xóa số khi đọc hết.

Bản sửa 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8. [Ảnh trước](https://drive.google.com/file/d/16bArjDflcNCghrSN-YE5kehhC1BXwDAs/view) · [Ảnh sau](https://drive.google.com/file/d/1enhOx8ZmIjEf74m9FWYAbldzv7g_Xi-x/view) · [Ca gốc](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) · [Ca sau sửa](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) · [Bản vá](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view) · [Hồi quy](https://drive.google.com/file/d/1LP7IA-ukYVQO0Jaf6eWSFwNlqmqeAjjx/view)

### Kiểm bổ sung chỉ trên bản sửa

D15–D18 dùng 25 bài thử. Đã đánh dấu trước một mục. D16 giữ lại phản hồi của bộ lọc cũ cho đến khi danh sách mới hiển thị. D17 mô phỏng một sự cố khi ghi toàn bộ, D18 kết nối lại API thật. Không cộng các ca này vào mẫu trước sửa. [F-EXTRA](https://drive.google.com/file/d/1HmOjI2ir6YezK_Y4OU9GL_zPhQUwHoMB/view).

| Ca | Giờ VN | Thiết lập và thao tác | Kỳ vọng | Thực tế | Kết quả |
| --- | --- | --- | --- | --- | --- |
| D15 | 10:29:08 | 25 mục gồm 1 đã đọc. Duyệt ba trang và kiểm nút ở hai biên | 12, 12, 1. Khóa Trước ở đầu và Sau ở cuối | {"init":true,"n1":12,"n2":12,"n3":1,"end":true} | PASS |
| D16 | 10:29:09 | Ở trang cuối của 25 thông báo. Trì hoãn lần lọc Đã đọc, đổi sang Chưa đọc rồi cho phản hồi cũ về | Vẫn lọc chưa đọc ở trang 1/2, 12 dòng, tổng 24, không có mục đã đọc | {"delayed":true,"current":"false","label":true,"n":12,"total":24,"hasRead":false} | PASS |
| D17 | 10:29:10 | 24 chưa đọc. Bấm đúp Đánh dấu tất cả, mô phỏng 503 trong trình duyệt | Chỉ gửi một lần, có cảnh báo, không đổi 24 mục | {"calls":1,"warn":true,"left":24} | PASS |
| D18 | 10:29:10 | Lỗi mạng đã kết thúc. Thử lại bằng API thật ở bộ lọc chưa đọc | Không còn mục, ẩn số, về trang 1/1 | {"rest":0,"hide":true,"empty":0,"reset":true} | PASS |

Bản vá [D-PATCH-notifications.patch](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view) có SHA-256 690c72a098ff6ca5e7fedd3fefe3992eeecbe9ed69fd4f7735522c5c1804a5d9. Đã kiểm khả năng áp dụng trên bản gốc bằng git apply --check. Muốn tái lập cần tạo bản sao từ commit gốc, nạp lược đồ thử riêng, kiểm ba ca lỗi, áp patch vào bản sao và chạy lại cùng dữ liệu logic, sau đó kiểm D01–D09, D13–D14 và bộ tự động. Chỉ so kết quả khi API và web cùng trỏ đúng bản.

## Phụ lục đối chiếu hướng dẫn giảng viên

Mã HD dưới đây dùng trong báo cáo. Địa chỉ dòng tham chiếu bản DR của RR. Không thay đổi danh sách chọn của mẫu.

| Mục | Căn cứ tương ứng | Vị trí RR và giới hạn |
| --- | --- | --- |
| HD-DR01 | DR01, D01–D05, cài và chạy trực tiếp từ mã. | DR01-01 dòng 7. Mốc V2 còn chờ. |
| HD-DR02 | DR07, O3/O4 Sprint 2, PB42/48/49 và sáu task. | DR07-KHAC dòng 20. Các nhiệm vụ có bằng chứng đối ứng. |
| HD-DR03 | DR07, năm chuỗi US qua AC, UML, code, CSDL và kết quả. | DR07-01 dòng 19. Hai US thông báo còn sai ở mã gốc. |
| HD-DR04 | DR04, Activity 02 và Sequence 04A. ERD 07 với bài, yêu cầu và bàn giao. | DR04-01 dòng 13 và DR04-KHAC dòng 14. |
| HD-DR05 | DR02, luồng frontend → FastAPI → PostgreSQL. | DR02-01 dòng 9. Hướng dẫn riêng NOT PROVIDED. |
| HD-DR06 | DR06, Repository, Dependency Injection và cơ chế sự kiện. | DR06-01 dòng 17. Có mẫu với mã thực thi. |
| HD-DR07 | DR05, 155 ID khớp bản nhóm và 11 ví dụ có thời gian. | DR05-01 dòng 15. 48 UI không tính vào lượt chạy lại. |
| HD-DR08 | DR08, diff của #7, #9, #11, #18. | DR03-KHAC dòng 12 và DR08-01 dòng 21. |
| HD-DR09 | DR08, tám cột, sáu dòng khai, 20 PR và dữ liệu tác giả. | DR08-01 dòng 21. Thiếu hướng dẫn riêng và hai dòng tự khai. |
| HD-DR10 | D10–D12 trên gốc. Tách danh sách và điều hướng. | Findings dòng 7–8, DR07-01 và DR03-01. |
| HD-DR11 | Hai L2. 11/14 → 14/14, 262/262 trên mỗi bản, thêm 4/4 sau sửa. | Findings M7:S8. Đã kiểm trên bản khảo sát, chưa chứng nhận V2. |

## Tra cứu lỗi và minh chứng

[Danh mục minh chứng](https://drive.google.com/file/d/1LC3wIHdPyVHfqYS567facYitB3tv3CMI/view) · [Báo cáo DR đã lọc](https://drive.google.com/file/d/1TWFpNWtrzM0t7QCy7NfhZ-NiOjp_LUJm/view) · [Thư mục DR_SE_08](https://drive.google.com/drive/folders/1_X0dh34DBiIuuhY6Zcpxr1z6DkRaAErA)

Mỗi dòng dưới đây ứng với một phát hiện. Cột G của Review Record liên kết đến báo cáo đã lọc. Trong Findings, cột G ghi mã và sai lệch, cột J mở ảnh đối chứng. Nhiều ca có cùng nguyên nhân chỉ tính một lần.

| Finding ID | Phát hiện | Ca | Review Record | Findings | Ảnh trước → sau |
| --- | --- | --- | --- | --- | --- |
| 202416568-DR07-01-01 | Không xem được trang sau và không lọc được trạng thái đọc | D10, D11 | G19 | G7 / J7 | [B-D10-bell](https://drive.google.com/file/d/1gPxfMlOPPM2lNXp8VzJXrpmeKe3Vu-rt/view) → [F-D10-page2](https://drive.google.com/file/d/1kSRzy1K2CEUFpdzughDrnvc0h4UvxqAU/view) · [F-D11-read](https://drive.google.com/file/d/1Uddwcg7WxLRUQXDD-tyYgU0RkdMOhBGE/view) · [F-D11-unread](https://drive.google.com/file/d/1ABEZWRAO_VDKK-IwHVsa_tB1z_nfJUky/view) |
| 202416568-DR03-01-02 | Chuyển trang dù thao tác đánh dấu thất bại | D12 | G11 | G8 / J8 | [B-D12-write-failed](https://drive.google.com/file/d/16bArjDflcNCghrSN-YE5kehhC1BXwDAs/view) → [F-D12-write-failed](https://drive.google.com/file/d/1enhOx8ZmIjEf74m9FWYAbldzv7g_Xi-x/view) |

Cột M ghi L2 cho cả hai dòng. Cột O dẫn tới mã gốc, P tới bản vá, Q và R tới ca trước và sau sửa, S tới bộ hồi quy. D10 và D11 cùng kiểm danh sách. D12 kiểm việc xử lý khi yêu cầu ghi thất bại. Đã kiểm bản vá theo cả hai chiều bằng `git apply --check` trên bản gốc và `git apply --reverse --check` trên bản sửa.

### Kết quả kiểm tra hồ sơ ngày 27/12/2026

Trong 49 dòng, 43 dòng có số đếm độc lập và 39 dòng có mẫu kiểm. Có 35 dòng đạt toàn bộ mẫu và 4 dòng có mẫu không đạt. Các số này đếm dòng checklist, tách biệt với số ca kiểm thử. DR có đủ tám cột tên F–M. Các ô S53:T53 trống, S54:S55 bằng 0 và T54:T55 bằng 100% khi kiểm tra bằng Excel.

Trong DR - Findings, A7:A8 trống sau khi tính lại, B7:B8 lần lượt hiện DR07 và DR03. G7:G8 ghi đúng hai mã ở bảng trên. Tên nhóm chưa hiện trong tiêu đề tự tính. Microsoft Excel mở được tệp. Mẫu dùng `__xludf.DUMMYFUNCTION` cho một số công thức từ Sheets. Tiêu đề có thể thiếu nhóm, A của Findings để trống và E của Review Record chỉ hiện dấu gạch. Đã bảo toàn công thức gốc. Mã trong bảng được đối chiếu theo MSSV, Subtask ID và số thứ tự dòng trừ 6, chưa xác nhận bằng Google Sheets cá nhân.

Đã mở lại bản Excel cuối, so Định danh!A13 với B2 của sáu sheet tác nghiệp và kiểm 14/14 tình huống biên của hai checklist trong bộ nhớ. Dữ liệu thử không được lưu vào RR. Liên kết mẫu A5 của hai checklist cùng mở được và khớp tên, thứ tự của cả 49 dòng, kể cả dòng trống 35.

Từ 12:54:54 đến 12:55:34, đã mở lại ẩn danh và đối chiếu tên, thư mục chứa, ID và SHA-256 của **76/76 tệp**, gồm 51 tệp UR, 24 tệp DR và danh mục. Giao diện chia sẻ ba thư mục xác nhận quyền Người xem lúc 11:31–11:32. Tám ảnh có trường liên hệ được giữ riêng và đánh dấu RESTRICTED. Danh mục dẫn đến kết quả đã lọc thay cho các ảnh này.

Trong lượt kiểm từ 12:22 đến 12:27, **156/158** địa chỉ nguồn trả nội dung, tính cả một URL mẫu dùng chung ở A5. Trong 136 liên kết GitHub có 102 đường dẫn tệp hoặc thư mục, 26 commit, 6 PR, một kho và một lần chạy CI. Đã so đường dẫn và mã commit với lịch sử tải về. Khi thử lại bằng hồ sơ Chrome được chỉ định ngày 27/12, N3 của SE_15 chuyển tới trang từ chối quyền SharePoint lúc 12:53:05. O54 của SE_08 yêu cầu đăng nhập Claude lúc 12:53:21. Hai liên kết này chưa xác nhận được nội dung.

Từ 12:50:14 đến 12:50:38 ngày 27/12, đã kiểm thêm **10/10** liên kết lịch sử GitHub trên cả hai báo cáo cục bộ, gồm bốn PR, năm lần chạy CI/CD và một tệp quy trình. Tổng cộng **166/168** địa chỉ nguồn trả nội dung. Hai địa chỉ còn thiếu là N3 và O54. Tệp và thư mục minh chứng trên Drive được đếm riêng.

### Khi mở được bản sao Google Sheets

Sau khi chọn định danh ở B2, kiểm cả ba tiêu đề của vai này. Tên nhóm dự kiến là **SE_08**. Đọc A và B của Findings trước khi đối chiếu E của Review Record với G cùng hàng. Bảng dưới suy từ biểu thức mẫu, chưa phải giá trị đã tính trên Sheets. Giữ công thức ở các ô này.

| DR - Review Record | ID dự kiến ở cột E |
| --- | --- |
| E11 | 202416568-DR03-01-02 |
| E19 | 202416568-DR07-01-01 |

### Chuẩn bị tự kiểm chứng khi bảo vệ

Bảng lớp trực tuyến ngày 27/12 khớp lịch trong INPUT. Theo thông báo 1798031015440 và cập nhật 1798206097341 ngày 25/12, cần dự đủ buổi sáng 29/12, theo dõi điểm danh từ 06:30. Bảng ghi 06:40–06:44, form đóng trước 06:45. Giảng viên có thể chọn ngẫu nhiên một nội dung đã báo hoàn thành. Chỉ giữ lựa chọn ở cột K sau khi tự làm lại được. Các bước sau là gợi ý tập trên dữ liệu thử.

**DR SE_08 · 12:30–12:54 ngày 29/12.** Vào phòng trước hoặc lúc 12:15. Với 3 phút, dành 30 giây nêu yêu cầu trong Product Backlog và điều kiện ban đầu, 60 giây tái hiện bản gốc, 45 giây chỉ đúng nhánh xử lý trong `header.js`, 45 giây thực hiện lại trên bản sửa và nêu phép thử hồi quy. Dùng phiên trình duyệt và dữ liệu thử tách riêng cho mỗi bản.

D10–D11 cần 13 thông báo, trong đó chỉ mục 11 đã đọc. Tìm mục 01 ở trang hai rồi lọc lần lượt. Kỳ vọng 1 đã đọc, 12 chưa đọc, số trên chuông bằng kết quả API. D12 cần một mục chưa đọc và đúng một lần giả lập PATCH trả 503 trong trình duyệt. So đường dẫn, trạng thái đọc và thông báo lỗi trước khi thử lại thành công ở D13. Dùng dữ liệu mới khi D14 đã đánh dấu tất cả. Đây là lỗi phản ứng của giao diện trước lỗi ghi mô phỏng, không có căn cứ nói máy chủ tự phát sinh 503.

### Việc còn thiếu trước khi nộp

Cần xác nhận V1, V2 và Bug Report tương ứng của SE_08, nội dung O54 có quyền đọc và hướng dẫn riêng cho HD-DR05, HD-DR09. Nếu mã bàn giao khác, cần chạy lại cùng ca trước và sau sửa trên bản sao của đúng mốc. Chưa gửi thông báo cho nhóm và chưa có phản hồi nên cột L được để trống.

**Đồng bộ RR đang bị chặn.** Khi kiểm lại lúc 12:54 ngày 27/12, [Nhóm 2](https://drive.google.com/drive/folders/1yrKlFk491L_zyOX2sF3oCXB8pQPBl3s-) chưa hiển thị RR 202416568 và vô hiệu hóa tạo Trang tính, tải tệp. Cần quyền tạo bản sao mẫu tại đây hoặc sửa bản riêng đúng MSSV. Chưa có liên kết Sheets cá nhân, chưa cấp quyền xem cho giảng viên và chưa nộp biểu mẫu.

Khi có quyền, cần đối chiếu dữ liệu chờ đồng bộ ở `WORKSPACE/AUDIT/RR_PENDING_SYNC_202416568.json`, giữ nguyên công thức, kiểm lại định danh, tiêu đề, ID tự tính, liên kết, danh sách chọn và tỷ lệ. Sau khi xác nhận quyền xem của giảng viên, sinh viên tự kiểm chứng và tự gửi một liên kết RR trước 23:59 ngày 27/12/2026.

## Đối chiếu checklist với RR

Nguồn là [checklist của nhóm](https://drive.google.com/file/d/1C1IiGQUlYj78OfUwYOe19hLp__B1nqGP/view). Số trước dấu gạch chéo ở cột “Yêu cầu / xong” là số lượng yêu cầu. Cột kế là số reviewer đếm lại. Mẫu ghi số đạt trên số đã kiểm theo đơn vị nêu ở từng hàng. Dấu gạch ngang biểu thị chưa kiểm hoặc không áp dụng. Hàng 35 để trống theo mẫu. Các hàng có đơn vị khác nhau nên không cộng thành một tỷ lệ chung.

So theo STT, tên mục và mục cha của ver2. C/D giữ lượng nhóm khai. Mẫu DR cho thêm bốn cột trước Ghi chú. F–M chứa đủ tám tên, N/O là ghi chú và sản phẩm, P/Q/R lần lượt là số xác minh, mẫu, đạt. S/T tính số trượt và tỷ lệ đạt. U dẫn chứng cứ. Nguồn 28–36 chia chín mẫu theo vị trí dùng. Chỉ Singleton và Observer có hàng trùng tên. Nguồn 47 thuộc Sprint 3, nằm riêng trong phụ lục. Không cộng các lượt tham gia thành số sản phẩm.

Các khác biệt đáng lưu ý gồm nguồn 23 tổng số đóng góp là 5 trên 4 tệp kết quả, nguồn 51 chỉ phân bổ 6 trên 7 bảng, nguồn 54 có hai người trên một slide. Một đầu việc có thể đồng tác giả. Cần xác minh cách phân bổ trước khi dùng để kết luận công sức.

| RR | Nguồn | Mục | Yêu cầu / xong | Đếm lại | Đạt / mẫu | Cách kiểm hoặc giới hạn |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | 2 | Product Vision | 1 / 1 | 1 | 1/1 | O2 nêu kết nối chủ đồ và người cần. Giao thử một vật thành công. |
| 8 | 3 | Product Backlog | 1 / 1 | 1 | 1/1 | Một Product Backlog. Đã so mã và trạng thái 55 US với ba Sprint. |
| 9 | 4 | Sprint Backlogs | 3 / 3 | 3 | 3/3 | Có đủ ba tab. US từng Sprint lần lượt là 9, 22, 24. Ba mục F13 chưa làm. |
| 10 | 5 | User Stories | 52 / 52 | 52 | 3/5 | 52 mã O5 trùng 52 Done. Mẫu US9.2, 10.3, 10.4 đạt. US11.4, 11.6 trượt trên gốc. |
| 11 | 6 | Prototype / Wireframe | 10 / 10 | 10 | 10/10 | Đếm 10 ảnh và 10 chú thích từ 5.1 đến 5.10. Kiểm sự hiện diện. |
| 12 | 7 | UML Diagrams | 6 / 6 | 6 | 6/6 | Sáu tệp drawio, mỗi loại có ảnh đi kèm. Sequence có ba phần. |
| 13 | 8 | Use Case Diagram | 1 / 1 | 1 | 1/1 | Dùng UC của chủ và người xin để đối chiếu phân quyền. |
| 14 | 9 | Activity Diagram | 1 / 1 | 1 | 1/1 | Luồng duyệt, hủy và hoàn thành có đối ứng D01–D07. |
| 15 | 10 | Class Diagram | 1 / 1 | 1 | 1/1 | Có sơ đồ lớp. Kiểm các khối nghiệp vụ với mã triển khai. |
| 16 | 11 | Sequence Diagram | 3 / 3 | 3 | 1/1 | 4A, 4B, 4C. Kiểm sâu 4A với D01–D05. |
| 17 | 12 | Component Diagram | 1 / 1 | 1 | 1/1 | Ba thành phần chính phù hợp frontend, FastAPI và PostgreSQL. |
| 18 | 13 | Deployment Diagram | 1 / 1 | 1 | 1/1 | Có mô hình trình duyệt, máy ứng dụng và CSDL. Dựng lại bằng cổng riêng. |
| 19 | 14 | Database ERD | 1 / 1 | 1 | 7/7 | Bảy bảng đối ứng. Kiểm chi tiết cụm bài, yêu cầu, bàn giao. |
| 20 | 15 | Test | 310 / 310 | 310 | 262/262 | Theo báo cáo cuối 155 + 87 + 20 + 48. Chạy lại 262 ca tự động, bỏ riêng 48 ca UI. |
| 21 | 16 | Test plan | 1 / 1 | 1 | 1/1 | tests/README.md có phạm vi và tiêu chí kết thúc. |
| 22 | 17 | Functional test case | 150 / 150 | 155 | 155/155 | 155 ID hệ thống trùng nhau giữa đặc tả, kết quả nộp và cả hai lần chạy. Nguồn khai 150. |
| 23 | 18 | UI test case | 47 / 47 | 48 | — | 48 ID trong đặc tả cuối, không chạy lại đầy đủ 48. Đối chứng hành vi bằng D03, D04, D08. |
| 24 | 19 | Integration test case | 106 / 106 | 115 | 115/115 | 87 pytest + 8 DB + 20 hợp đồng. Tám ca DB nằm trong 155 ca hệ thống, không cộng hai lần. |
| 25 | 20 | Test scenario | 5 / 5 | 5 | 4/4 | Bốn E2E trong suite và một hướng dẫn demo. Chỉ tính bốn ca đã chạy tự động. |
| 26 | 21 | Test data | 1 / 1 | 1 | 1/1 | Có quy tắc tạo dữ liệu trên schema thử. Đã dùng khi chạy hệ thống. |
| 27 | 22 | Báo cáo kiểm thử | 1 / 1 | 1 | 1/1 | Một báo cáo tổng hợp. Đối chiếu các bộ theo vòng cuối. |
| 28 | 23 | Test execution report | 4 / 4 | 4 | 4/4 | README và các kết quả 02, 03, 04. Kiểm đủ tệp và số tổng hợp. |
| 29 | 24 | Bug report | 3 / 3 | 3 | 3/3 | Kiểm lại BUG-01, BUG-02, BUG-03 qua D04, D03, D08. |
| 30 | 25 | Evidence | 39 / 39 | 39 | 39/39 | 34 ảnh và 5 log tồn tại. Bảy tệp kịch bản hoặc hướng dẫn nằm ngoài phép đếm. |
| 31 | 26 | Regression checklist | 1 / 1 | 1 | 1/1 | 05-regression-checklist.md tồn tại. Có chạy lại bộ tự động, không khẳng định hết mục thủ công. |
| 32 | 27 | Design pattern | 54 / 54 | — | 2/2 | Nhóm đếm 54 vị trí thuộc 9 mẫu. Kiểm sâu hai mẫu Repository và Dependency Injection. |
| 33 | 32 | Singleton | 3 / 3 | 3 | 3/3 | Ba cơ chế dùng chung có thật trong từng tiến trình hoặc trang. Không suy ba lớp Singleton. |
| 34 | — | MVC Architecture | — | — | — | Layered Architecture không phải dòng MVC. Xem phụ lục. |
| 35 | — | (trống) | — | — | — | — |
| 36 | — | Strategy | — | — | — | Không có hàng Strategy tương ứng. |
| 37 | 35 | Observer | 5 / 5 | — | 1/1 | Kiểm phát và nghe sự kiện pending-reviews-changed. Không coi mọi lần hỏi định kỳ là Observer. |
| 38 | 37 | Increment cuối | 6 / 5 | 5 | 5/6 | Năm phần có thể xác minh. Không có đầu mối demo công khai kèm tài khoản. |
| 39 | 38 | Traceability matrix | 1 / 1 | 1 | 52/52 | 52 ID của ma trận khớp O5. Đây là phép so mã, không phải 52 chức năng đã đạt. |
| 40 | 39 | Deployment Guide | 1 / 1 | 1 | 1/1 | Hướng dẫn đủ để dựng cục bộ sau khi điều chỉnh locale và cổng. |
| 41 | 40 | Source code + Build | 1 / 1 | 1 | 1/1 | Đã chạy từ source. Không cần biên dịch riêng frontend thuần. |
| 42 | 41 | Môi trường Deploy | 1 / 1 | 1 | 1/1 | Đã kiểm cả máy chủ web và API cục bộ. |
| 43 | 42 | DB + account | 1 / 1 | 1 | 1/1 | PostgreSQL riêng. Dữ liệu thử tách bản gốc và bản sửa. |
| 44 | 43 | Link demo + account | 1 / 0 | 0 | 0/1 | Kiểm mục demo. Có hướng dẫn cục bộ, không có liên kết demo công khai. |
| 45 | 44 | mức độ hoàn thành theo User Story / PBI | 52 / 52 | 52 | 3/5 | Đếm 52 Done. Mẫu ba US trao đồ và hai US thông báo như dòng 10. |
| 46 | 45 | Sprint 1 | 9 / 9 | 9 | — | Đếm 9 mã Done của Sprint 1, không suy nghiệm thu toàn bộ. |
| 47 | 46 | Sprint 2 | 22 / 22 | 22 | 3/3 | Đếm 22 mã Done. So PB42, PB48, PB49 với D01–D07 và chạy lại test nhóm. |
| 48 | 48 | Tổng hợp nhiệm vụ kỹ thuật | 105 / 104 | — | — | Không cộng số API, trang, tệp và bảng để suy tổng nhiệm vụ đã hoàn thành. |
| 49 | 49 | Xây dựng backend API | 44 / 44 | 44 | — | 45 thao tác OpenAPI gồm health, còn 44 thao tác nghiệp vụ. |
| 50 | 50 | Xây dựng giao diện UI | 14 / 14 | 14 | — | Trang đầu và 13 tệp HTML trong pages. |
| 51 | 51 | Thiết kế cơ sở dữ liệu | 7 / 7 | 7 | 7/7 | Bảy bảng khớp hai CSDL, 56 ràng buộc và 25 chỉ mục mỗi bản. |
| 52 | 52 | Viết tài liệu | 27 / 27 | 29 | — | Đếm toàn bộ Markdown được Git theo dõi. Nguồn khai 27. |
| 53 | 53 | Kiểm thử | 11 / 11 | 13 | — | 8 tệp test_*.py, 1 tệp hợp đồng mjs và 4 tệp cases_*.py. Nguồn khai 11. |
| 54 | 54 | Slide trình bày | 1 / 1 | 1 | 1/1 | O54 yêu cầu đăng nhập. Đã đối chiếu slide PDF 13 trang trong kho, PR #19. |
| 55 | 55 | Video demo | 1 / 1 | 1 | 4/4 | Một thư mục với bốn MP4. Đọc được 12 khung lấy mẫu cho mỗi tệp. |
| Ngoài mẫu | 28 | Layered Architecture | 9 / 9 | 9 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 29 | Repository | 8 / 8 | 8 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 30 | DTO (Data Transfer Object) | 10 / 10 | 10 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 31 | Dependency Injection | 3 / 3 | 3 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 33 | Facade | 9 / 9 | — | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 34 | Template Method | 4 / 4 | — | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 36 | State Machine | 3 / 3 | — | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 47 | Sprint 3 | 21 / 21 | 21 | 0/2 | Sprint 3 có 21 Done, ba To Do. US11.4 và US11.6 không đạt trên bản gốc. |
| Ngoài mẫu | 56 | Update | — | — | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 57 | Link github | — | — | — | Không có dòng riêng trong RR. |

### Phân bổ theo tám cột gốc

Bảng sau giữ thứ tự trong nguồn. Các ô trống vẫn trống trong Excel. Số ở cột người là số hoặc cờ do nhóm cung cấp. Không dùng để xếp hạng. Các ghi chú chứa thông tin truy cập đã được lược bỏ.

| Nguồn | RR | Nguyễn Việt Dũng | Lê Khánh Ngọc | Phạm Quang Duy | Nguyễn Vi Thái Sơn | Trần Khánh Huyền | Ngô Quang Bình | Nguyễn Hoàng Huy | Phạm Minh Tuấn |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 7 | — | — | — | — | 1 | — | — | — |
| 3 | 8 | — | — | — | — | 1 | — | — | — |
| 4 | 9 | — | — | — | — | 3 | — | — | — |
| 5 | 10 | 10 | 9 | 8 | 7 | 10 | 8 | — | — |
| 6 | 11 | — | — | — | — | — | 10 | — | — |
| 7 | 12 | — | — | — | — | — | — | — | — |
| 8 | 13 | — | — | 1 | — | — | — | — | — |
| 9 | 14 | — | — | 1 | — | — | — | — | — |
| 10 | 15 | — | — | 1 | — | — | — | — | — |
| 11 | 16 | — | — | 3 | — | — | — | — | — |
| 12 | 17 | — | — | 1 | — | — | — | — | — |
| 13 | 18 | — | — | 1 | — | — | — | — | — |
| 14 | 19 | — | — | 1 | — | — | — | — | — |
| 15 | 20 | — | — | — | — | — | — | — | — |
| 16 | 21 | — | 1 | — | — | — | — | — | — |
| 17 | 22 | — | 150 | — | — | — | — | — | — |
| 18 | 23 | — | 47 | — | — | — | — | — | — |
| 19 | 24 | 17 | 19 | — | 50 | 20 | — | — | — |
| 20 | 25 | 1 | 4 | — | — | — | — | — | — |
| 21 | 26 | — | 1 | — | — | — | — | — | — |
| 22 | 27 | — | 1 | — | — | — | — | — | — |
| 23 | 28 | 1 | 4 | — | — | — | — | — | — |
| 24 | 29 | — | 1 | — | 2 | — | — | — | — |
| 25 | 30 | — | 20 | — | 19 | — | — | — | — |
| 26 | 31 | — | 1 | — | — | — | — | — | — |
| 27 | 32 | — | — | — | — | — | — | — | — |
| 28 | — | 1 | 1 | — | 6 | — | 1 | — | — |
| 29 | — | 1 | 1 | — | 5 | — | 1 | — | — |
| 30 | — | 1 | 1 | — | 7 | — | 1 | — | — |
| 31 | — | 1 | — | — | 2 | — | — | — | — |
| 32 | 33 | — | — | — | 2 | — | 1 | — | — |
| 33 | — | 3 | 1 | — | — | 4 | 1 | — | — |
| 34 | — | 2 | 1 | — | — | 1 | — | — | — |
| 35 | 37 | — | 2 | 1 | — | 1 | 1 | — | — |
| 36 | — | — | — | — | 3 | — | — | — | — |
| 37 | 38 | 1 | — | — | — | — | — | — | — |
| 38 | 39 | 1 | — | — | — | — | — | — | — |
| 39 | 40 | 1 | — | — | — | — | — | — | — |
| 40 | 41 | 1 | — | — | — | — | — | — | — |
| 41 | 42 | 1 | — | — | — | — | — | — | — |
| 42 | 43 | 1 | — | — | — | — | — | — | — |
| 43 | 44 | — | — | — | — | — | — | — | — |
| 44 | 45 | — | — | — | — | — | — | — | — |
| 45 | 46 | 3 | — | — | — | — | — | — | — |
| 46 | 47 | — | — | — | — | — | — | — | — |
| 47 | — | 7 | — | — | — | — | — | — | — |
| 48 | 48 | — | — | — | — | — | — | — | — |
| 49 | 49 | 12 | 5 | — | 23 | — | 4 | — | — |
| 50 | 50 | 7 | 1 | — | — | 6 | — | — | — |
| 51 | 51 | — | — | 3 | 2 | — | 1 | — | — |
| 52 | 52 | 8 | 12 | 2 | 3 | 2 | — | — | — |
| 53 | 53 | 1 | 5 | — | 4 | 1 | — | — | — |
| 54 | 54 | — | — | — | 1 | — | — | — | 1 |
| 55 | 55 | — | — | 1 | — | — | — | — | — |
| 56 | — | — | — | — | — | — | — | — | — |
| 57 | — | — | — | — | — | — | — | — | — |

### Ghi chú và liên kết sản phẩm

Giữ cả địa chỉ nhúng lẫn địa chỉ hiện chữ khi hai mục khác nhau. Link Git bổ sung trỏ tới snapshot đã chạy. N3 của UR và O54 của DR chỉ là địa chỉ đối chiếu có giới hạn quyền.

| Dòng | Mục gốc | Ghi chú nhóm | Vị trí hoặc mô tả sản phẩm | Link |
| --- | --- | --- | --- | --- |
| 2 | Product Vision | Tầm nhìn: kết nối người có đồ dư với người cần trong cùng khu vực, miễn phí, trao nhận minh bạch và an toàn. Gồm vấn đề cần giải quyết, 3 nhóm người dùng (người cho, người nhận, quản trị viên), 4 giá trị cốt lõi (minh bạch, công bằng, riêng tư, đáng tin), 7 nhóm tính năng, so sánh với rao tặng trên mạng xã hội và lộ trình 52 US trong 3 sprint. | — | [O2](https://docs.google.com/document/d/1XSuAznfPJUfdfYmYs39lQhrEvuxPIY0oW3ZP2LHQGwQ/edit?usp=sharing) |
| 3 | Product Backlog | 14 feature (F1–F3 là hạng mục kỹ thuật: thiết kế UI, database, kết nối hệ thống), 55 US kèm tiêu chí chấp nhận, độ ưu tiên và story points, chia 3 sprint (27/10–15/12/2026). 52 US Done; Feature 13 Dashboard (US13.1–13.3) còn To Do. Xong 128/136 story points (94%). | — | [O3](https://docs.google.com/spreadsheets/d/1om9H5-n4ej3u9YbRDGf1C-hcABfVa9bC/edit?usp=sharing&ouid=106617631821153232702&rtpof=true&sd=true) |
| 4 | Sprint Backlogs | 3 sprint backlog, mỗi story chia task theo loại (thiết kế, frontend, backend, database, kiểm thử, tài liệu) kèm giờ ước lượng. Sprint 1 (27/10–11/11): 29/29 điểm, 36 task, 79 giờ, xong 100%. Sprint 2 (12/11–01/12): 44/44 điểm, 55 task, 87 giờ, xong 100%. Sprint 3 (02/12–15/12): 55/63 điểm, 61 task, còn 19/113 giờ (83%) do Feature 13 Dashboard chưa làm và sprint review, retrospective chưa xong. | — | [O4](https://docs.google.com/spreadsheets/d/1iioK575WmnmX-50lwyDLJyjeDtftz6Ya/edit?usp=sharing&ouid=106617631821153232702&rtpof=true&sd=true) |
| 5 | User Stories | 52 US: Sprint 1 có 9, Sprint 2 có 22, Sprint 3 có 21. Ma trận truy vết nối từng US tới API, trang và test (docs/increment/traceability-matrix.md). | — | [O5](https://docs.google.com/document/d/1t_YVwbHfHuaf9hwXUjZ0N-Is505V5H1A1_HzmA3Pjbo/edit?usp=sharing) |
| 6 | Prototype / Wireframe | 10 trang giao diện | — | [O6](https://docs.google.com/document/d/1gFlsWMSXqJJSj3JOpnHW78OSikk8OksU/edit?usp=drivesdk&ouid=106617631821153232702&rtpof=true&sd=true) |
| 7 | UML Diagrams | 6 sơ đồ dạng .drawio kèm ảnh PNG trong docs/UML_diagrams/. | docs/UML_diagrams/ Commit: 84f65a5 (commit trực tiếp) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/tree/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams) |
| 8 | Use Case Diagram | 22 use case (UC01–UC22) chia 5 nhóm: công khai, chức năng chung, cho đồ, xin nhận đồ, quản trị. | docs/UML_diagrams/01-use-case-diagram.drawio; docs/UML_diagrams/images/01-use-case-diagram.png Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/01-use-case-diagram.drawio) |
| 9 | Activity Diagram | Luồng đăng bài → xin nhận → xét duyệt → bàn giao → đánh giá 2 chiều, chia 3 làn: chủ bài, hệ thống, người xin nhận. | docs/UML_diagrams/02-activity-diagram.drawio; docs/UML_diagrams/images/02-activity-diagram.png Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/02-activity-diagram.drawio) |
| 10 | Class Diagram | Các lớp lõi (Settings, db, security, ApiError, CamelModel), 8 module service và mô hình dữ liệu 7 bảng. | docs/UML_diagrams/03-class-diagram.drawio; docs/UML_diagrams/images/03-class-diagram.png Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/03-class-diagram.drawio) |
| 11 | Sequence Diagram | 3 sơ đồ: 4A trao nhận đồ (F8–F10), 4B đánh giá và thông báo, 4C quản trị. | docs/UML_diagrams/04-sequence-diagram.drawio; docs/UML_diagrams/images/04A-, 04B-, 04C-sequence-diagram.png Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/04-sequence-diagram.drawio) |
| 12 | Component Diagram | Frontend, backend FastAPI với 9 router và database PostgreSQL. | docs/UML_diagrams/05-component-diagram.drawio; docs/UML_diagrams/images/05-component-diagram.png Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/05-component-diagram.drawio) |
| 13 | Deployment Diagram | Trình duyệt, máy chạy ứng dụng (frontend :5500, backend :3000), Supabase PostgreSQL và CI GitHub Actions. | docs/UML_diagrams/06-deployment-diagram.drawio; docs/UML_diagrams/images/06-deployment-diagram.png Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/06-deployment-diagram.drawio) |
| 14 | Database ERD | ERD Crow's Foot 7 bảng với khóa chính, khóa ngoại, ràng buộc (07-database-erd.drawio, .png); data-design.md mô tả thay đổi schema qua 3 sprint. | docs/database_ERD/07-database-erd.drawio; docs/database_ERD/07-database-erd.png; docs/database_ERD/data-design.md Commit: 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/database_ERD/07-database-erd.drawio) |
| 15 | Test | — | — | — |
| 16 | Test plan | Kế hoạch kiểm thử toàn hệ thống Sprint 1–3 (52 user story): phạm vi, cách kiểm thử, môi trường, tiêu chí, rủi ro. | tests/README.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/README.md) |
| 17 | Functional test case | 150 ca chức năng, phân quyền, bảo mật, ràng buộc DB, E2E. Chạy tự động, đạt 150/150. | tests/cases/02-system-test-cases.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/02-system-test-cases.md) |
| 18 | UI test case | 47 ca giao diện chạy tay trên trình duyệt, đạt 46/47. | tests/cases/01-ui-test-cases.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/01-ui-test-cases.md) |
| 19 | Integration test case | 78 ca pytest backend, 8 ca ràng buộc database, 20 ca hợp đồng API frontend. Đạt 106/106. | tests/cases/03-integration-test-cases.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/03-integration-test-cases.md) |
| 20 | Test scenario | 4 kịch bản E2E: trao tặng trọn vẹn, người nhận bỏ cuộc, kiểm duyệt bài, khóa tài khoản. Kịch bản demo 12 bước (docs/increment/demo.md). | tests/cases/02-system-test-cases.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/02-system-test-cases.md) |
| 21 | Test data | Tài khoản và bài đăng mẫu, dữ liệu biên, dữ liệu tự sinh trên schema tạm. | tests/data/README.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/data/README.md) |
| 22 | Báo cáo kiểm thử | 310 ca (hệ thống, pytest, frontend, giao diện), đạt 310 | tests/report/README.md | [O22](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/README.md) · [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/README.md) |
| 23 | Test execution report | 4 file kết quả thực thi: README.md (tổng hợp, đối chiếu tiêu chí kết thúc, độ phủ 52/52 user story); 02-system-test-results.md test hệ thống 155/155; 03-ui-test-results.md test giao diện 48/48; 04-automated-suites.md pytest 87/87 và hợp đồng API frontend 20/20. Tổng 310/310 ca đạt (100%). Cả 4 file do Le Khanh Ngoc lập ở vòng 1; Thái Sơn cập nhật cả 4 ở vòng 2 (chạy lại toàn bộ sau khi sửa lỗi, 17 ca giao diện chạy tự động bằng Playwright). | tests/report/README.md; 02-system-test-results.md; 03-ui-test-results.md; 04-automated-suites.md  Commit: fae56d7, 14e1364, e8850ee, 27dae16 (PR #16); 6d3fb41, bf9b238 (PR #18) | [O23](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/README.md) · [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/README.md) |
| 24 | Bug report | 01-bug-report.md: 3 lỗi mức Trung bình, đều đã sửa, kiểm lại đạt và đã đóng (merge PR #18). BUG-01 số lượt chờ đánh giá trên menu không cập nhật sau khi bàn giao (Le Khanh Ngoc phát hiện, Hoàng Huy sửa); BUG-02 giờ hẹn trong thông báo lệch 7 tiếng khi server chạy giờ UTC; BUG-03 hết phiên đăng nhập có lúc bị đưa về trang chủ, không báo hết phiên (BUG-02, BUG-03 do Thái Sơn phát hiện và sửa). Mỗi lỗi có bước tái hiện, nguyên nhân, cách sửa, bằng chứng trước/sau khi sửa. Kèm 6 ghi nhận OBS-01..06. Số đóng góp tính theo người phát hiện lỗi. | tests/report/01-bug-report.md  Commit: 7fa23bd (PR #16); a93b0ed, 3b33a17, 405671e, 6d3fb41 (PR #18) | [O24](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/01-bug-report.md) · [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/01-bug-report.md) |
| 25 | Evidence | 39 file bằng chứng trong tests/report/evidence/: 34 ảnh chụp màn hình đặt tên theo mã ca (19 ảnh vòng 1, 15 ảnh vòng 2, có ảnh trước/sau khi sửa từng lỗi) và 5 nhật ký chạy: test hệ thống (1103 lời gọi API), pytest, test frontend, pytest BUG-02 trước/sau khi sửa, 5 lần chạy giao diện bằng Playwright. Kèm 7 file script để chạy lại ca giao diện (evidence/ui-scripts/, không tính vào số lượng). | tests/report/evidence/; evidence/ui/; evidence/ui-scripts/  Commit: fae56d7, 14e1364 (PR #16); 6d3fb41 (PR #18) | [O25](https://github.com/DevVoid-echoi/group_8_software_engineering/tree/main/tests/report/evidence) · [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/tree/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence) |
| 26 | Regression checklist | 05-regression-checklist.md: A bộ tự động bắt buộc (CI trên PR, pytest, test frontend, test hệ thống, dựng lại schema), B chọn nhóm chạy lại theo phần code đã sửa, C kiểm nhanh trước demo, D kiểm riêng từng lỗi đã sửa, E không được quên, F nhật ký các lần dùng. Lần 1 (Thái Sơn, 13–14/12/2026, PR #18): A, B, D, E đạt hết; C để dành cho buổi demo. | tests/report/05-regression-checklist.md  Commit: 185079c (PR #16), 19fe293 (PR #17); 6d3fb41, bf9b238 (PR #18) | [O26](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/05-regression-checklist.md) · [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/05-regression-checklist.md) |
| 27 | Design pattern | 9 mẫu thiết kế có thật trong code (backend FastAPI, frontend JS thuần, database PostgreSQL). Mỗi mẫu ghi rõ là gì, dùng ở đâu, làm gì, vì sao dùng và hạn chế trong một tài liệu chung. 5 mẫu của file mẫu chỉ là ví dụ: MVC được thay bằng Layered Architecture, Strategy được tính trong Template Method. Cột thành viên tính theo người viết đoạn code đó lần đầu trong git. | — | [O27](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) |
| 28 | Layered Architecture | 9 module backend (auth, users, categories, posts, receive_requests, handovers, notifications, reviews, admin) đều chia router.py (nhận request) → service.py (luật nghiệp vụ, transaction) → repository.py (SQL), kèm schemas.py (khuôn dữ liệu). Thay cho MVC vì backend chỉ trả JSON. Vì sao dùng: mỗi lần sửa gọn trong một lớp (BUG-02 chỉ sửa service), luật nghiệp vụ nằm một chỗ, cả nhóm cùng một khung nên dễ đọc code của nhau. | — | [O28](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O28 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#1-layered-architecture) |
| 29 | Repository | 8 file repository.py gom toàn bộ SQL (psycopg, không dùng ORM); service chỉ gọi hàm như get, lock, set_status. Vì sao dùng: câu SQL dài chỉ viết một lần; tham số luôn truyền qua %s nên chặn SQL injection ở một chỗ; khóa dòng FOR UPDATE gói trong lock(); password_hash chỉ được trả ở get_login_row. Hạn chế: còn 1 câu SELECT trong handovers/service.py chưa chuyển vào repository. | — | [O29](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O29 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#2-repository) |
| 30 | DTO (Data Transfer Object) | Model Pydantic trong 10 file schemas.py: model request kiểm dữ liệu gửi lên, response_model lọc dữ liệu trả về, CamelModel đổi snake_case ↔ camelCase, ListQuery và paged() thống nhất phân trang. Vì sao dùng: dữ liệu sai bị chặn trước khi vào service, lỗi trả đúng format spec 8.3 theo từng ô, không lộ cột không được phép trả. | — | [O30](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O30 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#3-dto-data-transfer-object) |
| 31 | Dependency Injection | FastAPI Depends: get_conn (mượn và trả kết nối DB), get_current_user (đọc JWT, đọc user từ DB, chặn tài khoản bị khóa), require_admin (gắn một lần cho cả /api/admin). Vì sao dùng: kiểm tra đăng nhập viết một lần cho 44 API; kết nối luôn được trả về pool kể cả khi lỗi; quyền và trạng thái khóa đọc từ DB nên có hiệu lực ngay với token cũ. | — | [O31](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O31 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#4-dependency-injection) |
| 32 | Singleton | get_settings() có @lru_cache đọc tệp cấu hình một lần; _pool là một pool kết nối dùng chung cho cả backend (tối đa 5, đồng thời là mẫu Object Pool); pollTimer giữ đúng một bộ hẹn giờ hỏi thông báo mỗi 30 giây. Vì sao dùng: Supabase gói miễn phí giới hạn số kết nối và mở kết nối mới chậm; header vẽ lại nhiều lần không làm tăng số lần gọi API. | — | [O32](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O32 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#5-singleton) |
| 33 | Facade | js/api/client.js request() gộp mọi bước gọi backend: địa chỉ, header, token, fetch, đọc JSON, đổi lỗi thành ApiError theo spec 8.3, xử lý 401 và tài khoản bị khóa; 8 module API bọc tiếp thành hàm nghiệp vụ như completeHandover(id). Vì sao dùng: trang chỉ lo giao diện, quy ước của API xử lý ở một chỗ. Hạn chế: notifications.js chưa đi qua client.js. | — | [O33](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O33 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#6-facade) |
| 34 | Template Method | 3 khung danh sách pagedList, localPagedList, filteredList (đang tải, bỏ kết quả cũ, danh sách trống, phân trang, nút Thử lại) và khung thao tác quản trị moderate (xác nhận, lý do, gọi API, báo kết quả, xử lý 409). Chỗ dùng chỉ truyền load, render, action. Vì sao dùng: 10 trang và thành phần có danh sách chạy giống nhau, sửa lỗi ở một chỗ. | — | [O34](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O34 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#7-template-method) |
| 35 | Observer | notify() báo cho người liên quan ở 10 loại sự kiện, chuông trên header hỏi số chưa đọc mỗi 30 giây; trigger update_updated_at_column tự ghi giờ sửa khi UPDATE; callback onDone, onLoaded, onSaved báo cho trang khi hộp thoại, danh sách, form xong việc. Vì sao dùng: bên phát không phụ thuộc bên nghe; thông báo ghi cùng transaction nên không có thông báo ma. Hạn chế: chưa có event bus, frontend hỏi lại mỗi 30 giây chứ chưa dùng WebSocket. | — | [O35](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O35 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#8-observer) |
| 36 | State Machine | Bài đăng available → reserved → given (hủy bàn giao thì về available); yêu cầu pending → accepted, rejected hoặc cancelled; bàn giao pending → completed hoặc cancelled. Giữ đúng bằng 3 lớp: không cho sửa status trực tiếp (409); mỗi bước chuyển là một hàm service có transaction và khóa dòng FOR UPDATE; database chặn lần cuối bằng CHECK, index duy nhất có điều kiện, trigger trg_reviews_rules. Vì sao dùng: hai người bấm cùng lúc cũng không thể hứa một món đồ cho hai người. | — | [O36](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) · [O36 hiển thị](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md#9-state-machine) |
| 37 | Increment cuối | Hồ sơ Increment cuối trong docs/increment/: 6 tài liệu theo 6 mục con + CI GitHub Actions. Số liệu kiểm tra trên main tại 1a967d3 (78/78 test backend, 20/20 kiểm tra frontend đạt). Chưa có link chạy công khai. | docs/increment/README.md; .github/workflows/ci.yml Commit: ab9aee7, a6427d3, e530da9, 31c457b (PR #14, merge 2326ba2) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/README.md) |
| 38 | Traceability matrix | Ma trận 52 US (Sprint 1: 9, Sprint 2: 22, Sprint 3: 21) → API → hàm backend → trang frontend → test tự động. 44/52 US có test tự động; 8 US thông báo (US11.1–11.8) chưa có test riêng. | docs/increment/traceability-matrix.md Commit: ab9aee7 (PR #14) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/traceability-matrix.md) |
| 39 | Deployment Guide | Dựng hệ thống từ đầu: database Supabase/PostgreSQL (init.sql hoặc migration Sprint 2–3), backend/tệp cấu hình, start.sh / start.bat, seed_demo, kiểm tra sau triển khai, xử lý lỗi thường gặp, các bước đưa lên Internet. | docs/increment/deployment-guide.md; README.md Commit: ab9aee7, a6427d3, e530da9 (PR #14) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/deployment-guide.md) |
| 40 | Source code + Build | Frontend HTML/CSS/JS thuần + backend FastAPI (44 API) + PostgreSQL. Không có bước biên dịch; build = cài requirements.txt rồi chạy test: 78/78 test backend, 20/20 kiểm tra frontend đạt. CI GitHub Actions chạy cả hai bộ test mỗi lần push và pull request. | docs/increment/source-and-build.md; .github/workflows/ci.yml; backend/requirements.txt Commit: ab9aee7, a6427d3 (PR #14) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/source-and-build.md) |
| 41 | Môi trường Deploy | Chạy trên máy: frontend cổng 5500, backend cổng 3000, database Supabase (SSL, cổng 5432); test chạy trên schema tạm pytest_…; CI chạy trên PostgreSQL 16 tạm của GitHub. Chưa có môi trường công khai. | docs/increment/deploy-environment.md; backend/mẫu cấu hình Commit: ab9aee7, 31c457b (PR #14) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/deploy-environment.md) |
| 42 | DB + account | Bảy bảng trong init.sql và migration. Nhóm mô tả bốn tài khoản mẫu. Đã lược thông tin đăng nhập. | Xem hướng dẫn triển khai trong kho. Đã lược thông tin truy cập. | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/database-and-accounts.md) |
| 43 | Link demo + account | Nhóm chưa cung cấp địa chỉ chạy công khai. demo.md mô tả hai dịch vụ cục bộ. Đã lược thông tin đăng nhập. | Xem hướng dẫn triển khai trong kho. Đã lược thông tin truy cập. | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/demo.md) · [Kho](https://github.com/DevVoid-echoi/group_8_software_engineering) |
| 44 | mức độ hoàn thành theo User Story / PBI | — | — | — |
| 45 | Sprint 1 | 9 US (US01–US09): tài khoản và bài đăng. | docs/increment/traceability-matrix.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/traceability-matrix.md) |
| 46 | Sprint 2 | 22 US: F6 hồ sơ, F7 tìm kiếm, F8 yêu cầu nhận đồ, F9 xét duyệt, F10 bàn giao. | docs/increment/traceability-matrix.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/traceability-matrix.md) |
| 47 | Sprint 3 | 21 US: F11 thông báo (9), F12 đánh giá (5), F14 quản trị (7). | docs/increment/traceability-matrix.md | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/traceability-matrix.md) |
| 48 | Tổng hợp nhiệm vụ kỹ thuật | — | — | — |
| 49 | Xây dựng backend API | 44 API trong 9 router, cộng /api/health. Đặc tả ở apispec.md; thử API ở /docs. | apispec.md; backend/app/*/router.py Commit: 17c3697 (PR #3), e818fdf (PR #9), c31de31 (PR #11), 13869a1 (PR #12), 22e2746 (PR #13) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/apispec.md) |
| 50 | Xây dựng giao diện UI | index.html và 13 trang trong frontend/pages/. | frontend/index.html; frontend/pages/ Commit: 570f207 (PR #1), bda0983 (PR #4), 2bd16c6 (PR #7), 12e518e (PR #12), 7f61eb8 (PR #13) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/frontend/index.html) |
| 51 | Thiết kế cơ sở dữ liệu | 7 bảng PostgreSQL: users, categories, posts, receive_requests, handovers, notifications, reviews. Dựng bằng database/init.sql hoặc 3 file migration. | database/schema.sql; database/init.sql; database/migrations/ Commit: ea33588 (PR #2), e818fdf (PR #9), c31de31 (PR #11), 54cc9ab (PR #12), 457ce17 (PR #13) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/schema.sql) |
| 52 | Viết tài liệu | 27 file .md: README, apispec.md, tài liệu trong docs/ (API, thiết kế dữ liệu, Increment cuối) và tests/ (kế hoạch, test case, báo cáo). | README.md; apispec.md; docs/; tests/ Commit: 0aa040e (PR #1), 2bd16c6 (PR #7), e818fdf (PR #9), 235ed5f (PR #13), ab9aee7 (PR #14), 3b768d4 (PR #16), 84f65a5 | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/README.md) |
| 53 | Kiểm thử | 6 file pytest (backend/tests/), 1 file test frontend (api-contract.test.mjs), 4 file test case hệ thống (tests/system/cases_*.py). | backend/tests/; frontend/posts/tests/api-contract.test.mjs; tests/system/ Commit: 17c3697 (PR #3), bda0983 (PR #4), e818fdf (PR #9), 13869a1 (PR #12), 6e41cb1 (PR #13), 9da83ae (PR #16) | [Git](https://github.com/DevVoid-echoi/group_8_software_engineering/tree/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/backend/tests) |
| 54 | Slide trình bày | — | Slides | [O54](https://claude.ai/chat/46afcaca-7ab4-4a8f-964e-3e2a5edb4737?artifact=619abfa1-155b-4539-9e2d-4f1bd7a3191e&frame_layout=expanded&frame_chat=away) |
| 55 | Video demo | — | Video demo | [O55](https://drive.google.com/drive/folders/1l1Px6rEYsGlx0Ly0G81ZWSu6H4tLPvh1?usp=sharing) |
| 56 | Update | Sửa lại mục Prototype/Wireframe, sửa lại phần đóng góp trong mục sprint backlog | Prototype | [O56](https://drive.google.com/drive/folders/1WJPz1NxRJH2YAOg29XGVIWxlezDMiJ5h) |
| 57 | Link github | — | — | [O57](https://github.com/DevVoid-echoi/group_8_software_engineering) |
