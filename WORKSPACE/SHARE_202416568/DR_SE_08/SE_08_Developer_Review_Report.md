# Developer Review · SE_08 · Cho & Nhận

**SE_02 · Hồ sơ 202416568 · Bản minh chứng đã lọc**  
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

Cột J18 của bảng liên kết lớp để trống. Đã kiểm thư mục nhóm, các tab checklist, nhánh, tag, release, lịch sử và tài liệu triển khai. Kiểm lại ngày 27/12 lúc 10:18 cho thấy SHA ở đầu nhánh chính không đổi, không có tag. Nội dung ba tệp checklist và hướng dẫn lớp có cùng SHA-256 với lần tải đầu.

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

## DR01 · Dựng, chạy và đối chứng

Môi trường Windows, Python 3.12.10, pytest 9.2.0, FastAPI 0.162.7, Uvicorn 0.54.0, psycopg 3.3.9, Node.js 26.13.1, npm 11.20.0, PostgreSQL 16.16 và Chrome 159.0.8154.113 ở chế độ không hiển thị. Dùng mã HTML, CSS và ES Modules tĩnh, không có bước đóng gói frontend riêng. Cài Python trong môi trường ảo rồi khởi động ASGI và kiểm các trang bằng HTTP.

| Mục | Thiết lập đã kiểm |
| --- | --- |
| Dữ liệu | Cụm riêng trên cổng 56568. Tạo hai CSDL UTF-8 với ICU vi-VN. Nạp database/init.sql. Bộ kiểm thử hệ thống có schema cách ly. |
| Dịch vụ | API và web gốc ở 46569 và 46570, bản sửa ở 46571 và 46572. Máy chủ tĩnh đổi địa chỉ API trong phản hồi cấu hình. Tệp nguồn trên đĩa giữ nguyên. |
| Kiểm tra chạy | API và trang web của cả hai bản trả HTTP 200. D01–D05 xác nhận tạo bài, yêu cầu, chọn người, đặt lịch, hoàn tất và đối soát lịch sử. |
| Sai khác môi trường | Locale C so tên hàng tiếng Việt sai khi đổi chữ hoa thường. POST-11 trượt, bộ hệ thống đạt 154/155. Lượt pytest đầu còn ba lỗi gồm hai phép kiểm CORS. Lượt kế dùng chuỗi CORS sai JSON, dừng khi đọc cấu hình. |
| Khắc phục | ICU vi-VN cho phép so Áo khoác và ÁO KHOÁC đúng. Truyền danh sách origin dạng JSON hợp lệ theo bộ test cho cổng 5500 trong riêng tiến trình kiểm. Dịch vụ web vẫn dùng cổng đã tách. Hai cảnh báo phụ thuộc của pytest được giữ trong log. |

Các lệnh chính gồm uv venv và uv pip install với backend/requirements.txt, chạy Uvicorn cho app.main:app, máy chủ tĩnh cho frontend, npm run test:posts, python -m pytest -p no:cacheprovider -v --tb=short và trình chạy tests/system/run_system_tests.py. Nhật ký HTTP đã lọc tại [B-HTTP](https://drive.google.com/file/d/1073oGwjDV_MxUP5O3YRarnn4jCgVoUz8/view) · [F-HTTP](https://drive.google.com/file/d/1pyePWsTso4ebohJPm35nQ8Yfhb1f1KhT/view).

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
| F | 16 | 16 | PR #1, #12, #14. Chức năng tài khoản, quản trị và tài liệu Increment. Hai tên tác giả khớp bí danh được khai. |
| G | 31 | 31 | PR #13, #16, #17. Đánh giá, kiểm thử hệ thống và đối chiếu hồi quy. |
| H | 2 | 2 | ea33588 sửa CSDL, 84f65a5 thêm UML và ERD. Tác giả commit con có thể khác người mở PR #2. |
| I | 5 | 12 | PR #3, #9, #18, #20. API, dữ liệu, sửa lỗi và tài liệu. Cần chốt mốc đếm hoặc cách lọc trước khi giải thích phần lệch. |
| J | 7 | 7 | PR #4, #7, #8, #10. Danh sách bài, bàn giao, hồ sơ và hợp đồng API. |
| K | 2 | 2 | PR #11 và cấu hình giao diện. Gộp hai biến thể tên theo khai báo trong tab đóng góp. |
| L | — | 1* | a93b0ed sửa số chờ đánh giá, có trong lịch sử #18. Không tính #15 là đã gộp. |
| M | — | 1* | 8297117 bổ sung slide trong PR #19. Dấu vết tệp không xác định số giờ làm. |

Dấu * chỉ tương ứng dự kiến theo tên tác giả hoặc tài khoản và tệp. Thiếu dòng tự khai của hai người nên chưa đủ căn cứ chốt chủ thể hoặc mức công sức. Không dùng số lần bấm merge để thay người làm hoặc người review.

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

## Giới hạn và việc cần xác minh

Cần đối chiếu mốc bàn giao, hai hướng dẫn riêng cho HD-DR05 và HD-DR09, cùng tài liệu O54 yêu cầu đăng nhập. Sau khi xác nhận V2, cần so cây mã, áp dụng lại phép thử trước và sau nếu có thay đổi. Chưa có phản hồi của nhóm. Cột L để trống.

**Cách đối chiếu ID.** Mã gồm MSSV, Subtask ID ở cột C và số thứ tự bằng dòng Findings trừ 6, viết đủ hai chữ số. Cột G của Review Record và các mục bên trên ghi rõ mã để tra ngược. Mẫu Excel dùng hàm đặc thù Google Sheets qua `__xludf.DUMMYFUNCTION`. Khi tính lại, tiêu đề có thể thiếu tên nhóm, A của Findings có thể trống và E của Review Record có thể hiện dấu gạch dù có lỗi. Vẫn giữ công thức gốc. Các ID trong văn bản là kết quả đối chiếu quy tắc, chưa xác nhận qua bản Sheets cá nhân.

Xem [thư mục minh chứng DR_SE_08](https://drive.google.com/drive/folders/1_X0dh34DBiIuuhY6Zcpxr1z6DkRaAErA) và [thư mục danh mục](https://drive.google.com/drive/folders/1m4sTf6fwy9N-LhVYYQ2q1Ifh9w5bmboi).

## Đối chiếu checklist với RR

Nguồn là checklist của nhóm. Số trước dấu gạch chéo ở cột “Yêu cầu / xong” là số lượng yêu cầu. Cột kế là số reviewer đếm lại. Mẫu ghi số đạt trên số đã kiểm theo đơn vị nêu ở từng hàng. Dấu gạch ngang biểu thị chưa kiểm hoặc không áp dụng. Hàng 35 để trống theo mẫu. Các hàng có đơn vị khác nhau nên không cộng thành một tỷ lệ chung.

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

Bản chia sẻ lược họ tên, tài khoản, phân bổ cá nhân, địa chỉ cần đăng nhập và tệp nguồn nội bộ. Bảng tám người và các địa chỉ đối chiếu được giữ trong bản cục bộ.
