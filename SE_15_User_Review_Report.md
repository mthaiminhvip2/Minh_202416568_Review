# User Review · SE_15 · DeliveryHub

**Trần Thái Minh · MSSV 202416568 · SE_02 · UR SE_15 · DR SE_08**  
IT3180 · Lớp 172880 · 27/12/2026 · giờ Việt Nam (UTC+7)

Các phép đo dưới đây do tác nhân hỗ trợ thực hiện trong môi trường thử cô lập. Sinh viên cần tự tái hiện, giải thích kết quả và tự nộp RR. Chưa có xác nhận sinh viên đã kiểm trực tiếp.

## Kết luận nghiệm thu trên bản khảo sát

**Chưa đề nghị nghiệm thu trọn luồng tại quầy.** Quản lý đã điều phối được ba đơn, còn nhân viên trạm không chọn được người giao. Bốn sai lệch khi nhập đơn ảnh hưởng trực tiếp đến cước hoặc khoản thu hộ. Cần ưu tiên sửa bước tính và xác nhận tiền, sau đó kiểm lại phân quyền điều phối, lịch sử tra cứu và hướng dẫn nhập kho.

| Phạm vi | Kết quả | Căn cứ |
| --- | --- | --- |
| Nghiệm thu | 3/7 US đạt trong phạm vi mẫu, 10/15 AC đạt | Bốn phân hệ F03–F06. Có năm AC không đạt. |
| Thử độc lập | 57 lượt, loại U38. Còn 41 PASS và 15 FAIL trên 56 phép đo hợp lệ. | [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) · [U-SUPP](https://drive.google.com/file/d/1HyipSZf2tWmk7pr8VKw_0FIDv9nVfM2W/view) · [U-HTTP](https://drive.google.com/file/d/1EYIVm8_dJx6cpqGdv_z3K9LEMWsw6Smt/view) |
| Kiểm thử của nhóm | 144/144 ca nội bộ và 15/15 ca E2E chạy lại đạt. | [U-SUITES](https://drive.google.com/file/d/1teZpEmMZ3Mzj9rYDvw9O_azn32cwJg-7/view) |
| Sai lệch | 8 Finding ID trên snapshot, 3 thay đổi lịch sử được kiểm lại. | Chưa thể xác nhận số lỗi mới của V2 hay lỗi tồn đọng từ V1. |

## Phạm vi và nguồn kiểm tra

Phân công ở dòng 15 bảng lớp khớp Định danh!A13 của [mẫu RR](https://docs.google.com/spreadsheets/d/1dColpzZAImzJr6DfYBqeHf_qmDTK0fMxehGuweaL5bc/edit). Căn cứ đánh giá gồm Context v4, REVIEW_TTM_v4, [hướng dẫn giảng viên](https://docs.google.com/document/d/1Th31pCUD_C3ojJhbYKCHD8w8RVzZA4KC/edit) và các ô hướng dẫn trong mẫu. Liên kết đích Nhóm 2 chỉ dùng để đồng bộ khi có quyền ghi.

Cột J14 của bảng liên kết lớp để trống. Đã kiểm thư mục nhóm, các tab checklist, nhánh, tag, release, lịch sử và tài liệu triển khai. Kiểm lại ngày 27/12 lúc 11:58 cho thấy SHA ở đầu nhánh chính không đổi, không có tag. Nội dung ba tệp checklist và hướng dẫn lớp có cùng SHA-256 với lần tải đầu.

**V1 — NOT PROVIDED. V2 — AMBIGUOUS.** Chưa có căn cứ ghép bản bàn giao với commit ở từng mốc. Các trạng thái PASS và FAIL chỉ áp dụng cho mã đã chạy. Việc gắn nhãn V2_CURRENT, V2_REGRESSION, PRE_EXISTING_ORIGIN_UNKNOWN và các nhãn V1 còn chờ xác nhận. Các phép kiểm lịch sử được tách khỏi số lỗi mới có thể tính điểm.

Ngày 27/12/2026, tác nhân hỗ trợ chạy bản sao của nhánh main tại [d6f3af68643c34ee9f697c58c4248b593ebc7238](https://github.com/love2206nm/IT3180_Project/commit/d6f3af68643c34ee9f697c58c4248b593ebc7238). Git ghi thời điểm commit là 00:08:33 ngày 15/12/2026. Bản cuối Sprint 3 trong PR #13 có commit [12d92332f5b4ca3a81aa4ec738b539dc47972949](https://github.com/love2206nm/IT3180_Project/commit/12d92332f5b4ca3a81aa4ec738b539dc47972949). [CI #58](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) thành công ở [124159d3c20c32dbb40adfafe7fddf1a668d56c0](https://github.com/love2206nm/IT3180_Project/commit/124159d3c20c32dbb40adfafe7fddf1a668d56c0). So hai cây mã cuối chỉ thấy tài liệu Product Vision được bổ sung. CI không thay thế 15 ca E2E chạy cục bộ. Đầu mối Render phản hồi, chưa có thông tin định danh bản triển khai nên không tạo đơn trên website đó.

Nguồn chính gồm [Product Vision 1.0](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/product-vision.md), [đặc tả F01–F07](https://github.com/love2206nm/IT3180_Project/tree/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs), [ma trận truy vết](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/traceability-matrix.md), [use case](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/use_cases.md), [prototype](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/prototype-wireframe.html), [thiết kế dữ liệu](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/database_design.md), [slide Sprint 3](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/presentation/Sprint3_Final_DeliveryHub_Report.pptx). Đã kiểm tra thêm slide Sprint 2, sơ đồ hoạt động N8 và O8 cho UC09, 10, 15, 16, 17, 18, 22, 23, sơ đồ lớp N9, video N51 và báo cáo CI. O9 trùng sơ đồ hoạt động N8. Không dùng O9 làm bằng chứng lớp.

Checklist 172880_SE_15_Checklist.xlsx có ba tab. Dùng Checklist cho phép đếm, Commits & PRs và Thành viên & Đóng góp cho dấu vết. N2 dẫn đến đặc tả theo tính năng. N3 bị SharePoint từ chối nên chưa thể so mức ưu tiên, lịch Sprint và trạng thái từng PBI từ bảng đó. N22 dẫn CI, chưa tìm thấy danh sách Bug ID riêng.

### Đối chiếu với hạn nộp sản phẩm nhóm

Giảng viên thông báo hạn giao sản phẩm nhóm là 23:59 ngày 14/12/2026 trên Teams, kênh General, bài 1796093901396. Ngày 27/12 lúc 12:04–12:06, tác nhân kiểm tra bảng Excel trực tuyến từ bài 1797300370014. Phân công dòng 15 trùng với mẫu RR. Trong trang liên kết GitHub, J14 thuộc cột V2 sau 14.12 vẫn trống.

Trên nhánh chính, commit cuối trước hạn theo giờ Git ghi nhận là bản chạy CI #58 lúc 23:24:17. Cả **465/465 đường dẫn** ở mốc này giữ nguyên kiểu tệp, chế độ và mã đối tượng Git trên bản khảo sát. Đường dẫn thứ 466 là `docs/product-vision.md`, thêm lúc 00:08:33 ngày 15/12. Có thể dùng tài liệu này để phân tích yêu cầu, nhưng chưa chứng minh được nhóm đã nộp nó trước hạn.

Nhánh `sprint3/final-submission` dừng từ 29/11 ở `650d1e88781126b7ee93a91351348f60f71e9deb`. Có 14 đường dẫn khác bản khảo sát. Tin nhắc của lớp ngày 21/12 (1797843535839) chỉ yêu cầu thêm tab v2 khi sửa checklist sau khi nộp. Workbook SE_15 không có tab như vậy. Tên nhánh, giờ commit và số tab đều chưa xác định được mã đã nộp.

## UR01 · Từ nhu cầu đến tiêu chí

Product Vision yêu cầu truy vết từng lần bàn giao, phân công theo trạm, thu đúng COD và cho khách xem hành trình an toàn. Đếm trong bảy tệp được 26 US, 58 AC, 58 TC. Chọn bảy US để theo cùng bưu kiện từ quầy đến đối soát và tra cứu.

| Phân hệ | US đã chọn | Giá trị cần kiểm | Điểm cần làm rõ |
| --- | --- | --- | --- |
| [F03 · Quầy](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F03-order-management.md) | US-03.01, US-03.02 | Định phí, phát hành đúng và tra lại đơn trong đúng phạm vi. | BR-03.01.04 quy định làm tròn số bậc. Cần nêu rõ thứ tự làm tròn khối lượng và kiểm trần sau khi tự tính. |
| [F04 · Điều phối](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F04-shipment-operations.md) | US-04.01, US-04.02, US-04.03 | Nhập trạm, gán đúng người và ghi bằng chứng giao. | BR-03.01.05 đặt sẵn AT_HUB khi có trạm. AC-04.01.01 chỉ yêu cầu chưa kết thúc, còn slide 17 lại yêu cầu quét ngay sau tạo. |
| [F05 · COD](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F05-cod-and-reporting.md) | US-05.02 | Giữ chi tiết thu, từ chối và lập lại đúng phiên. | Phân biệt chặn ghi trùng với lọc trước khi chọn. Slide 8 yêu cầu loại đơn đã thu, đồng thời cho nộp lại sau từ chối. |
| [F06 · Khách](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F06-public-tracking.md) | US-06.01 | Hiển thị tiến độ và che thông tin người nhận. | BR-06.01.03 cần chỉ rõ chiều hiển thị và nhãn dành cho mốc thời gian lớn nhất. |

### Đối chiếu cam kết Sprint với ca kiểm

H14 trong bảng lớp nêu điều phối và vận hành. Slide Sprint 2 trang 6–7 và 11 mô tả UC15–UC20. UC16 cho phép nhân viên và quản lý điều phối. Đúng cặp vai đó cho kết quả khác nhau ở U17, U18 và U43. Slide Sprint 3 trang 16–17 vẫn giao bước này cho nhân viên. Không thể dùng kết quả đạt ở vai quản lý thay cho nhân viên.

I14 nêu đối soát tiền và tra cứu. Đối chiếu trang 8 của Sprint 3 với U33–U36 và U53–U57, trang 9 với U25–U27 và U30–U32. Máy chủ chặn nộp trùng nhưng giao diện cộng sai. Thông tin người nhận được che nhưng nhãn thời gian lại sai.

Trang 16 còn nêu 103/103 kịch bản. Trên bản khảo sát, bộ nội bộ và E2E có tổng cộng 159 ca. So với nhánh Sprint 3, Git ghi nhận thay đổi hoặc thêm ba tệp kiểm thử về tạo đơn, tính cước và cập nhật trạng thái. CI #58 ghi thành công lúc 23:25 ngày 14/12 theo giờ Việt Nam. Thiếu ánh xạ từng ca với số 103 nên không suy ra số ca nhóm đã thêm. Trong lịch sử các nhánh đã tải không có bản Excel Sprint Backlog. Các slide và mô tả trong bảng lớp chỉ giúp kiểm phạm vi, chưa chứng minh trạng thái chi tiết ở N3.

## UR02 · Nghiệm thu từng AC

Một US đạt khi mọi AC đã chọn đều đạt trong các nhánh đã đo. US-03.02, US-04.03 và US-05.02 đạt trong mẫu. US-03.01, US-04.01, US-04.02 và US-06.01 còn ít nhất một AC trượt. Việc nhóm ghi đủ 26/26 US ở dòng 4 chỉ xác nhận số đặc tả. Kết quả này không đủ để suy ra tỷ lệ nghiệm thu cho cả 26 US.

Các liên kết ở mã ca mở ảnh. Chi tiết vai, điều kiện, dữ liệu, giờ kiểm, bước và kết quả từng ca có tại [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) · [U-SUPP](https://drive.google.com/file/d/1HyipSZf2tWmk7pr8VKw_0FIDv9nVfM2W/view). Ca thiếu ảnh được kiểm qua nhật ký hoặc kết quả đối chiếu dữ liệu.

| AC | Kỳ vọng theo đặc tả | Quan sát | Kết quả | Ca đối chiếu |
| --- | --- | --- | --- | --- |
| AC-03.01.01 | Tạo ở quầy, không nhập phí. Sinh mã, tính đúng và lưu kèm log. | U01 có mã TRK, phí 20.000 đ, một log. U05 và U47 tính thiếu 5.000 đ. U15 và U46 vượt trần. Kiểm được trạng thái lưu thành công, chưa tạo lỗi giữa giao dịch để đo rollback. | FAIL | [U01](https://drive.google.com/file/d/1q8f4OZlxaCLBPd0NcL_u7q4UJkIcfYAw/view) · [U05](https://drive.google.com/file/d/1Nl_OZ_EF49gFxdbKDPrD4l01CtmUC8yT/view) · [U15](https://drive.google.com/file/d/10zdFr6Lq2dzm6dXlHGZo4tPPUoh7VQzd/view) · U46 · U47 |
| AC-03.01.02 | Từ chối cân ngoài khoảng, COD âm hoặc quá mức, số điện thoại sai và ghi chú không hợp lệ. | Chặn 0 g, COD 50.000.001 đ, số sai và ghi chú có thẻ. Chấp nhận giá trị cân bị thay và COD mất dấu âm. | FAIL | U07 · [U08](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view) · [U09](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view) · [U10](https://drive.google.com/file/d/1gKqCjQ293K7_j0JrekCdqx6YewIoN9tD/view) · U11 · U12 · U44 · U45 |
| AC-03.01.03 | Khách và người giao không tạo được đơn. | Mở trang tạo đơn dẫn khách về đăng nhập và người giao về danh sách giao. Đánh giá ở mức giao diện. | PASS | U19 · U20 |
| AC-03.02.01 | Nhân sự cùng trạm lọc được đơn, mở chi tiết và đọc đúng lịch sử. | Tìm thấy đơn khi nhập kho. Sau giao, danh sách và chi tiết cùng trạng thái với ba log. Tìm theo số người nhận thử trả 15/15 khớp nguồn dữ liệu. | PASS | [U16](https://drive.google.com/file/d/19z92OGp7dOpFRZqugqhP0T9DMFyZ1ti_/view) · [U28](https://drive.google.com/file/d/1DLsArwpl__MpwZz9iFQY_aKA00GXtAnJ/view) · [U50](https://drive.google.com/file/d/1bfrkJbVGf2mD__EQvdNn-m0Mzd-y44ZG/view) |
| AC-03.02.02 | Giới hạn danh sách cho người giao được phân công. | U06 đang giao chỉ xuất hiện ở người giao 01. U01 cũng vắng ở người giao 02. Chỉ thử nhánh hai người giao, chưa kiểm mọi cặp trạm. | PASS | U20 · U51 |
| AC-04.01.01 | Đơn chưa kết thúc có mã đúng chuyển sang AT_HUB và thêm log. | Đơn CREATED ở U40 nhận đúng trạm. Đơn quầy đã ở AT_HUB bị từ chối. Phạm vi AC và slide 17 cần thu hẹp. | FAIL | [U40](https://drive.google.com/file/d/1b8jaZ0HpkCocf6btSrwA8u9eI96E5-RI/view) · [U41](https://drive.google.com/file/d/1bvxZTfy8Ycg77bQ71laysM4khxFx5X1z/view) · [U49](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view) |
| AC-04.01.02 | Chặn người giao, mã lạ và đơn kết thúc. | Mã lạ và đơn DELIVERED bị từ chối. Người giao được đưa lại danh sách giao. | PASS | [U21](https://drive.google.com/file/d/1QttJabv4TyRqgYlrhE2ylFZYEQg_-zCu/view) · [U29](https://drive.google.com/file/d/1Y_A9o9hqMlOwxOgYGdQY0RX5ZFiC8YHB/view) · U42 |
| AC-04.02.01 | Nhân viên hoặc quản lý chọn người giao hoạt động cùng trạm, xuất lô và ghi log. | Nhân viên không chọn được ai trong hai người hợp lệ. Quản lý gán thành công ba đơn, mỗi đơn thêm một log OUT_FOR_DELIVERY. | FAIL | [U17](https://drive.google.com/file/d/1izQlxZJasF5ApXNf17hy6__JjhsP8xLx/view) · [U18](https://drive.google.com/file/d/1AJ4MSeAJoT8oJkO3nNLU5o1PBcBAa3sc/view) · [U43](https://drive.google.com/file/d/1H7NoiKqJWMGsxhAkB6Y1TgQ-Lg1LXU-l/view) |
| AC-04.03.01 | Người giao đúng đơn, đủ COD và POD, lưu GPS và trạng thái giao. | U01 và U06 chuyển DELIVERED. Kiểm lại log thứ ba, GPS và đường dẫn POD mẫu. | PASS | [U24](https://drive.google.com/file/d/1cAgnsjVIFLqHAUaQvoh_MzPeZmUtazU5/view) · [U28](https://drive.google.com/file/d/1DLsArwpl__MpwZz9iFQY_aKA00GXtAnJ/view) · U52 |
| AC-04.03.02 | Chặn người khác, tiền sai hoặc địa chỉ ảnh không được phép. | Người khác không thấy đơn. Thu 239.999 đ hoặc dùng URL ngoài danh sách đều không hoàn tất. | PASS | U20 · [U22](https://drive.google.com/file/d/1VaTGKq-tzU_v-nob5hHhfPsKxkNuoKga/view) · [U23](https://drive.google.com/file/d/1fgMDxxVfbc-k_nJvisSz-QwlwpFMv0x6/view) |
| AC-05.02.01 | Lập phiên chờ đúng đơn, chi tiết và tổng. | U01 tạo một chi tiết 240.000 đ. U06 tạo phiên 10.000 đ và cho nộp lại sau từ chối. | PASS | [U33](https://drive.google.com/file/d/1H6PS6M5xNVcZqjC0GNw3QsAkXmLMMKQK/view) · U53 · U55 |
| AC-05.02.02 | Quản lý cùng trạm xác nhận hoặc từ chối và lưu người duyệt. | U01 được xác nhận. U06 qua hai phiên, phiên đầu REJECTED, phiên mới CONFIRMED. Cả hai lưu đúng quản lý. | PASS | [U35](https://drive.google.com/file/d/17IE2EyZ5826nuOlh6Z9VspwM_VpTIi7k/view) · U54 · U56 |
| AC-05.02.03 | Không ghi phiên mới khi đơn đã có phiên chờ hoặc đã xác nhận. | Cả hai lần thử lại U01 chỉ còn một dòng chi tiết. Danh sách chọn sai ở U57 là sai lệch giao diện riêng. | PASS | [U34](https://drive.google.com/file/d/19MtE6AEIvYOyqa1Fj5x7r9Hggcx3E9o6/view) · [U36](https://drive.google.com/file/d/1hxsLkReo9sAyXNNQQPJFgiZFc2Gl3IUv/view) |
| AC-06.01.01 | Tra mã có thật, thấy đúng tiến độ cùng lịch sử, che tên và số. | Tên và số được che. Tìm được mã đã chuẩn hóa và ba mốc, nhưng nhãn mới nhất chỉ vào mốc cũ ở cả đơn đang giao và đã giao. | FAIL | [U25](https://drive.google.com/file/d/1EOsWAD7Ab436uBlLc_jHkTAl86-FW9f8/view) · [U30](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view) · [U31](https://drive.google.com/file/d/1CISdlsp8kvGZucdUHZi7wxGcCHaWg2yZ/view) · [U32](https://drive.google.com/file/d/1S7wRm7wpj2NvsBmAaoxeHxHR1vjBGvNN/view) |
| AC-06.01.02 | Báo khi mã không tồn tại hoặc sai định dạng. | Mã không tồn tại và chuỗi 12 đều cho thông báo kiểm lại mã. | PASS | [U26](https://drive.google.com/file/d/14G-SzuPZECYKs8C8fhrPetF2SdoIe_YI/view) · [U27](https://drive.google.com/file/d/1mxu6rxERklFbVxoC3XYpBEgq_ho_O3hV/view) |

## UR03 · Giao diện, vai và chuyển trạng thái

| Màn hình trong prototype | Đối chiếu khi thao tác | Kết luận và chứng cứ |
| --- | --- | --- |
| 01 · Danh sách | Nhập số thử ở ô tìm kiếm, kiểm 15 dòng, mở chi tiết trước và sau giao. | Bảng và chi tiết cùng mã, đúng ba mốc ở đơn U01. [U16](https://drive.google.com/file/d/19z92OGp7dOpFRZqugqhP0T9DMFyZ1ti_/view) · [U28](https://drive.google.com/file/d/1DLsArwpl__MpwZz9iFQY_aKA00GXtAnJ/view) · [U50](https://drive.google.com/file/d/1bfrkJbVGf2mD__EQvdNn-m0Mzd-y44ZG/view) |
| 02 · Tạo tại quầy | Đối chiếu vùng người nhận, kích thước, COD, cước và phiếu phát hành. | Có đủ thao tác. Cân và COD có thể bị đổi trước khi phát hành. [U01](https://drive.google.com/file/d/1q8f4OZlxaCLBPd0NcL_u7q4UJkIcfYAw/view) · [U08](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view) · [U09](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view) |
| 03 · Quét nhập | Thử mã lạ, đơn mới, đơn đã nhập và đơn đã giao bằng Enter. | Có phản hồi theo trạng thái. Bước sau tạo khác demo. [U21](https://drive.google.com/file/d/1QttJabv4TyRqgYlrhE2ylFZYEQg_-zCu/view) · [U29](https://drive.google.com/file/d/1Y_A9o9hqMlOwxOgYGdQY0RX5ZFiC8YHB/view) · [U40](https://drive.google.com/file/d/1b8jaZ0HpkCocf6btSrwA8u9eI96E5-RI/view) · [U49](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view) |
| 04 · Tra cứu | Nhập mã từ phiên khách, đổi chữ hoa thường, so tên che và lịch sử. | Có che thông tin. Nhãn mới nhất sai khi có nhiều mốc. [U25](https://drive.google.com/file/d/1EOsWAD7Ab436uBlLc_jHkTAl86-FW9f8/view) · [U30](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view) · [U31](https://drive.google.com/file/d/1CISdlsp8kvGZucdUHZi7wxGcCHaWg2yZ/view) · [U32](https://drive.google.com/file/d/1S7wRm7wpj2NvsBmAaoxeHxHR1vjBGvNN/view) |

Bốn màn hình có đối ứng với prototype. Các khác biệt về chữ hoặc bố cục đơn lẻ không được tính là lỗi. UC15 kiểm tra đơn chưa kết thúc nhưng chưa tách trường hợp đã ở kho. UC16 cho nhân viên trạm và quản lý chọn người giao. U17/U43 làm gián đoạn thao tác của nhân viên dù U18 chứng minh có người giao hợp lệ. UC22 tách kiểm tra trùng lúc ghi, UC23 yêu cầu lịch sử và dữ liệu đã che.

| Điểm bắt đầu | Vai và hành động | Kết quả kiểm |
| --- | --- | --- |
| Phiếu mới có trạm | Nhân viên phát hành | AT_HUB ngay, thêm log đầu. U01 |
| CREATED | Nhân viên nhập kho | AT_HUB, cập nhật trạm và thêm một log. U40 |
| AT_HUB | Nhân viên quét lại hoặc điều phối | Quét bị từ chối. Danh sách người giao trống ở vai nhân viên. U49, U17, U43 |
| AT_HUB | Quản lý gán lô | OUT_FOR_DELIVERY, ba đơn cùng người nhận giao. U18 |
| OUT_FOR_DELIVERY | Người giao nhập sai rồi sửa COD, POD | Giữ trạng thái khi sai. DELIVERED khi đúng. U22–U24 |
| DELIVERED | Nhân viên thử quét, khách tra cứu, người giao nộp COD | Không nhập lại kho. Xem được lịch sử. Phiên tiền có trạng thái riêng. U25, U29, U33 |
| PENDING | Quản lý duyệt hoặc từ chối | CONFIRMED hoặc REJECTED. Chỉ trường hợp bị từ chối mới nộp lại thành công. U34–U36, U54–U56 |

## UR04 · Kiểm thử độc lập

Đã đọc các test trong đặc tả, bộ tự động và dữ liệu mẫu trước khi mở rộng. 57/58 TC dẫn AC, còn TC-07.04.03 dẫn BR. Có 159 lời gọi kiểm thử tự động và năm tệp dữ liệu giả. Bộ này không kiểm đủ sự khác nhau giữa ô đang nhập và số được lưu, hoặc nhãn hiển thị sau khi đảo thứ tự lịch sử.

Dùng PostgreSQL 16.16 riêng. Chạy cài đặt qua npm ci, sinh Prisma Client, chuẩn bị schema và dữ liệu mẫu, sau đó chạy npm run test và npm run test:e2e trên dữ liệu thử. Next.js chạy cục bộ qua webpack. Trình duyệt tự động tách phiên từng vai. Chỉ đọc CSDL để so mã đơn, log, trạm, tiền và chi tiết phiên. Ảnh POD là URL mẫu, GPS là giá trị giả lập. Không gửi đơn hoặc thu tiền trên hệ thống công khai.

| Ca bổ sung | Thiết kế và dữ liệu | Kết quả nổi bật |
| --- | --- | --- |
| U01–U06, U13–U15 | Cân 1, 999, 1.000, 1.001, 1.501, 50.000 g. So cước thực và quy đổi. | U06 đúng 1.000 g quy đổi. U05 vượt 0,4 g không tăng bậc. U15 vượt trần cước. |
| U07–U12, U44–U47 | Giá trị 0, quá giới hạn, dấu âm, số điện thoại và ghi chú sai. Đổi cách nhập và kích thước. | Chặn nhiều giá trị sai, nhưng đổi cân hoặc mất dấu. Tái hiện cả bốn sai lệch tính tiền và dữ liệu. |
| U16–U29, U40–U43, U49–U52 | So hai vai, ba đơn, hai người giao, trạng thái trước và sau, tìm theo khách. | Phân công được qua quản lý. U49 xác nhận thông báo lỗi sau khi chờ xử lý xong. |
| U30–U36, U53–U57 | So một đến ba sự kiện, giao/thu, nộp lại khi bị từ chối và sau khi đã duyệt. | Nhãn tiến độ sai, danh sách thu còn đơn đã đối soát. Không có phiên trùng được ghi. |
| U37–U39, U48 | Thử lại ba thay đổi lịch sử và sửa điều kiện kiểm cho U38. | U38 giữ ở log thô. U48 xác minh phiên còn hiệu lực. |

U01–U50 có 35 PASS và 15 FAIL thô. U38 đòi trang chủ phải có cùng menu với màn hình nội bộ. Điều kiện đó không phản ánh mục tiêu giữ phiên, nên loại khỏi phép tính và dùng U48. U51–U57 thêm 6 PASS, 1 FAIL. Sau loại trừ còn 41 PASS, 15 FAIL. Nhiều ca kiểm cùng nguyên nhân dùng chung một ID. Bốn ảnh U44–U47 có thông tin liên hệ thử được giữ riêng. Dữ liệu đã lọc nằm trong U-CASES.

## UR05 · Vòng đời một đơn từ phát hành đến thu tiền

1. U01 tạo **TRK-20261227-ELIUIU**, 1.000 g, 20 × 15 × 5 cm, khối lượng quy đổi 300 g, phí 20.000 đ và COD 240.000 đ. Đơn ở AT_HUB và có một log.
2. Nhân viên bị chặn ở U17. Để kiểm phần sau, quản lý gán U01, U02 và U06 tại U18. Mỗi đơn chuyển OUT_FOR_DELIVERY và tăng một log. Vì phải đổi vai, kịch bản nhân viên tự điều phối không đạt trọn vẹn.
3. U22 và U23 từ chối sai tiền hoặc sai miền ảnh. U24 dùng đúng 240.000 đ, đường dẫn POD mẫu và GPS giả lập. U28 xác nhận DELIVERED ở danh sách, chi tiết và log. U25 tra được mã nhưng U30 chỉ sai sự kiện mới nhất.
4. U33 tạo **COD-20261226-4W9C**. U35 lưu người duyệt và CONFIRMED đúng 240.000 đ. Giữ nguyên mã do ứng dụng sinh. U34 và U36 xác nhận không tạo chi tiết trùng trước hoặc sau duyệt.
5. Dùng U06 làm đối chứng. U54 từ chối **COD-20261227-42ZS**. U55 lập phiên mới và U56 duyệt **COD-20261227-6N3J** đúng 10.000 đ. U57 thấy cả hai đơn đã duyệt được cộng vào số cần nộp trên màn hình.

Đối chiếu video N51 dài 657,175 giây qua 12 khung mẫu. Thấy màn hình tạo đơn ở khoảng 77,8 giây, bảng đơn ở 132,5 giây, giao diện hẹp của người giao ở 242,1 và 296,8 giây, tra cứu ở 570,6 giây và danh sách COD ở 625,4 giây. Khung hình không chứng minh các màn thuộc cùng mã đơn, vai hay bản triển khai. Slide 17 bước 3 và slide 8 bước 1 là hai điểm cần chỉnh theo U49 và U57.

### Đối chiếu với CSDL sau khi chạy

Lúc 12:32:01 ngày 27/12, truy vấn chỉ đọc trên `ur202416568` đối chiếu mã vận đơn của U01–U06, U08, U09, U13–U15 và U44–U47. Cả 15 đơn khớp log về cân, cước và tiền thu hộ. Cước cho U05 và U47 là 20.000 đ như U06, dù hai đơn này vượt ngưỡng. U15 và U46 cùng lưu 16.010.000 đ, vượt trần 6.010.000 đ. U09 và U45 lưu COD dương 125.000 đ và 80.000 đ sau khi nhập số âm.

U01 và U06 đều có ba mốc từ AT_HUB đến DELIVERED. Số đã xác nhận là 240.000 + 10.000 = 250.000 đ. Không cộng thêm phiên 10.000 đ của U06 đã bị từ chối. Trong tổng 500.000 đ đang hiện ở U57 có 250.000 đ đã được xác nhận. Các dòng đã lưu và phép thử ghi U34, U36 cho thấy vấn đề ở số tiền gợi ý trên màn hình.

## UR06 · Kiểm lại lịch sử và xác minh phát hiện

Các commit sau mô tả điều tác giả đã sửa. Dùng SHA làm tham chiếu lịch sử do chưa có Bug ID chính thức từ V1. Không tính ba mục này vào tám phát hiện.

| Tham chiếu thay đổi | Nội dung kiểm lại | Kết quả trên bản khảo sát |
| --- | --- | --- |
| [60934bb0cfc53e2685d0ebe272287415ff9a02ff](https://github.com/love2206nm/IT3180_Project/commit/60934bb0cfc53e2685d0ebe272287415ff9a02ff) | Số 0 dẫn khi nhập số tại quầy. | U37 gõ 00012500, kết quả 12.500. PASS. |
| [ad74a5464527416bf41b5b3927b03788289efa19](https://github.com/love2206nm/IT3180_Project/commit/ad74a5464527416bf41b5b3927b03788289efa19) | Giữ phiên khi đi qua trang tra cứu và trang chủ. | U38 không dùng làm bằng chứng mất phiên. U48 vào lại bàn làm việc đúng vai. PASS cho giữ phiên. |
| [b9b6ab02392613e25ef9546b702e2fadfe9f1db6](https://github.com/love2206nm/IT3180_Project/commit/b9b6ab02392613e25ef9546b702e2fadfe9f1db6) | Bỏ nút đăng nhập nhanh bằng tài khoản mẫu. | U39 đếm được 0 nút nạp nhanh. PASS. |

Chưa xác định được lỗi nào thuộc Bug Report V1 hay hồi quy từ V1. Có tám sai lệch tái hiện hoặc có đối chứng trực tiếp ở bản khảo sát. Trong đó mục 07 liên quan hướng dẫn thao tác và mục 08 liên quan khả năng chọn nhầm. Không dùng hai mục này để khẳng định hệ thống ghi log hay thu tiền trùng.

### Đối chiếu phát hiện với các đề xuất sửa trước hạn

Trên main, GitHub ghi nhận CI #58 sau lần đẩy mã ngày 14/12, từ 23:24:30–23:25:17. Lần [CI #59](https://github.com/love2206nm/IT3180_Project/actions/runs/49344320816) của mã đã chạy diễn ra từ 00:10:42–00:11:33 ngày 15/12. Cả hai thành công. Đây là khoảng từ lúc tạo đến lần cập nhật cuối của tác vụ CI. Không có bản ghi triển khai trong mục Deployments của kho để gắn website với một trong hai SHA.

| Nguồn trên kho SE_15 | Điều đã được mô tả | Đối chiếu độc lập |
| --- | --- | --- |
| [PR #18](https://github.com/love2206nm/IT3180_Project/pull/18) · dòng 11 Findings | Nhân viên kho có quyền bàn giao nhưng không đọc được danh bạ dành cho quản lý. | U17 và U43 tái hiện danh sách trống. U18 làm đối chứng với vai quản lý. Giữ một phát hiện về điều phối. |
| [PR #29](https://github.com/love2206nm/IT3180_Project/pull/29) · dòng 14 Findings | Danh sách nộp COD còn hiển thị cả đơn đã lập phiếu. | U57 hiển thị cả hai đơn đã đối soát. Tổng gợi ý thừa 250.000 đ. U34 và U36 cho thấy yêu cầu nộp lại bị chặn. |
| [PR #17](https://github.com/love2206nm/IT3180_Project/pull/17) và [PR #33](https://github.com/love2206nm/IT3180_Project/pull/33) | ID lặp trong một phiếu, gửi đồng thời hoặc tổng COD qua nhiều trang. | Các điều kiện này khác việc chọn lại đơn ở U57. Không suy ra hệ thống ghi tiền hai lần hoặc tổng giữa các trang bị sai từ ca đó. |

Cả bốn PR xuất phát từ bản sao của kho, cùng nhắm vào main ở 12d9233 và đóng lúc 18:22:28 ngày 14/12, không được gộp. Hai tệp `staff.actions.ts` và `cod-settlement/page.tsx` giữ nguyên nội dung từ mốc đó qua CI #58 đến bản khảo sát. Mô tả công khai có trước lần thử của reviewer. Chưa có căn cứ nhóm xác nhận hoặc báo đã sửa hai hiện tượng ở dòng 11 và 14 trên V1. Không tính hai mục này là phát hiện mới của V2, không cộng thêm ID và không điền phản hồi ở L.

### Vị trí mã nguồn liên quan

| ID | Ca | Đối chiếu mã nguồn |
| --- | --- | --- |
| 202416568-UR04-B03-01 | U05, U47 | [Quy đổi](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/domain/value-objects/package-dimensions.vo.ts#L90) |
| 202416568-UR04-B02-02 | U08, U44 | [Giới hạn cân](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/presentation/components/ui/kiot-numeric-input.tsx#L99) |
| 202416568-UR04-B02-03 | U09, U45 | [Định dạng tiền](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/presentation/components/ui/kiot-numeric-input.tsx#L81) |
| 202416568-UR02-B01-04 | U15, U46 | [Tính phí](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/application/use-cases/orders/create-order.use-case.ts#L123) |
| 202416568-UR05-B01-05 | U17, U43 | [Vai xem danh sách](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/presentation/actions/staff.actions.ts#L35) |
| 202416568-UR03-B03-06 | U30, U31 | [Nhãn thời gian](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/presentation/components/orders/order-timeline.tsx#L95) |
| 202416568-UR05-B02-07 | U41, U49 | [Chuyển trạng thái](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/domain/constants/order-status.constant.ts#L44) |
| 202416568-UR05-B02-08 | U57 | [Chọn đơn COD](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/src/app/shipper/cod-settlement/page.tsx#L35) |

### 202416568-UR04-B03-01 — Cước hụt tại ngưỡng 1.000 g

Findings dòng 7, Review Record dòng 23. Kiểm lúc 27/12/2026 04:52:56 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở POS, cước tự tính. package-dimensions.vo.ts dòng 90.

BR-03.01.04 và AC-03.01.01. Khối lượng quy đổi 1.000,4 g phải thu 25.000 đ. Cả phiếu và dữ liệu lưu chỉ ghi 20.000 đ.

**Tái hiện** bằng U05 và U47. Tạo phiếu 500 g, 41 × 61 × 2 cm, để trống cước. Phát hành rồi so U06. Lặp ở 600 g, đảo dài rộng.

**Ảnh hưởng**. Thiếu 5.000 đ mỗi lần rơi vào khoảng vượt ngưỡng này.

POS dòng 58 và đối tượng kích thước làm tròn 5.002 / 5 thành 1.000 trước khi chia bậc. U06 có thể tích đúng 5.000 cm³ nên 20.000 đ là đúng. U02 vượt 1 g đã lên bậc. Nên giữ độ chính xác đến khi làm tròn số bậc 500 g.

[U05-input.png](https://drive.google.com/file/d/1v8fVdmuPt2C7tsR_rIZUobVYtGbyXjYA/view) · [U05-result.png](https://drive.google.com/file/d/1Nl_OZ_EF49gFxdbKDPrD4l01CtmUC8yT/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR04-B02-02 — Cân vượt giới hạn bị đổi thành số nhỏ hơn

Findings dòng 8, Review Record dòng 22. Kiểm lúc 27/12/2026 04:52:42 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở POS, ô khối lượng. kiot-numeric-input.tsx dòng 99–101.

AC-03.01.02 yêu cầu báo sai khi vượt 50.000 g. Dán 50001 giữ lại 500 g. Gõ lần lượt lại lưu 5.000 g. Cả hai phát hành thành công.

**Tái hiện** bằng U08 và U44. Dùng phiếu mới có 500 g. Chèn 50001 một lần rồi phát hành. Với phiếu khác, gõ từng chữ số 50001, rời ô và phát hành.

**Ảnh hưởng**. Nhân viên có thể chấp nhận kiện quá nặng và in phiếu sai cước.

Điều khiển dừng xử lý ngay khi vượt max nên giá trị cũ tiếp tục được dùng. Phần kiểm tra phía sau nhận con số đã đổi. Thử lại với U04 đúng 50.000 g. Nên giữ nguyên chuỗi người dùng nhập, chỉ rõ giới hạn và khóa phát hành khi chưa sửa.

[U08-input.png](https://drive.google.com/file/d/1rRaiUvnVyp7jrekRZZp3WbhbQ30hgQY8/view) · [U08-result.png](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR04-B02-03 — Dấu âm của COD bị mất

Findings dòng 9, Review Record dòng 22. Kiểm lúc 27/12/2026 04:52:47 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở POS, ô COD. kiot-numeric-input.tsx dòng 81–85.

AC-03.01.02 và BR-03.01.03 yêu cầu từ chối COD âm. −125.000 và −80.000 trở thành khoản thu dương tương ứng.

**Tái hiện** bằng U09 và U45. Chèn nguyên chuỗi -125000 vào COD và phát hành. Lặp với -80000. So số trên phiếu và trong dữ liệu thử.

**Ảnh hưởng**. Người giao được yêu cầu thu tiền dù phiếu nhập không hợp lệ.

Bộ lọc tiền tệ xóa mọi ký tự ngoài chữ số, kể cả dấu âm. Không kết luận rằng API lưu số âm. U10 vẫn chặn 50.000.001 đ. Nên phân biệt dấu phân nhóm với dấu âm, báo lỗi trước khi chuẩn hóa.

[U09-input.png](https://drive.google.com/file/d/1a0m7SWVJWlcbRn_twwyW9qaWExNnq_SJ/view) · [U09-result.png](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR02-B01-04 — Cước tự tính vượt trần 10 triệu đồng

Findings dòng 10, Review Record dòng 12. Kiểm lúc 27/12/2026 04:52:52 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở POS, tạo đơn. create-order.use-case.ts dòng 123–144.

BR-03.01.03 đặt trần 10.000.000 đ cho shippingFee. Đơn tự tính được lưu với 16.010.000 đ, không cảnh báo.

**Tái hiện** bằng U15 và U46. Đặt mỗi chiều 200 cm và khối lượng 500 g. Bỏ trống cước, phát hành. Lặp với 600 g. Đọc giá trị đã lưu.

**Ảnh hưởng**. Có thể phát hành phiếu vượt hạn mức tài chính của trạm.

Khối lượng quy đổi là 1.600.000 g. Giá theo công thức là 20.000 + 3.198 × 5.000 = 16.010.000 đ. Kiểm tra DTO giới hạn phí nhập, sau đó chiến lược mới tính phí khi giá trị trống. Cần kiểm lần cuối trước khi lưu hoặc xác nhận ngoại lệ bằng văn bản.

[U15-input.png](https://drive.google.com/file/d/1NoeQ3h9iCkxzP4OosOA06sRdwmL--GhO/view) · [U15-result.png](https://drive.google.com/file/d/10zdFr6Lq2dzm6dXlHGZo4tPPUoh7VQzd/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR05-B01-05 — Nhân viên không thể gán người giao

Findings dòng 11, Review Record dòng 25. Kiểm lúc 27/12/2026 04:52:35 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở Điều phối, dispatch/page.tsx dòng 52 và staff.actions.ts dòng 35–49.

UC16 và AC-04.02.01 cho phép nhân viên trạm gán đơn. Có hai người giao hợp lệ, nhưng danh sách chọn trống. Quản lý cùng trạm thấy cả hai.

**Tái hiện** bằng U17 và U43. Nhân viên chọn ba đơn AT_HUB. Kiểm danh sách rồi chuyển sang quản lý để gán. Tải lại vai nhân viên và thử một đơn khác.

**Ảnh hưởng**. Phải nhờ quản lý hoàn thành bước bắt buộc. Luồng giao hàng bị gián đoạn.

Trang dùng hàm lấy danh sách nhân sự dành cho ADMIN và HUB_MANAGER. Use case tương ứng cũng giới hạn hai vai. Không nên mở rộng quyền quản lý nhân sự. Cần truy vấn riêng danh sách người giao đang hoạt động tại trạm, rồi kiểm quyền lại khi gán. U18 là đối chứng.

[U17-dispatch.png](https://drive.google.com/file/d/1izQlxZJasF5ApXNf17hy6__JjhsP8xLx/view) · [U43-staff.png](https://drive.google.com/file/d/1H7NoiKqJWMGsxhAkB6Y1TgQ-Lg1LXU-l/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR03-B03-06 — Nhãn mới nhất nằm ở sự kiện cũ nhất

Findings dòng 12, Review Record dòng 18. Kiểm lúc 27/12/2026 04:46:33 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở Tra cứu công khai. tracking/page.tsx dòng 266 và order-timeline.tsx dòng 95–130.

AC-06.01.01 và BR-06.01.03 yêu cầu lịch sử đúng trạng thái. Với đơn đang giao và đã giao, nhãn MỚI NHẤT đều chỉ Đã nhập kho.

**Tái hiện** bằng U30 và U31. Tra mã U01 sau khi giao và mã U02 sau điều phối. So nhãn với dòng cuối theo thời gian. Dùng U03 một mốc làm đối chứng.

**Ảnh hưởng**. Khách có thể hiểu hàng vẫn ở kho dù đã giao. Lịch sử nhiều mốc mất độ tin cậy.

Kho dữ liệu sắp xếp createdAt giảm dần. Use case giữ thứ tự, trang bật reverse và timeline gắn nhãn vào phần tử 0 sau khi đảo. U32 có một mốc nên không lộ sai lệch. Nên chốt một quy ước sắp xếp và kiểm bằng hai hoặc ba sự kiện.

[U30-latest.png](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view) · [U31-latest.png](https://drive.google.com/file/d/1CISdlsp8kvGZucdUHZi7wxGcCHaWg2yZ/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR05-B02-07 — Quét lại đơn vừa tạo mâu thuẫn kịch bản demo

Findings dòng 13, Review Record dòng 26. Kiểm lúc 27/12/2026 04:57:11 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở Nhập kho. Slide Sprint 3 trang 17 bước 3 và order-status.constant.ts dòng 44–48.

Slide và AC-04.01.01 mô tả quét thành công khi đơn chưa kết thúc. Đơn quầy đã AT_HUB nên quét bị từ chối, vẫn một log.

**Tái hiện** bằng U41 và U49. Nhân viên tạo phiếu có trạm. Sang Nhập kho, gõ mã U13 và Enter. Đợi hiện kết quả. Đối chứng với đơn CREATED tại U40.

**Ảnh hưởng**. Hướng dẫn khiến nhân viên tưởng nhận hàng thất bại và lặp bước không hợp lệ.

BR-03.01.05 đặt đơn tại trạm ngay khi tạo. Máy trạng thái không có AT_HUB sang AT_HUB. U41 đọc thông báo hơi sớm, U49 đợi xong mới là căn cứ chính. Đây là sai lệch giữa quy trình hướng dẫn và sản phẩm. Nên dùng đơn CREATED để minh họa quét, hoặc bỏ bước đó với đơn đã ở trạm. Không đề nghị tạo log trùng.

[U41-rescan.png](https://drive.google.com/file/d/1bvxZTfy8Ycg77bQ71laysM4khxFx5X1z/view) · [U49-rescan.png](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view) · [Chi tiết ca](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

### 202416568-UR05-B02-08 — Đơn đã đối soát vẫn được tính vào số tiền cần nộp

Findings dòng 14, Review Record dòng 26. Kiểm lúc 27/12/2026 10:15:18 (UTC+7) trên d6f3af68643c34ee9f697c58c4248b593ebc7238. Vị trí ở Nộp COD. Slide Sprint 3 trang 8 bước 1 và src/app/shipper/cod-settlement/page.tsx dòng 35–48.

Slide mô tả danh sách chỉ gồm đơn còn phải nộp. U01 và U06 đều đã CONFIRMED nhưng vẫn chọn được. Hai khoản 240.000 đ và 10.000 đ cùng nằm trong tổng 500.000 đ.

**Tái hiện** bằng U57. Sau khi duyệt U01 và nộp lại rồi duyệt U06, đăng nhập mới bằng vai giao hàng 01. Mở Nộp tiền COD, đối chiếu hai dòng với chi tiết phiên đã thu. Dừng trước khi gửi.

**Ảnh hưởng**. Người giao thấy số phải bàn giao cao hơn ít nhất 250.000 đ và phải lọc lại danh sách bằng tay. Không có bằng chứng thu tiền hai lần.

Trang lấy 50 đơn DELIVERED đầu tiên, lọc COD dương và chọn tất cả. Trang không loại đơn đã có phiên chờ hoặc đã xác nhận. U34 và U36 cho thấy máy chủ vẫn chặn phiên trùng. Nên lọc theo điều kiện lập phiên trước phân trang, giữ đơn bị từ chối để có thể nộp lại theo U55.

[U57-eligible.png](https://drive.google.com/file/d/1nIIi4G_DQmfAUIpGQ2koutOdkIAhWMVl/view) · [Chi tiết ca](https://drive.google.com/file/d/1HyipSZf2tWmk7pr8VKw_0FIDv9nVfM2W/view)

Bản dự thảo thông báo ở WORKSPACE/AUDIT/UR_DRAFT_NOT_SENT.md. Chưa liên hệ nhóm.

## Tra cứu lỗi và minh chứng

[Danh mục minh chứng](https://drive.google.com/file/d/1LC3wIHdPyVHfqYS567facYitB3tv3CMI/view) · [Báo cáo UR đã lọc](https://drive.google.com/file/d/1Yrj5wVS9aA3QbgFQ8C5WPduNn_9x7O2c/view) · [Thư mục UR_SE_15](https://drive.google.com/drive/folders/1qrx_ldaCg_fGYqwQtaO83mhCNbaexW6S)

Mỗi dòng dưới đây ứng với một phát hiện. Cột G của Review Record liên kết đến báo cáo đã lọc. Trong Findings, cột G ghi mã và sai lệch, cột J mở ảnh đối chứng. Nhiều ca có cùng nguyên nhân chỉ tính một lần.

| Finding ID | Phát hiện | Ca | Review Record | Findings | Ảnh |
| --- | --- | --- | --- | --- | --- |
| 202416568-UR04-B03-01 | Cước hụt tại ngưỡng 1.000 g | U05, U47 | G23 | G7 / J7 | [U05-result](https://drive.google.com/file/d/1Nl_OZ_EF49gFxdbKDPrD4l01CtmUC8yT/view) |
| 202416568-UR04-B02-02 | Cân vượt giới hạn bị đổi thành số nhỏ hơn | U08, U44 | G22 | G8 / J8 | [U08-result](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view) |
| 202416568-UR04-B02-03 | Dấu âm của COD bị mất | U09, U45 | G22 | G9 / J9 | [U09-result](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view) |
| 202416568-UR02-B01-04 | Cước tự tính vượt trần 10 triệu đồng | U15, U46 | G12 | G10 / J10 | [U15-result](https://drive.google.com/file/d/10zdFr6Lq2dzm6dXlHGZo4tPPUoh7VQzd/view) |
| 202416568-UR05-B01-05 | Nhân viên không thể gán người giao | U17, U43 | G25 | G11 / J11 | [U17-dispatch](https://drive.google.com/file/d/1izQlxZJasF5ApXNf17hy6__JjhsP8xLx/view) |
| 202416568-UR03-B03-06 | Nhãn mới nhất nằm ở sự kiện cũ nhất | U30, U31 | G18 | G12 / J12 | [U30-latest](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view) |
| 202416568-UR05-B02-07 | Quét lại đơn vừa tạo mâu thuẫn kịch bản demo | U41, U49 | G26 | G13 / J13 | [U49-rescan](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view) |
| 202416568-UR05-B02-08 | Đơn đã đối soát vẫn được tính vào số tiền cần nộp | U57 | G26 | G14 / J14 | [U57-eligible](https://drive.google.com/file/d/1nIIi4G_DQmfAUIpGQ2koutOdkIAhWMVl/view) |

Mười lăm lượt FAIL hợp lệ quy về tám phát hiện. U38 được giữ trong log để giải thích việc sửa tiêu chí. Với U57, tổng hiển thị sai nhưng thao tác ghi trùng vẫn bị chặn. Khi trình bày, cần tách số tiền hiển thị khỏi số tiền thực ghi.

### Kết quả kiểm tra hồ sơ ngày 27/12/2026

Trong 49 dòng, 33 dòng có số đếm độc lập và 26 dòng có mẫu kiểm. Có 25 dòng đạt toàn bộ mẫu và 1 dòng có mẫu không đạt. Các số này đếm dòng checklist, tách biệt với số ca kiểm thử. UR giữ bố cục bốn cột tên F–I theo mẫu. Phụ lục giữ tám cột gốc để tra cứu trong khi chờ xác nhận cách trình bày.

Trong UR - Findings, A7 trống sau khi tính lại, B7:B9 hiện UR04. G7 ghi đúng 202416568-UR04-B03-01. UR - Review Record!E7 hiện dấu gạch. Kiểm tra ID tại các dòng có phát hiện bằng bảng trên. Microsoft Excel mở được tệp. Mẫu dùng `__xludf.DUMMYFUNCTION` cho một số công thức từ Sheets. Tiêu đề có thể thiếu nhóm, A của Findings để trống và E của Review Record chỉ hiện dấu gạch. Đã bảo toàn công thức gốc. Mã trong bảng được đối chiếu theo MSSV, Subtask ID và số thứ tự dòng trừ 6, chưa xác nhận bằng Google Sheets cá nhân.

Đã mở lại bản Excel cuối, so Định danh!A13 với B2 của sáu sheet tác nghiệp và kiểm 14/14 tình huống biên của hai checklist trong bộ nhớ. Dữ liệu thử không được lưu vào RR. Liên kết mẫu A5 của hai checklist cùng mở được và khớp tên, thứ tự của cả 49 dòng, kể cả dòng trống 35.

Từ 12:54:54 đến 12:55:34, đã mở lại ẩn danh và đối chiếu tên, thư mục chứa, ID và SHA-256 của **76/76 tệp**, gồm 51 tệp UR, 24 tệp DR và danh mục. Giao diện chia sẻ ba thư mục xác nhận quyền Người xem lúc 11:31–11:32. Tám ảnh có trường liên hệ được giữ riêng và đánh dấu RESTRICTED. Danh mục dẫn đến kết quả đã lọc thay cho các ảnh này.

Trong lượt kiểm từ 12:22 đến 12:27, **156/158** địa chỉ nguồn trả nội dung, tính cả một URL mẫu dùng chung ở A5. Trong 136 liên kết GitHub có 102 đường dẫn tệp hoặc thư mục, 26 commit, 6 PR, một kho và một lần chạy CI. Đã so đường dẫn và mã commit với lịch sử tải về. Khi thử lại bằng hồ sơ Chrome được chỉ định ngày 27/12, N3 của SE_15 chuyển tới trang từ chối quyền SharePoint lúc 12:53:05. O54 của SE_08 yêu cầu đăng nhập Claude lúc 12:53:21. Hai liên kết này chưa xác nhận được nội dung.

Từ 12:50:14 đến 12:50:38 ngày 27/12, đã kiểm thêm **10/10** liên kết lịch sử GitHub trên cả hai báo cáo cục bộ, gồm bốn PR, năm lần chạy CI/CD và một tệp quy trình. Tổng cộng **166/168** địa chỉ nguồn trả nội dung. Hai địa chỉ còn thiếu là N3 và O54. Tệp và thư mục minh chứng trên Drive được đếm riêng.

### Khi mở được bản sao Google Sheets

Sau khi chọn định danh ở B2, kiểm cả ba tiêu đề của vai này. Tên nhóm dự kiến là **SE_15**. Đọc A và B của Findings trước khi đối chiếu E của Review Record với G cùng hàng. Bảng dưới suy từ biểu thức mẫu, chưa phải giá trị đã tính trên Sheets. Giữ công thức ở các ô này.

| UR - Review Record | ID dự kiến ở cột E |
| --- | --- |
| E12 | 202416568-UR02-B01-04 |
| E18 | 202416568-UR03-B03-06 |
| E22 | 202416568-UR04-B02-02, 202416568-UR04-B02-03 |
| E23 | 202416568-UR04-B03-01 |
| E25 | 202416568-UR05-B01-05 |
| E26 | 202416568-UR05-B02-07, 202416568-UR05-B02-08 |

### Chuẩn bị tự kiểm chứng khi bảo vệ

Bảng lớp trực tuyến ngày 27/12 khớp lịch trong INPUT. Theo thông báo 1798031015440 và cập nhật 1798206097341 ngày 25/12, cần dự đủ buổi sáng 29/12, theo dõi điểm danh từ 06:30. Bảng ghi 06:40–06:44, form đóng trước 06:45. Giảng viên có thể chọn ngẫu nhiên một nội dung đã báo hoàn thành. Chỉ giữ lựa chọn ở cột K sau khi tự làm lại được. Các bước sau là gợi ý tập trên dữ liệu thử.

**UR SE_15 · 19:48–20:12 ngày 30/12.** Vào phòng trước hoặc lúc 19:33. Với 2 phút cho U05, dành 20 giây nêu BR-03.01.04, 60 giây đối chiếu hai phiếu và 40 giây giải thích sai số. Dùng POS cục bộ, khối lượng thật 500 g, để trống cước thủ công. U06 có kích thước 40 × 25 × 5 cm, vừa đúng 1.000 g quy đổi. U05 dùng 41 × 61 × 2 cm, bằng 1.000,4 g. Khi tính theo bậc, U05 phải tăng lên 25.000 đồng nhưng phiếu và bản ghi vẫn là 20.000 đồng. Chỉ ra phép làm tròn trước khi tính bậc và đối chiếu lại U47.

Với năm mục còn lại đã chọn ở K, hãy thực hiện riêng từng ca. U09 kiểm dấu âm trên số tiền đã lưu. U15 kiểm trần phí tự tính. U17 đổi vai trong cùng trạm. U30 so nhãn với thời gian sự kiện. U57 đối chiếu hai khoản đã xác nhận, tổng hiển thị và việc máy chủ chặn ghi lần hai. Không phát hành đơn trên Render.

### Việc còn thiếu trước khi nộp

Cần bản Sprint Backlog ở N3 có quyền đọc và xác nhận V1, V2 cùng Bug Report tương ứng của SE_15. Nếu commit được xác nhận có thay đổi, cần kiểm lại các ca chịu ảnh hưởng. Bản thông báo chỉ ở dạng dự thảo. Chưa gửi cho nhóm và chưa có phản hồi nên cột L được để trống.

**Đồng bộ RR đang bị chặn.** Khi kiểm lại lúc 12:54 ngày 27/12, [Nhóm 2](https://drive.google.com/drive/folders/1yrKlFk491L_zyOX2sF3oCXB8pQPBl3s-) chưa hiển thị RR 202416568 và vô hiệu hóa tạo Trang tính, tải tệp. Cần quyền tạo bản sao mẫu tại đây hoặc sửa bản riêng đúng MSSV. Chưa có liên kết Sheets cá nhân, chưa cấp quyền xem cho giảng viên và chưa nộp biểu mẫu.

Khi có quyền, cần đối chiếu dữ liệu chờ đồng bộ ở `WORKSPACE/AUDIT/RR_PENDING_SYNC_202416568.json`, giữ nguyên công thức, kiểm lại định danh, tiêu đề, ID tự tính, liên kết, danh sách chọn và tỷ lệ. Sau khi xác nhận quyền xem của giảng viên, sinh viên tự kiểm chứng và tự gửi một liên kết RR trước 23:59 ngày 27/12/2026.

## Đối chiếu checklist với RR

Nguồn là [checklist của nhóm](https://drive.google.com/file/d/1IRPuATtamUdS5WxBxqBsI-0sEDcFh0p3/view). Số trước dấu gạch chéo ở cột “Yêu cầu / xong” là số lượng yêu cầu. Cột kế là số reviewer đếm lại. Mẫu ghi số đạt trên số đã kiểm theo đơn vị nêu ở từng hàng. Dấu gạch ngang biểu thị chưa kiểm hoặc không áp dụng. Hàng 35 để trống theo mẫu. Các hàng có đơn vị khác nhau nên không cộng thành một tỷ lệ chung.

Checklist dùng A cho tên mục, B/C cho số lượng, E–L cho người tham gia, M cho ghi chú và N–T cho liên kết. RR dùng C/D, bốn cột F–I đầu tiên, J/K cho ghi chú và sản phẩm, L/M/N cho số đã xác minh, số mẫu, số đạt, Q cho chứng cứ. Tạm giữ bốn cột tên do mẫu UR chưa cho phép nới rộng. Cần xác nhận với giảng viên nếu phải hiện cả tám người trong bảng tính. Cờ tham gia có thể cùng chỉ một sản phẩm. Không cộng các cờ để suy số lượng.

Nguồn 36 là tiêu đề nhóm đặc tả theo tính năng. RR 45 chỉ dùng để chỉ đến phụ lục. Các tính năng không phải báo cáo hoàn thành theo Sprint. Trong 58 mã TC, 57 dòng chỉ tới AC và TC-07.04.03 dẫn BR-07.04.03. Dòng 16 và 17 nguồn lần lượt khai 13 và 37. Mốc chạy có 15 ca presentation, gồm hai ca Observer, và 35 ca infrastructure. Hai phép kiểm mẫu chữ tại prisma_schema.test.ts dùng phương thức .test của biểu thức chính quy nên không phải ca độc lập. Không thể suy nguyên nhân nhóm đếm lệch từ kết quả này.

| RR | Nguồn | Mục | Yêu cầu / xong | Đếm lại | Đạt / mẫu | Cách kiểm hoặc giới hạn |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | — | Product Vision | — | 1 | 1/1 | Có Vision 1.0 trong kho. Không có hàng tương ứng trong checklist nhóm. |
| 8 | 2 | Product Backlog ← Product Backlog / Feature Specs (F01-F07) | 7 / 7 | 7 | 7/7 | Bảy tệp F01–F07 đều có US và AC. Đây là đặc tả theo tính năng, chưa thấy bảng ưu tiên riêng. |
| 9 | 3 | Sprint Backlogs | 3 / 3 | — | — | BLOCKED. SharePoint N3 từ chối quyền xem. Không suy số Sprint đã kiểm từ slide. |
| 10 | 4 | User Stories ← User Stories (F01-F07) | 26 / 26 | 26 | 3/7 | Đếm 26 mã trong bảy tệp. Bảy US được nghiệm thu theo 15 AC, ba US đạt toàn bộ mẫu. |
| 11 | 5 | Prototype / Wireframe | 1 / 1 | 1 | 4/4 | Một HTML. Bốn màn có đối ứng. Điểm này chỉ kiểm sự hiện diện, các sai lệch nằm ở UR03. |
| 12 | 6 | UML Diagrams | 6 / 6 | 6 | — | Sáu loại tài liệu hoặc sơ đồ. Component và Deployment dùng biểu đồ luồng. |
| 13 | 7 | Use Case Diagram | 1 / 1 | 1 | 1/1 | Có sơ đồ Mermaid và ma trận vai trò trong use_cases.md. |
| 14 | 8 | Activity Diagram | 1 / 1 | 1 | 1/1 | Một sơ đồ tổng quát N8. Đã đọc thêm tám luồng UC trong O8. |
| 15 | 9 | Class Diagram | 1 / 1 | 1 | 1/1 | N9 có sơ đồ lớp. O9 lại trỏ tới sơ đồ hoạt động giống N8. |
| 16 | 10 | Sequence Diagram | 1 / 1 | 1 | 1/1 | Có sequenceDiagram trong actions_and_app_interactions.md. |
| 17 | 11 | Component Diagram ← Component / Architecture Diagram | 1 / 1 | 1 | — | Có sơ đồ lớp kiến trúc theo tài liệu. Chưa chấm cú pháp UML Component. |
| 18 | 12 | Deployment Diagram | 1 / 1 | 1 | — | Sơ đồ triển khai dạng flowchart, chưa chấm cú pháp UML Deployment. |
| 19 | 13 | Database ERD | 1 / 1 | 1 | 1/1 | Có erDiagram trong database_design.md. Đếm riêng 8 model Prisma ở dòng 51. |
| 20 | 14 | Test | — | — | — | Phân biệt Test Case ID, khai báo và lượt chạy. Không cộng chồng các đơn vị. |
| 21 | — | Test plan | — | — | — | Không có hàng Test plan độc lập trong checklist. |
| 22 | 15 | Functional test case ← Functional test case IDs (trong đặc tả) | 58 / 58 | 58 | 58/58 | 58 ID TC duy nhất trong F01–F07. Mẫu PASS ở đây là ID có trong đặc tả và có dẫn chiếu, không phải 58 lượt chạy tay. |
| 23 | — | UI test case | — | — | — | Dòng nguồn 16 đếm khai báo presentation. Không đồng nhất với ca UI chạy tay. |
| 24 | — | Integration test case | — | — | — | Dòng nguồn 17 đếm khai báo infrastructure. Không suy bằng số ca tích hợp. |
| 25 | — | Test scenario | — | — | — | Dòng nguồn 18 đếm khai báo E2E. Không quy đổi thành số kịch bản riêng. |
| 26 | 19 | Test data ← Test data fixtures | 5 / 5 | 5 | 5/5 | Có năm tệp *.mock.ts. Không tính index.ts tái xuất. |
| 27 | 20 | Báo cáo kiểm thử | — | — | — | CI và log tự chạy có phạm vi khác nhau. |
| 28 | 21 | Test execution report | 1 / 1 | 1 | 1/1 | CI #58 thành công tại 124159d. Lượt này không chạy E2E. |
| 29 | 22 | Bug report | 1 / 1 | 1 | — | N22 dẫn đến chính CI #58. Chỉ có mô tả phạm vi, không có danh sách Bug ID riêng tại đây. |
| 30 | 23 | Evidence | 1 / 1 | 1 | 1/1 | Có thông tin lần chạy và kết quả CI #58. Không đồng nhất với bộ ảnh của reviewer. |
| 31 | — | Regression checklist | — | — | — | Nhóm không tách hàng Regression checklist. |
| 32 | 24 | Design pattern | — | — | — | Giữ nguyên tên mẫu. Repository được ghi riêng, không ánh xạ vào MVC. |
| 33 | 25 | Singleton | 1 / 1 | 1 | 1/1 | Có cơ chế tái sử dụng Prisma Client trong client.ts. |
| 34 | — | MVC Architecture | — | — | — | Không có dòng MVC tương ứng. Repository ở dòng nguồn 26. |
| 35 | — | (trống) | — | — | — | — |
| 36 | 27 | Strategy | 1 / 1 | 1 | 1/1 | Kiểm hai chiến lược tính phí qua giao diện chung ShippingFeeStrategy. |
| 37 | 28 | Observer | 1 / 1 | 1 | 1/1 | Kiểm cơ chế đăng ký và hủy đăng ký qua test Observer. |
| 38 | 29 | Increment cuối | — | — | — | Mã chạy và demo có phạm vi xác minh khác nhau. |
| 39 | 30 | Traceability matrix | 1 / 1 | 1 | 1/1 | traceability-matrix.md có thể đối chiếu với đặc tả F03–F06. |
| 40 | 31 | Deployment Guide | 1 / 1 | 1 | 1/1 | Tài liệu triển khai tồn tại. Đã dùng hướng dẫn chạy cục bộ. |
| 41 | 32 | Source code + Build | 1 / 1 | 1 | 1/1 | Dựng môi trường, sinh Prisma Client và chạy Next cục bộ. Không kết luận về build trên Render. |
| 42 | 33 | Môi trường Deploy | 1 / 1 | 1 | 1/1 | Có phản hồi từ đầu mối Render khi xem. Không xác nhận SHA triển khai. |
| 43 | 34 | DB + account | 1 / 1 | 1 | 1/1 | Đã tạo dữ liệu mẫu trong cơ sở dữ liệu thử và kiểm tra phân vai. |
| 44 | 35 | Link demo + account | 1 / 1 | 1 | — | Có URL chạy thử. Chưa xác minh tài khoản hoặc phiên bản trên máy chủ công khai. |
| 45 | 36 | mức độ hoàn thành theo User Story / PBI ← Mức độ đặc tả User Story theo Feature | — | — | — | Nguồn gom theo tính năng F01–F07. Xem phụ lục, không suy Done theo Sprint. |
| 46 | — | Sprint 1 | — | — | — | Không quy đổi F01 thành Sprint 1. N3 bị chặn. |
| 47 | — | Sprint 2 | — | — | — | Không quy đổi F02 thành Sprint 2. N3 bị chặn. |
| 48 | 44 | Tổng hợp nhiệm vụ kỹ thuật | — | — | — | Đơn vị từng mục theo checklist. Không cộng tệp với ca kiểm thử. |
| 49 | 45 | Xây dựng backend API ← API Route Handler (route.ts) | 1 / 1 | 1 | 1/1 | Một route.ts cho health. Không bao gồm Server Actions. |
| 50 | 46 | Xây dựng giao diện UI ← Trang UI Next.js (page.tsx) | 17 / 17 | 17 | 4/4 | 17 page.tsx. Có đủ bốn trang đối chiếu prototype. |
| 51 | 47 | Thiết kế cơ sở dữ liệu ← Prisma model | 8 / 8 | 8 | — | Tám model Prisma theo schema. |
| 52 | 48 | Viết tài liệu ← Tài liệu Markdown trong docs/ | 14 / 14 | 16 | — | 16 Markdown trong docs. Riêng Product Vision và tài liệu mẫu thiết kế có trong mốc mới. |
| 53 | 49 | Kiểm thử ← Automated test declarations (test/it) | 155 / 155 | 159 | 159/159 | Đếm lời gọi it hoặc test đầu dòng, không tính RegExp.test. Chạy 144 ca nội bộ và 15 E2E. |
| 54 | 50 | Slide trình bày | 2 / 2 | 2 | 1/1 | Hai tệp PPTX, kiểm nội dung kịch bản Sprint 3 trang 17. |
| 55 | 51 | Video demo | 1 / 1 | 1 | 1/1 | Video dài 657,175 giây. Xem 12 khung lấy mẫu. |
| Ngoài mẫu | 16 | Presentation automated test declarations | 13 / 13 | 15 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 17 | Infrastructure automated test declarations | 37 / 37 | 35 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 18 | End-to-end test declarations | 15 / 15 | 15 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 26 | Repository Pattern | 1 / 1 | — | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 37 | F01 - Xác thực & hồ sơ | 3 / 3 | 3 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 38 | F02 - Nhân sự & phân tuyến | 5 / 5 | 5 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 39 | F03 - Quản lý đơn hàng | 5 / 5 | 5 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 40 | F04 - Vận hành vận chuyển | 5 / 5 | 5 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 41 | F05 - COD & báo cáo | 2 / 2 | 2 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 42 | F06 - Tra cứu công khai | 1 / 1 | 1 | — | Không có dòng riêng trong RR. |
| Ngoài mẫu | 43 | F07 - Hub & khu vực giao | 5 / 5 | 5 | — | Không có dòng riêng trong RR. |

### Phân bổ theo tám cột gốc

Bảng sau giữ thứ tự trong nguồn. Các ô trống vẫn trống trong Excel. Số ở cột người là số hoặc cờ do nhóm cung cấp. Không dùng để xếp hạng. Các ghi chú chứa thông tin truy cập đã được lược bỏ.

| Nguồn | RR | Nguyễn Hải Nam | Phạm Đức Anh | Đào Tiến Đạt | Hoàng Phú Bình | Nguyễn Minh Thái Sơn | Nguyễn Việt Dũng | Trương Hữu Việt Anh | Đàm Gia Huy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 8 | — | 1 | — | — | — | — | — | 1 |
| 3 | 9 | — | — | — | 1 | — | — | — | — |
| 4 | 10 | — | 1 | — | — | — | — | — | 1 |
| 5 | 11 | — | — | — | 1 | — | — | — | — |
| 6 | 12 | — | — | — | — | — | — | — | — |
| 7 | 13 | — | 1 | 1 | — | — | — | — | — |
| 8 | 14 | — | 1 | — | — | — | 1 | — | — |
| 9 | 15 | — | — | — | — | — | — | 1 | — |
| 10 | 16 | 1 | — | — | — | — | — | — | — |
| 11 | 17 | — | 1 | 1 | — | — | — | — | — |
| 12 | 18 | 1 | — | — | — | 1 | — | — | — |
| 13 | 19 | 1 | 1 | 1 | — | — | — | — | — |
| 14 | 20 | — | — | — | — | — | — | — | — |
| 15 | 22 | 1 | 1 | 1 | — | — | — | — | 1 |
| 16 | — | 1 | — | 1 | — | — | — | — | 1 |
| 17 | — | 1 | 1 | 1 | — | — | — | — | — |
| 18 | — | 1 | — | 1 | — | — | — | — | — |
| 19 | 26 | 1 | — | — | — | — | — | — | — |
| 20 | 27 | — | — | — | — | — | — | — | — |
| 21 | 28 | — | — | — | 1 | — | — | — | — |
| 22 | 29 | — | — | — | 1 | — | — | — | — |
| 23 | 30 | — | — | — | 1 | — | — | — | — |
| 24 | 32 | — | — | — | — | — | — | — | — |
| 25 | 33 | — | — | 1 | — | — | — | — | — |
| 26 | — | 1 | — | — | — | — | — | — | — |
| 27 | 36 | — | — | — | 1 | — | — | — | — |
| 28 | 37 | — | — | — | 1 | — | — | — | — |
| 29 | 38 | — | — | — | — | — | — | — | — |
| 30 | 39 | — | 1 | — | — | — | — | — | 1 |
| 31 | 40 | 1 | — | 1 | — | 1 | — | — | — |
| 32 | 41 | 1 | — | 1 | 1 | — | 1 | 1 | 1 |
| 33 | 42 | 1 | — | 1 | — | 1 | — | — | — |
| 34 | 43 | 1 | — | 1 | — | — | — | 1 | — |
| 35 | 44 | 1 | 1 | 1 | — | — | — | 1 | 1 |
| 36 | 45 | — | — | — | — | — | — | — | — |
| 37 | — | 1 | 1 | 1 | 1 | — | 1 | 1 | 1 |
| 38 | — | 1 | 1 | 1 | 1 | — | — | 1 | 1 |
| 39 | — | 1 | 1 | 1 | 1 | — | — | 1 | 1 |
| 40 | — | 1 | 1 | 1 | 1 | — | — | — | 1 |
| 41 | — | 1 | 1 | 1 | 1 | — | — | — | 1 |
| 42 | — | 1 | 1 | 1 | 1 | — | — | — | 1 |
| 43 | — | 1 | 1 | 1 | 1 | — | 1 | 1 | 1 |
| 44 | 48 | — | — | — | — | — | — | — | — |
| 45 | 49 | 1 | — | 1 | — | — | — | 1 | — |
| 46 | 50 | 1 | — | — | 1 | — | 1 | 1 | 1 |
| 47 | 51 | 1 | — | 1 | — | — | — | — | — |
| 48 | 52 | 1 | 1 | 1 | — | — | — | — | 1 |
| 49 | 53 | 1 | 1 | 1 | — | — | — | — | 1 |
| 50 | 54 | — | 1 | — | — | — | — | — | 1 |
| 51 | 55 | — | — | — | — | — | 1 | — | — |

### Ghi chú và liên kết sản phẩm

Giữ cả địa chỉ nhúng lẫn địa chỉ hiện chữ khi hai mục khác nhau. Link Git bổ sung trỏ tới snapshot đã chạy. N3 của UR và O54 của DR chỉ là địa chỉ đối chiếu có giới hạn quyền.

| Dòng | Mục gốc | Ghi chú nhóm | Vị trí hoặc mô tả sản phẩm | Link |
| --- | --- | --- | --- | --- |
| 2 | Product Backlog / Feature Specs (F01-F07) | Có 7 đặc tả phân hệ F01-F07. Số hoàn thành là số đặc tả hiện có. | docs/specs | [N2](https://github.com/love2206nm/IT3180_Project/tree/main/docs/specs) |
| 3 | Sprint Backlogs | — | Nhóm 15.xlsx | [N3](https://husteduvn.sharepoint.com/:x:/r/sites/20261-IT3180-172880-NhpmnCNPM/_layouts/15/doc2.aspx?sourcedoc=%7B12819F4B-BD60-4492-B525-F0EB619C4412%7D&file=Nh%C3%B3m%2015.xlsx&action=default&mobileredirect=true&wdOrigin=TEAMS-ASSIGN-CLIENT.ASSIGN-STUD-VIEW.STUD) |
| 4 | User Stories (F01-F07) | 26 User Story ID duy nhất; có 58 AC và 58 TC ID trong đặc tả. | docs/specs | [N4](https://github.com/love2206nm/IT3180_Project/tree/main/docs/specs) |
| 5 | Prototype / Wireframe | Prototype HTML tĩnh gồm 4 luồng: danh sách đơn, tạo đơn POS, nhập trạm và tra cứu công khai; dữ liệu minh họa, không kết nối backend. | docs/prototype-wireframe.html | [N5](https://github.com/love2206nm/IT3180_Project/blob/main/docs/prototype-wireframe.html) |
| 6 | UML Diagrams | — | — | — |
| 7 | Use Case Diagram | Sơ đồ Use Case dạng Mermaid trong docs/system/use_cases.md. | docs/system/use_cases.md | [N7](https://github.com/love2206nm/IT3180_Project/blob/main/docs/system/use_cases.md) |
| 8 | Activity Diagram | — | PlantUML Web Server activity_diagrams - Google Drive | [N8](https://www.plantuml.com/plantuml/uml/bLLFRzn45B_xKpoLItAYY2XKv42TNJiDIJRfngdWj79jnnwjFLwyupGh50dK0mU4H2KkAAh8ia8LHH658Y5sXJXCrEzXFWblx9djnDukpINApipxy_lpdkyEcPknF8aDHbWSWEanSaBO2Dh43JCtWN-_-0uUyDzf25TFYjbJ0gV5x19Y_ZV-VZMc4F4Bl6i7CJa9iX7SonyQnh1FwC0LqSF8zTD715ySk_4mq6vSLUXp0s3JzVfXbkRKRwLnci4xzXtRj5lY9ity89EdwsiVhDtPD40qbwJKRuHPjhrksze3FVhsxVNrbiXvA23Bm_VMpVVNJ3oqg5-lOgUKTTm4ISc86njd24n46WOYGBP8Ik5M9-8_KZWX_3a5bXNJSGBlWjdUs-xSAf5zk8Lq4HZnvpbunVHP3WmVfOgyj9Z-wG591cd6ghCD32B7iD89Nxqe-VRvNqYVnr_2P_cec7r9zGmVhGAB0WehBVvo5IEneAFbJuhPENbJbQhErRVu4mz5jOa7OJ7z5V68E8KdvbElgjciXlLsecBs0waUL24qn6TyJC1qUlUEDgjQ0SeFApiH_uE6RnFRwbgcOxKtrDFxEV-PGS8dsDpqaag0_OX81w8xf_ye3UPHMtXF8n4Wcu4JVW5kxXC6SHhArgXFZerwYvBCsI_WOPTFT0shi25B1uQAbgeXCRhM6FXiX3q9Si-zijlJl9Z-n20aRhf0l5OaD7vCwsIOdPQrkrlH8M694VHJMQA9IhQt21HA_iAL169W2hvB8nZoiHULM9_Y7K6dvJ0eaMyeb6847aKa3fHjl0WpbLY02HamNjGHMUMTfm15ATuZOZASuxt160bgi9TlfEvIJELiszn6RdgcurXx1uxaQ8TWtGIpQL3XC2A3GP219uPALghFWluEQqu641UphnPwVujNirDIaQeeaN2Pclj7Ji_Ux_RQrkxs0wlxgUxMceeD-HgkR4er5r_tzfbndN3PwfnT1yD_yo0Y29MMYbPpzPgShRhA2ndv15sa9kvWlrsIYTlaQwI0NsuiUZN4lg65Jxs8NsBkq_8EXpbNpE9CuVt_iIhPjDetfbER9cdbSaGVOdOoJ-PSFQPXrMoCioqv4l32PXbb9pv133YWUXoJihdAlVsed3psMjGciyk0TotdgDlf7LYTzdPdIpRGGBeyHtE2TFFeDiB_v0fGkGs1rT7JAHinF1FKNjHwbFXklWZgvgcjbwhlvJmfVpJTWTYGCobROwUjQXk-T6if9Yrctm_gS9ODslm3FOWGeqnG9SnBOtZkt787rHDqaBWOfdpC0B-NDLZNT3-hbx-Fdvi95VPUIAUsAQilQ09Cx9Dg2vu6oRK-TNCVObFgRHzTUzwaeJdhCfcQPic73WVlElPsTyzgBpUolWErj78WrJo_iKhN-jXgELYauVIpnT_CweTKdKa56_98P39TzTSeT_5T_94dyNy0) · [O8](https://drive.google.com/drive/folders/1c5qk9Js6V52wkw8dEDt9VGSt9ON2pNhC) |
| 9 | Class Diagram | — | PlantUML Web Server PlantUML Web Server | [N9](https://www.plantuml.com/plantuml/svg/hLbVSzis37_tdRy3pqzgqsJT7dsxNbLPRhmbZizsibjVShH4srmaqIEfP5xNxpvG52LIVvoasqj24J-080028FrHICnbdYPeGXBwIFZnCjzCM8ff5YHOY0d5EuxJuK1IcH0RXCwHng42Y2faGhOIIOOutUqbYYadaQGi6mx40yqE633eWAC7l2ChUGIPYewpNK9iHAHa-b9okiabcKKiMz6_2Ne_7EnfJ1193_A8Kf9k21V3mN1GIaIZKgSm0uKf4IFqTJX0MXow5OJhRmJQqtYC12oGxT0_ACkLg6AG90QnppUpPq4v2CrmIWpEp1zWnIV6uqiizatQ5lZd7Jm4T4zQWlOi0-H2_PiN6XWAPmaGrAwMJ9bFpu97PIxq_AeO6meOGLwn7SryEKOJB8cpbJD4XG-kUYJUcp7QC129ivgqsjF3WV0EMhG7zn482IyZJvVAPe1vP3GsWFmGms8BphOq8PxP_3kzimOs9bZf07YlGUcRJrZqOCzzK_5WNAu2zHKUZrZSSagNSt4SSo94orMSFT8iQi5ZghuZsPn_mjnLgTQaxVK6mBWPTcXx-QGN-qpORtJjkbcsPHw5FtrcDddX2sZxtq_OQxtn7UQDYOWuFQZ4r8auGocMqPu8NtlQCskyAwIwfdLCSSFZrsKPoI5t0JqeThkslYexv9oJJ5w-91s12dINaRWyhiyp29A1mbtPI5CMlUb7q_tkem1PdQYGw19iQFsY3Q8INWvgZwSa4-0y82rqwfzKKrRu-2dBCuYBQrZXMEcjJ0FgJ0bfK0xu24BafwEIMWuRj5Lvx1RsPyDH1bE4Wek8ouC2fKtLC02v8P_Yl_f86PD4z0HhX3C87DY-2kWryw2exqYfHrSodz8C9uhSbIKu-JE7gYs2cqa7DSNymUSSTX7xAYIzVKV6rr6uPgPe21ED3PmILkOE4dlWi80b2VG3f0c4W81QEeNog9Oj3EHjuIldP4cmO5c7u2MHESyM4ALWCAyN00itQ63DY2GUxnAi4-AoZCyYCKBMFuY-p6Z509JUr-G5fZXFPCSNTIUGrzaf8GTE7YdBHKV8DYH1RJyHruul-aeQPsmxI-6itlAa1mF57Eka730m08Gf17rJ4pW8FUmH-4og2D7zJSiR4D8h8g6JLMVtDSuG5LVGKPHEbp7HcuhhKv-1LLwGh2MJE0bwybf1B7mZ0arkw56wpp62wyR-76DC4FVsZjP1Q-MRW6LRobDzr9hjewPvbH5QH_yFo0Wr-Hrg7Sn-7q-8XCZyFu-TdQGi1u0AtvoBo1rESe9kDafvznfYb_XQiqU5TmDBMGx4q28pahRbTYGZlCpXxRxX344UnudmcDmJVg9ZiNlCbwbZ6lU6Ff9TO_40lKV1fBHosL-eJrdhQrr02Y6lwkvw6iBk_bmPKaw1tVHwtwjugnEfj_14r6tuCrnjcwSo8TbExeFM_1EDkwRtXQ3clAfPIPGd40ntBCbJehR_MxMcsf4BXnr_eac2DmdfWpbRA-AytWvEknACRd-YOzDyS5kgR6Tbh3CayetgVcKtbOelXBEEZD7l3aNTCWwz-zryulhHpH5MSVbQNu_XpI1NsRtX8PRjEWXdHPYfLW4QBgEB2pWPDz-wtYqWKIgPKY1F7Wz4l2ap1m71rKtVgEnFhcTpFRoy_NH_xS_zp-6odbYj_UbKVwukPuk5ffM6g2IMrTx83DQpkr2FPtFxw-ec-3MSD2LKry_d1DXCTfTHiWNBq5zhyI1ZVG_ww_7DxVf-UhEyduHN86dvkvujlmp3r9zTXPDxVxqEhnThFRSCrxVB-VqYd4zcyy_sdE4A_7aGNbsrDrKr_qQx5GWnbbs6GQZMxc5ojtKxN_YpShbwj0odjo2mjMv7PJQ2d6q4D_FfR7aTLk9-2ODr9QwGMBnrZTvVNBmTeVFp3yNmnr7n7ZBM_Sfme3v6CFdp-Rc1EXTv5wW5M5XzqnqxrrDhuMvmwtuw76ZIg0DVzyrZKvTFAcFZzxOwps3BBhdJ8cxBU59k4ohgFVPOfSbHDJd3WKjIAxtjuIjxd35SBjL0z5YqcwSoQwdZnSK7wqNHcJAjeZAIchDUdlI2QjAv6zJJrdMwDMdGxeuLeBDJBRLIrh0xbx5-CjFg6LE11JenMWU5SfgniVCOOyDSATRBI3_8UUMmOQQ_6JUVEHnPhLvYRBrwsCZHJwEoF1UjFVgXUk10Ms8MhgFTCerT1SVLrQlf2CLWvBltZmQoZ2aRRpVBodFgVW5bK4gM8hOjeaebhUAr_WZcI0eDbFu2OQv-6u0BAbWRsD7cY6OJjAKaYOlx2bHBgAiereKp1OSb26Sny0YMF6e6u6VmAC8u_1HmCHo0suehpd3m4ORmgyTmy2y0) · [O9](https://www.plantuml.com/plantuml/uml/bLLFRzn45B_xKpoLItAYY2XKv42TNJiDIJRfngdWj79jnnwjFLwyupGh50dK0mU4H2KkAAh8ia8LHH658Y5sXJXCrEzXFWblx9djnDukpINApipxy_lpdkyEcPknF8aDHbWSWEanSaBO2Dh43JCtWN-_-0uUyDzf25TFYjbJ0gV5x19Y_ZV-VZMc4F4Bl6i7CJa9iX7SonyQnh1FwC0LqSF8zTD715ySk_4mq6vSLUXp0s3JzVfXbkRKRwLnci4xzXtRj5lY9ity89EdwsiVhDtPD40qbwJKRuHPjhrksze3FVhsxVNrbiXvA23Bm_VMpVVNJ3oqg5-lOgUKTTm4ISc86njd24n46WOYGBP8Ik5M9-8_KZWX_3a5bXNJSGBlWjdUs-xSAf5zk8Lq4HZnvpbunVHP3WmVfOgyj9Z-wG591cd6ghCD32B7iD89Nxqe-VRvNqYVnr_2P_cec7r9zGmVhGAB0WehBVvo5IEneAFbJuhPENbJbQhErRVu4mz5jOa7OJ7z5V68E8KdvbElgjciXlLsecBs0waUL24qn6TyJC1qUlUEDgjQ0SeFApiH_uE6RnFRwbgcOxKtrDFxEV-PGS8dsDpqaag0_OX81w8xf_ye3UPHMtXF8n4Wcu4JVW5kxXC6SHhArgXFZerwYvBCsI_WOPTFT0shi25B1uQAbgeXCRhM6FXiX3q9Si-zijlJl9Z-n20aRhf0l5OaD7vCwsIOdPQrkrlH8M694VHJMQA9IhQt21HA_iAL169W2hvB8nZoiHULM9_Y7K6dvJ0eaMyeb6847aKa3fHjl0WpbLY02HamNjGHMUMTfm15ATuZOZASuxt160bgi9TlfEvIJELiszn6RdgcurXx1uxaQ8TWtGIpQL3XC2A3GP219uPALghFWluEQqu641UphnPwVujNirDIaQeeaN2Pclj7Ji_Ux_RQrkxs0wlxgUxMceeD-HgkR4er5r_tzfbndN3PwfnT1yD_yo0Y29MMYbPpzPgShRhA2ndv15sa9kvWlrsIYTlaQwI0NsuiUZN4lg65Jxs8NsBkq_8EXpbNpE9CuVt_iIhPjDetfbER9cdbSaGVOdOoJ-PSFQPXrMoCioqv4l32PXbb9pv133YWUXoJihdAlVsed3psMjGciyk0TotdgDlf7LYTzdPdIpRGGBeyHtE2TFFeDiB_v0fGkGs1rT7JAHinF1FKNjHwbFXklWZgvgcjbwhlvJmfVpJTWTYGCobROwUjQXk-T6if9Yrctm_gS9ODslm3FOWGeqnG9SnBOtZkt787rHDqaBWOfdpC0B-NDLZNT3-hbx-Fdvi95VPUIAUsAQilQ09Cx9Dg2vu6oRK-TNCVObFgRHzTUzwaeJdhCfcQPic73WVlElPsTyzgBpUolWErj78WrJo_iKhN-jXgELYauVIpnT_CweTKdKa56_98P39TzTSeT_5T_94dyNy0) |
| 10 | Sequence Diagram | Có Sequence Diagram Mermaid trong docs/system/actions_and_app_interactions.md và architecture_design.md. | docs/system/actions_and_app_interactions.md; docs/system/architecture_design.md; Commits: 05b801b | [N10](https://github.com/love2206nm/IT3180_Project/commit/05b801b14151fb530a53aa64e2e2037e2dee72ea) |
| 11 | Component / Architecture Diagram | Có Mermaid flowchart kiến trúc trong architecture_design.md; không khẳng định là UML component notation chuẩn. | docs/system/architecture_design.md; Commits: 1c12f17, b61f27a | [N11](https://github.com/love2206nm/IT3180_Project/commit/1c12f1734fca397d3f6dfc7d66821c8ab3b48128) |
| 12 | Deployment Diagram | Có sơ đồ triển khai Docker dạng Mermaid flowchart trong deployment_and_cost_estimation.md. | docs/system/deployment_and_cost_estimation.md; Commits: 6282f6f | [N12](https://github.com/love2206nm/IT3180_Project/commit/6282f6fb7250ad6c0beb1657ab65e02fecfb82d3) |
| 13 | Database ERD | ERD Mermaid trong database_design.md; Prisma schema có 8 model. | docs/system/database_design.md; src/infrastructure/database/prisma/schema.prisma; Commits: 1c12f17, 6282f6f, b61f27a | [N13](https://github.com/love2206nm/IT3180_Project/commit/1c12f1734fca397d3f6dfc7d66821c8ab3b48128) |
| 14 | Test | — | — | — |
| 15 | Functional test case IDs (trong đặc tả) | Đếm TC ID duy nhất trong F01-F07; không phải kết quả thực thi test. | docs/specs/F01-auth-and-profile.md; docs/specs/F02-staff-and-zone.md; docs/specs/F03-order-management.md; docs/specs/F04-shipment-operations.md; docs/specs/F05-cod-and-reporting.md; docs/specs/F06-public-tracking.md; docs/specs/F07-hub-and-zone.md; Commits: d8e0ad2, 1c12f17, 05b801b, 806afb5, b61f27a | [N15](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 16 | Presentation automated test declarations | Đếm lời gọi test()/it() trong tests/presentation; là khai báo, không phải kết quả chạy. | tests/presentation/actions.test.ts; tests/presentation/hooks-and-components.test.ts; Commits: d8e0ad2, 05b801b, b61f27a | [N16](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 17 | Infrastructure automated test declarations | Đếm lời gọi test()/it() trong tests/infrastructure; là khai báo, không phải kết quả chạy. | tests/infrastructure/repositories.test.ts; tests/infrastructure/security_and_config.test.ts; tests/infrastructure/mappers.test.ts; tests/infrastructure/prisma_schema.test.ts; Commits: c3669a3, 05b801b, 0608999, b61f27a | [N17](https://github.com/love2206nm/IT3180_Project/commit/c3669a3084ed9f3b590546d4dccd03ee6223a362) |
| 18 | End-to-end test declarations | Đếm lời gọi test()/it() trong tests/e2e; là khai báo, không phải kết quả chạy. | tests/e2e/delivery_hub_lifecycle.e2e.test.ts; Commits: 806afb5, b61f27a | [N18](https://github.com/love2206nm/IT3180_Project/commit/806afb5b19d2d48f7304d545682fc0915d2b807d) |
| 19 | Test data fixtures | Đếm fixture *.mock.ts trong tests/mock-data. | tests/mock-data/users.mock.ts; tests/mock-data/orders.mock.ts; tests/mock-data/settlements.mock.ts; tests/mock-data/zones.mock.ts; tests/mock-data/hubs.mock.ts; Commits: 806afb5 | [N19](https://github.com/love2206nm/IT3180_Project/commit/806afb5b19d2d48f7304d545682fc0915d2b807d) |
| 20 | Báo cáo kiểm thử | — | — | — |
| 21 | Test execution report | GitHub Actions run #58 trên main: PASS. Passed guardrails, Prisma validate/generate, PostgreSQL schema push/seed và npm run test:unit. Workflow không chạy E2E. | CI run #58 - PASS .github/workflows tests/domain tests/application tests/infrastructure tests/presentation | [N21](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) · [O21](https://github.com/love2206nm/IT3180_Project/tree/main/.github/workflows) · [P21](https://github.com/love2206nm/IT3180_Project/tree/main/tests/domain) · [Q21](https://github.com/love2206nm/IT3180_Project/tree/main/tests/application) · [R21](https://github.com/love2206nm/IT3180_Project/tree/main/tests/infrastructure) · [S21](https://github.com/love2206nm/IT3180_Project/tree/main/tests/presentation) |
| 22 | Bug report | Báo cáo lỗi trong phạm vi CI run #58: không có test thất bại/bug được phát hiện. Kết quả không khẳng định toàn hệ thống không có lỗi; E2E và kiểm thử thủ công chưa chạy. | CI run #58 - scoped bug status | [N22](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) |
| 23 | Evidence | Bằng chứng kiểm thử tự động gồm CI logs và các thư mục test. Health endpoint đã trả database connected; chưa có screenshot/manual UI evidence. | CI run #58 logs Health check - database connected tests/domain tests/application tests/infrastructure tests/presentation | [N23](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) · [O23](https://it3180-project.onrender.com/api/health) · [P23](https://github.com/love2206nm/IT3180_Project/tree/main/tests/domain) · [Q23](https://github.com/love2206nm/IT3180_Project/tree/main/tests/application) · [R23](https://github.com/love2206nm/IT3180_Project/tree/main/tests/infrastructure) · [S23](https://github.com/love2206nm/IT3180_Project/tree/main/tests/presentation) |
| 24 | Design pattern | — | — | — |
| 25 | Singleton | Prisma client được quản lý tập trung tại src/infrastructure/database/prisma/client.ts. | src/infrastructure/database/prisma/client.ts; Commits: b61f27a | [N25](https://github.com/love2206nm/IT3180_Project/commit/b61f27a5e3877b73d9ad3764438cc98619342324) |
| 26 | Repository Pattern | Có repository interfaces ở domain và Prisma repository implementations ở infrastructure. | src/domain/interface/repositories src/infrastructure/database/repositories | [N26](https://github.com/love2206nm/IT3180_Project/tree/main/src/domain/interface/repositories) · [O26](https://github.com/love2206nm/IT3180_Project/tree/main/src/infrastructure/database/repositories) |
| 27 | Strategy | — | src/domain/services/shipping-fee.strategy.ts src/application/use-cases/orders/create-order.use-case.ts tests/domain/shipping-fee-strategy.test.ts tests/application/order_use_cases.test.ts src/domain/constants/delivery-constraints.constant.ts docs/architecture/design-patterns.md | [N27](https://github.com/love2206nm/IT3180_Project/tree/main/src/domain/services) · [O27](https://github.com/love2206nm/IT3180_Project/tree/main/src/application/use-cases/orders) · [P27](https://github.com/love2206nm/IT3180_Project/tree/main/tests/domain) · [Q27](https://github.com/love2206nm/IT3180_Project/tree/main/tests/application) · [R27](https://github.com/love2206nm/IT3180_Project/tree/main/src/domain/constants) · [S27](https://github.com/love2206nm/IT3180_Project/tree/main/docs/architecture) |
| 28 | Observer | — | src/presentation/observers/order-status.observer.ts src/presentation/observers/order-status-events.ts src/presentation/actions/order.actions.ts src/presentation/actions/shipment.actions.ts src/presentation/constants/order-status-refresh-paths.constant.ts tests/presentation/order-status-observer.test.ts docs/architecture/design-patterns.md | [N28](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/observers) · [O28](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/observers) · [P28](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/actions) · [Q28](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/actions) · [R28](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/constants) · [S28](https://github.com/love2206nm/IT3180_Project/tree/main/tests/presentation) · [T28](https://github.com/love2206nm/IT3180_Project/tree/main/docs/architecture) |
| 29 | Increment cuối | — | — | — |
| 30 | Traceability matrix | docs/specs/traceability-matrix.md có trong HEAD. | docs/specs/traceability-matrix.md; Commits: d8e0ad2, 1c12f17 | [N30](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 31 | Deployment Guide | Có hướng dẫn trong docs/system/deployment_and_cost_estimation.md và deploy/. | docs/system/deployment_and_cost_estimation.md; deploy/docker-compose.yml; deploy/docker-entrypoint.sh; deploy/Dockerfile; deploy/tệp cấu hình.production.example; Commits: 67565aa, aef1c99, 6282f6f | [N31](https://github.com/love2206nm/IT3180_Project/commit/67565aaa55274deea8ccef86687abccab75d53f0) |
| 32 | Source code + Build | src/ và package.json có source/build scripts. | package.json; src/application/use-cases/auth/.gitkeep; src/application/use-cases/orders/get-order-detail.use-case.ts; src/domain/exceptions/index.ts; src/presentation/components/layout/shipper-bottom-nav.tsx; src/presentation/components/ui/kiot-summary-footer.tsx; src/app/(dashboard)/hub/cod-settlements/page.tsx; src/infrastructure/config/env.ts; (+207 files); Commits: d8e0ad2, dd137f5, ad74a54, b9b6ab0, 60934bb, 2b5c048, 6282f6f, 255b8c3, 05b801b, 806afb5, b61f27a | [N32](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 33 | Môi trường Deploy | Có Dockerfile, deploy/docker-compose.yml và render.yaml. | Dockerfile, cấu hình Compose, render.yaml và thiết lập triển khai. | [N33](https://github.com/love2206nm/IT3180_Project/commit/67565aaa55274deea8ccef86687abccab75d53f0) |
| 34 | DB + account | Có Prisma schema và seed script; tài khoản demo được mô tả trong README. | src/infrastructure/database/prisma/schema.prisma; src/infrastructure/database/prisma/seed.ts; Commits: dd137f5, 6282f6f, b61f27a | [N34](https://github.com/love2206nm/IT3180_Project/commit/dd137f5f6d4335d1d500b2021105af2dfd8624e4) |
| 35 | Link demo + account | README có hướng dẫn chạy cục bộ và dữ liệu dùng thử. Đã lược thông tin đăng nhập. | README.md | [N35](https://github.com/love2206nm/IT3180_Project/blob/main/README.md) · [O35](https://it3180-project.onrender.com/) |
| 36 | Mức độ đặc tả User Story theo Feature | Mỗi feature đếm User Story ID trong đặc tả; không phải tỷ lệ hoàn tất triển khai. | — | — |
| 37 | F01 - Xác thực & hồ sơ | 3 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: d8e0ad2, 1c12f17, dd137f5, ad74a54, b9b6ab0, 60934bb, 6282f6f, 05b801b, 806afb5, b61f27a | [N37](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 38 | F02 - Nhân sự & phân tuyến | 5 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: d8e0ad2, 1c12f17, dd137f5, 2b5c048, 6282f6f, 05b801b, 806afb5, b61f27a | [N38](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 39 | F03 - Quản lý đơn hàng | 5 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: d8e0ad2, 1c12f17, dd137f5, 60934bb, 2b5c048, 6282f6f, 05b801b, 806afb5, b61f27a | [N39](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 40 | F04 - Vận hành vận chuyển | 5 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: 650d1e8, d8e0ad2, 1c12f17, 60934bb, 2b5c048, 6282f6f, 05b801b, 806afb5, b61f27a | [N40](https://github.com/love2206nm/IT3180_Project/commit/650d1e88781126b7ee93a91351348f60f71e9deb) |
| 41 | F05 - COD & báo cáo | 2 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: 650d1e8, d8e0ad2, 1c12f17, 2b5c048, 6282f6f, 05b801b, 806afb5, b61f27a | [N41](https://github.com/love2206nm/IT3180_Project/commit/650d1e88781126b7ee93a91351348f60f71e9deb) |
| 42 | F06 - Tra cứu công khai | 1 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: d8e0ad2, 1c12f17, ad74a54, 60934bb, 6282f6f, 05b801b, 806afb5, b61f27a | [N42](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 43 | F07 - Hub & khu vực giao | 5 User Story ID trong đặc tả; đây là số lượng được đặc tả, không khẳng định AC đã nghiệm thu. | Commits: 650d1e8, d8e0ad2, 1c12f17, dd137f5, 2b5c048, 6282f6f, 255b8c3, 05b801b, 806afb5, 0608999, b61f27a | [N43](https://github.com/love2206nm/IT3180_Project/commit/650d1e88781126b7ee93a91351348f60f71e9deb) |
| 44 | Tổng hợp nhiệm vụ kỹ thuật | HEAD có 31 commit: 13 merge, 18 non-merge. Metrics đếm artifact trong repository. | — | — |
| 45 | API Route Handler (route.ts) | 1 route.ts trong src/app/api; không tính Server Actions thành endpoint độc lập. | src/app/api/health/route.ts; Commits: dd137f5, 6282f6f, b61f27a | [N45](https://github.com/love2206nm/IT3180_Project/commit/dd137f5f6d4335d1d500b2021105af2dfd8624e4) |
| 46 | Trang UI Next.js (page.tsx) | 17 file page.tsx trong src/app; không phải số component .tsx. | src/app/(dashboard)/hub/cod-settlements/page.tsx; src/app/(dashboard)/admin/hubs/page.tsx; src/app/shipper/deliveries/page.tsx; src/app/(auth)/login/page.tsx; src/app/profile/page.tsx; src/app/(dashboard)/orders/create/page.tsx; src/app/(dashboard)/orders/[trackingCode]/page.tsx; src/app/(dashboard)/shipments/returns/page.tsx; (+9 files); Commits: d8e0ad2, dd137f5, ad74a54, b9b6ab0, 60934bb, 2b5c048, 6282f6f, 05b801b | [N46](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 47 | Prisma model | 8 model trong schema.prisma: Hub, User, DeliveryZone, ShipperZone, Order, OrderStatusLog, CODSettlement, CODSettlementDetail. | src/infrastructure/database/prisma/schema.prisma; Commits: 6282f6f, b61f27a | [N47](https://github.com/love2206nm/IT3180_Project/commit/6282f6fb7250ad6c0beb1657ab65e02fecfb82d3) |
| 48 | Tài liệu Markdown trong docs/ | Đếm file Markdown được Git track trong docs/. | docs/system/use_cases.md; docs/specs/traceability-matrix.md; docs/system/actions_and_app_interactions.md; docs/system/architecture_design.md; docs/specs/F07-hub-and-zone.md; docs/specs/F04-shipment-operations.md; docs/specs/F05-cod-and-reporting.md; docs/system/database_design.md; (+6 files); Commits: 650d1e8, d8e0ad2, 1c12f17, 6282f6f, 05b801b, b61f27a | [N48](https://github.com/love2206nm/IT3180_Project/commit/650d1e88781126b7ee93a91351348f60f71e9deb) |
| 49 | Automated test declarations (test/it) | Đếm lời gọi test()/it() trong tests/**/*.test.ts; chưa chạy test suite trong bước này. | tests/infrastructure/repositories.test.ts; tests/application/staff_use_cases.test.ts; tests/infrastructure/security_and_config.test.ts; tests/presentation/actions.test.ts; tests/e2e/delivery_hub_lifecycle.e2e.test.ts; tests/application/dtos_validation.test.ts; tests/application/order_use_cases.test.ts; tests/application/shipment_use_cases.test.ts; (+7 files); Commits: d8e0ad2, c3669a3, 05b801b, 806afb5, 0608999, b61f27a | [N49](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) |
| 50 | Slide trình bày | Hai file báo cáo Sprint 2 và Sprint 3 trong docs/presentation/. | docs/presentation/Sprint3_Final_DeliveryHub_Report.pptx; docs/presentation/Sprint2_DeliveryHub_Report.pptx; Commits: 650d1e8, d8e0ad2 | [N50](https://github.com/love2206nm/IT3180_Project/commit/650d1e88781126b7ee93a91351348f60f71e9deb) |
| 51 | Video demo | — | — | [N51](https://drive.google.com/file/d/15QyKedVqdLAZiwbtxgarkjwiL62JewRI/view?usp=sharing) |
