# Danh mục minh chứng SE_02 của hồ sơ 202416568

Ngày 27/12/2026 theo giờ Việt Nam (UTC+7). Mã danh mục **EV-INDEX**. Bản này thống kê 75 tệp thành phần ở hai vai. Danh mục được kiểm tra riêng sau khi đăng.

Đọc [U-REPORT](https://drive.google.com/file/d/1Yrj5wVS9aA3QbgFQ8C5WPduNn_9x7O2c/view) để xem 7 US và 15 AC của SE_15. Đọc [D-REPORT](https://drive.google.com/file/d/1TWFpNWtrzM0t7QCy7NfhZ-NiOjp_LUJm/view) để xem truy vết, kết quả kiểm thử và bản vá SE_08. Các ca do tác nhân hỗ trợ chạy bằng dữ liệu thử. Sinh viên cần tự xác minh.

## Mốc mã nguồn

| Ký hiệu | Vai và nhóm | Bản được kiểm tra | Commit SHA |
| --- | --- | --- | --- |
| U | UR SE_15 | DeliveryHub, bản khảo sát | d6f3af68643c34ee9f697c58c4248b593ebc7238 |
| B | DR SE_08 | Cho & Nhận, bản gốc dùng để đối chứng | 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0 |
| F | DR SE_08 | Bản sửa cục bộ từ B, chưa đẩy lên kho nhóm | 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8 |

Ký hiệu B+F áp dụng cho tệp đối chiếu cả hai bản DR. Mốc V1 của hai nhóm là NOT PROVIDED, mốc V2 là AMBIGUOUS. Chưa thể kết luận mã nào là bản nộp chính thức.

## Tra cứu theo Finding ID

UR có 41 PASS và 15 FAIL trong 56 lượt hợp lệ. U38 được loại vì kỳ vọng không phù hợp. Có tám sai lệch, trong đó hai mục cuối đối chiếu với slide demo. Ở DR, D10 và D11 cùng nguyên nhân. D12 mô phỏng lỗi 503 khi ghi. Bản gốc đạt 11/14, bản sửa đạt 14/14. D15–D18 đạt 4/4 riêng trên bản sửa.

| Finding ID | Dòng Findings | Ca | Nội dung | Minh chứng chính |
| --- | --- | --- | --- | --- |
| 202416568-UR04-B03-01 | 7 | U05, U47 | Cước hụt tại ngưỡng 1.000 g | [U05-result](https://drive.google.com/file/d/1Nl_OZ_EF49gFxdbKDPrD4l01CtmUC8yT/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR04-B02-02 | 8 | U08, U44 | Cân vượt giới hạn bị đổi thành số nhỏ hơn | [U08-result](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR04-B02-03 | 9 | U09, U45 | Dấu âm của COD bị mất | [U09-result](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR02-B01-04 | 10 | U15, U46 | Cước tự tính vượt trần 10 triệu đồng | [U15-result](https://drive.google.com/file/d/10zdFr6Lq2dzm6dXlHGZo4tPPUoh7VQzd/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR05-B01-05 | 11 | U17, U43 | Nhân viên không thể gán người giao | [U17-dispatch](https://drive.google.com/file/d/1izQlxZJasF5ApXNf17hy6__JjhsP8xLx/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR03-B03-06 | 12 | U30, U31 | Nhãn mới nhất nằm ở sự kiện cũ nhất | [U30-latest](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR05-B02-07 | 13 | U41, U49 | Quét lại đơn vừa tạo mâu thuẫn kịch bản demo | [U49-rescan](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view), [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| 202416568-UR05-B02-08 | 14 | U57 | Đơn đã đối soát vẫn được tính vào số tiền cần nộp | [U57-eligible](https://drive.google.com/file/d/1nIIi4G_DQmfAUIpGQ2koutOdkIAhWMVl/view), [U-SUPP](https://drive.google.com/file/d/1HyipSZf2tWmk7pr8VKw_0FIDv9nVfM2W/view) |
| 202416568-DR07-01-01 | 7 | D10, D11 | Không xem được trang sau và không lọc được trạng thái đọc | [B-D10-bell](https://drive.google.com/file/d/1gPxfMlOPPM2lNXp8VzJXrpmeKe3Vu-rt/view), [F-D10-page2](https://drive.google.com/file/d/1kSRzy1K2CEUFpdzughDrnvc0h4UvxqAU/view), [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view), [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view), [D-PATCH-notifications](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view), [F-EXTRA](https://drive.google.com/file/d/1HmOjI2ir6YezK_Y4OU9GL_zPhQUwHoMB/view) |
| 202416568-DR03-01-02 | 8 | D12 | Chuyển trang dù thao tác đánh dấu thất bại | [B-D12-write-failed](https://drive.google.com/file/d/16bArjDflcNCghrSN-YE5kehhC1BXwDAs/view), [F-D12-write-failed](https://drive.google.com/file/d/1enhOx8ZmIjEf74m9FWYAbldzv7g_Xi-x/view), [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view), [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view), [D-PATCH-notifications](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view), [F-EXTRA](https://drive.google.com/file/d/1HmOjI2ir6YezK_Y4OU9GL_zPhQUwHoMB/view) |

## Kiểm tra quyền xem và nội dung

Đã mở độc lập 75/75 liên kết tệp từ 10:51:22 đến 10:52:04. Mỗi dòng ghi giờ kiểm trong ngày. “Đạt” nghĩa là người có liên kết xem được mà không cần đăng nhập, tiêu đề khớp và SHA-256 của tệp tải về trùng bản đã lọc. Cột cuối hiển thị 12 ký tự đầu của SHA-256. PASS và FAIL trong mô tả là kết quả nghiệp vụ, tách khỏi kết quả kiểm quyền xem.

Ảnh đã qua rà soát. U57 được che trường liên hệ. Nhật ký bỏ thông tin phiên và dữ liệu cấu hình. Báo cáo chia sẻ lược danh tính thành viên, phân bổ cá nhân và địa chỉ nội bộ. Bản vá chỉ chứa phần thay đổi của thành phần chuông thông báo.

## UR SE_15 (51 tệp)

[UR_SE_15](https://drive.google.com/drive/folders/1qrx_ldaCg_fGYqwQtaO83mhCNbaexW6S), [Logs](https://drive.google.com/drive/folders/1vCaF96jUjrBXrgM-C_Y8mbQOmUXSXhdB), [Screenshots](https://drive.google.com/drive/folders/1M_y2da-dISCBHLUcYJSLIf4ioM-bjtLS), [Test_Cases_Results](https://drive.google.com/drive/folders/1F3r2gv-NJbRKDKfvwOmEBPQPm4EbgsdW)

### Báo cáo, kết quả và nhật ký

| Evidence ID | Mốc | Mở tệp | Mô tả | Kiểm tra ẩn danh | SHA-256 rút gọn |
| --- | --- | --- | --- | --- | --- |
| U-REPORT | U | [SE_15_User_Review_Report.md](https://drive.google.com/file/d/1Yrj5wVS9aA3QbgFQ8C5WPduNn_9x7O2c/view) | Nghiệm thu 7 US, 15 AC, đối chiếu quy trình và 8 phát hiện. | Viewer, đạt lúc 10:51:48 | 1dd122206abc |
| U-CASES | U | [U-CASES.md](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) | U01–U50. Loại U38 do tiêu chí không phù hợp. 35 đạt và 14 trượt trên 49 lượt còn lại. | Viewer, đạt lúc 10:51:49 | ea2ac11c12e9 |
| U-HTTP | U | [U-HTTP.txt](https://drive.google.com/file/d/1EYIVm8_dJx6cpqGdv_z3K9LEMWsw6Smt/view) | Nhật ký phương thức, đường dẫn và trạng thái HTTP đã lọc. | Viewer, đạt lúc 10:51:22 | 637a5b68fbca |
| U-SUITES | U | [U-SUITES.txt](https://drive.google.com/file/d/1teZpEmMZ3Mzj9rYDvw9O_azn32cwJg-7/view) | Kết quả chạy lại 144 kiểm thử nội bộ và 15 E2E. | Viewer, đạt lúc 10:51:22 | cb25070033ed |
| U-SUPP | U | [U-SUPP.md](https://drive.google.com/file/d/1HyipSZf2tWmk7pr8VKw_0FIDv9nVfM2W/view) | U51–U57. Sáu lượt đạt. U57 trượt ở bước chọn đơn đã thu. | Viewer, đạt lúc 10:51:49 | e19c157b3b17 |

### Ảnh theo ca

| Evidence ID | Mốc | Mở tệp | Mô tả | Kiểm tra ẩn danh | SHA-256 rút gọn |
| --- | --- | --- | --- | --- | --- |
| U01-input | U | [U01-input.png](https://drive.google.com/file/d/1u52hLh9KNnA7-5OKvorJWCmCZicXMrJY/view) | PASS. Đơn chuẩn 1.000 g và COD 240.000 đ (dữ liệu nhập) | Viewer, đạt lúc 10:51:22 | 49972cf4b75b |
| U01-result | U | [U01-result.png](https://drive.google.com/file/d/1q8f4OZlxaCLBPd0NcL_u7q4UJkIcfYAw/view) | PASS. Đơn chuẩn 1.000 g và COD 240.000 đ (kết quả) | Viewer, đạt lúc 10:51:23 | b362bec50bfb |
| U02-result | U | [U02-result.png](https://drive.google.com/file/d/1TFEFx8l6DBAGTB_5PFIZ40nfMFQ9j44X/view) | PASS. Khối lượng 1.001 g, cước sang bậc tiếp (kết quả) | Viewer, đạt lúc 10:51:23 | b11f509633bb |
| U03-result | U | [U03-result.png](https://drive.google.com/file/d/1d7DRB747jSpwFHoTRtmJ4I3uShWQcrdP/view) | PASS. Kiện nhỏ nhất trong mẫu (kết quả) | Viewer, đạt lúc 10:51:24 | 52ea138f5a31 |
| U04-result | U | [U04-result.png](https://drive.google.com/file/d/1yFgNizd9Fj193WhXwiDe9TqF1KIlsYjn/view) | PASS. Ngưỡng đúng 50.000 g (kết quả) | Viewer, đạt lúc 10:51:25 | fe591e0cee3d |
| U05-input | U | [U05-input.png](https://drive.google.com/file/d/1v8fVdmuPt2C7tsR_rIZUobVYtGbyXjYA/view) | FAIL. Quy đổi 1.000,4 g, thu thiếu 5.000 đ (dữ liệu nhập) | Viewer, đạt lúc 10:51:25 | 44a0c4d00f79 |
| U05-result | U | [U05-result.png](https://drive.google.com/file/d/1Nl_OZ_EF49gFxdbKDPrD4l01CtmUC8yT/view) | FAIL. Quy đổi 1.000,4 g, thu thiếu 5.000 đ (kết quả) | Viewer, đạt lúc 10:51:25 | 09632b58640c |
| U06-input | U | [U06-input.png](https://drive.google.com/file/d/1KdFitAtE0AFTj1Zr0Z7eI3PsWer2Ms7a/view) | PASS. Đối chứng quy đổi đúng 1.000 g (dữ liệu nhập) | Viewer, đạt lúc 10:51:26 | 15d96f64a54c |
| U06-result | U | [U06-result.png](https://drive.google.com/file/d/1YVhQqr5uKetyzO8j22zvH09PtJ1L9SSU/view) | PASS. Đối chứng quy đổi đúng 1.000 g (kết quả) | Viewer, đạt lúc 10:51:27 | 27d03fd78a1e |
| U08-input | U | [U08-input.png](https://drive.google.com/file/d/1rRaiUvnVyp7jrekRZZp3WbhbQ30hgQY8/view) | FAIL. Nhập 50.001 g, phiếu vẫn phát hành (dữ liệu nhập) | Viewer, đạt lúc 10:51:27 | 65db8ffa5d6d |
| U08-result | U | [U08-result.png](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view) | FAIL. Nhập 50.001 g, phiếu vẫn phát hành (kết quả) | Viewer, đạt lúc 10:51:28 | d5d56acf75cc |
| U09-input | U | [U09-input.png](https://drive.google.com/file/d/1a0m7SWVJWlcbRn_twwyW9qaWExNnq_SJ/view) | FAIL. COD âm trở thành khoản thu dương (dữ liệu nhập) | Viewer, đạt lúc 10:51:29 | 3eb15d4cf89a |
| U09-result | U | [U09-result.png](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view) | FAIL. COD âm trở thành khoản thu dương (kết quả) | Viewer, đạt lúc 10:51:29 | bd21d2c13f38 |
| U10-result | U | [U10-result.png](https://drive.google.com/file/d/1gKqCjQ293K7_j0JrekCdqx6YewIoN9tD/view) | PASS. COD 50.000.001 đ bị chặn (kết quả) | Viewer, đạt lúc 10:51:30 | 84158f2d0b41 |
| U15-input | U | [U15-input.png](https://drive.google.com/file/d/1NoeQ3h9iCkxzP4OosOA06sRdwmL--GhO/view) | FAIL. Cước tự tính 16.010.000 đ vẫn được lưu (dữ liệu nhập) | Viewer, đạt lúc 10:51:30 | de7c4ea0c042 |
| U15-result | U | [U15-result.png](https://drive.google.com/file/d/10zdFr6Lq2dzm6dXlHGZo4tPPUoh7VQzd/view) | FAIL. Cước tự tính 16.010.000 đ vẫn được lưu (kết quả) | Viewer, đạt lúc 10:51:31 | d14b59f57fae |
| U16-list | U | [U16-list.png](https://drive.google.com/file/d/19z92OGp7dOpFRZqugqhP0T9DMFyZ1ti_/view) | PASS. Đối chiếu đơn trên danh sách | Viewer, đạt lúc 10:51:31 | 608d67557194 |
| U17-dispatch | U | [U17-dispatch.png](https://drive.google.com/file/d/1izQlxZJasF5ApXNf17hy6__JjhsP8xLx/view) | FAIL. Nhân viên thiếu lựa chọn người giao | Viewer, đạt lúc 10:51:32 | 0be5ac907ad3 |
| U18-dispatch | U | [U18-dispatch.png](https://drive.google.com/file/d/1AJ4MSeAJoT8oJkO3nNLU5o1PBcBAa3sc/view) | PASS. Quản lý gán được ba đơn | Viewer, đạt lúc 10:51:32 | ac6554bc9b18 |
| U21-inbound | U | [U21-inbound.png](https://drive.google.com/file/d/1QttJabv4TyRqgYlrhE2ylFZYEQg_-zCu/view) | PASS. Nhập kho với mã không có | Viewer, đạt lúc 10:51:33 | 49457e0c7935 |
| U22-cod | U | [U22-cod.png](https://drive.google.com/file/d/1qlCCApLGlQzJ0Ob2Ft-1cFi05nVo8hTp/view) | PASS. Chuyến giao và kiểm tra tiền thu sai (nhập tiền) | Viewer, đạt lúc 10:51:33 | d55865fa235e |
| U22-route | U | [U22-route.png](https://drive.google.com/file/d/1VaTGKq-tzU_v-nob5hHhfPsKxkNuoKga/view) | PASS. Chuyến giao và kiểm tra tiền thu sai (tuyến giao) | Viewer, đạt lúc 10:51:34 | 3ec0f4ad3771 |
| U23-pod | U | [U23-pod.png](https://drive.google.com/file/d/1fgMDxxVfbc-k_nJvisSz-QwlwpFMv0x6/view) | PASS. Chặn địa chỉ ảnh giao hàng không hợp lệ | Viewer, đạt lúc 10:51:35 | 45fa4a04ecec |
| U24-done | U | [U24-done.png](https://drive.google.com/file/d/1m2oxeRm11cIl6o9p7j5OtowJCLjizvD0/view) | PASS. Xác nhận giao, ảnh thử và tọa độ giả lập (sau xác nhận) | Viewer, đạt lúc 10:51:35 | 59a2459f1f01 |
| U24-ready | U | [U24-ready.png](https://drive.google.com/file/d/1cAgnsjVIFLqHAUaQvoh_MzPeZmUtazU5/view) | PASS. Xác nhận giao, ảnh thử và tọa độ giả lập (trước xác nhận) | Viewer, đạt lúc 10:51:36 | 08bb5b2fd5c3 |
| U25-public | U | [U25-public.png](https://drive.google.com/file/d/1EOsWAD7Ab436uBlLc_jHkTAl86-FW9f8/view) | PASS. Lịch sử công khai đã che thông tin | Viewer, đạt lúc 10:51:37 | 726ffe2193f5 |
| U26-error | U | [U26-error.png](https://drive.google.com/file/d/14G-SzuPZECYKs8C8fhrPetF2SdoIe_YI/view) | PASS. Mã tra cứu không hợp lệ | Viewer, đạt lúc 10:51:37 | bf3cab3954ff |
| U27-error | U | [U27-error.png](https://drive.google.com/file/d/1mxu6rxERklFbVxoC3XYpBEgq_ho_O3hV/view) | PASS. Phản hồi khi không tra được mã | Viewer, đạt lúc 10:51:37 | 2022870b0ec9 |
| U28-detail | U | [U28-detail.png](https://drive.google.com/file/d/1DLsArwpl__MpwZz9iFQY_aKA00GXtAnJ/view) | PASS. Đối chiếu trạng thái và ba mốc giao | Viewer, đạt lúc 10:51:38 | 995e8e872166 |
| U29-scan | U | [U29-scan.png](https://drive.google.com/file/d/1Y_A9o9hqMlOwxOgYGdQY0RX5ZFiC8YHB/view) | PASS. Quét lại đơn đã kết thúc | Viewer, đạt lúc 10:51:38 | c60c748fbbfc |
| U30-latest | U | [U30-latest.png](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view) | FAIL. Nhãn mới nhất của đơn đã giao | Viewer, đạt lúc 10:51:39 | d8d1daf8dcfe |
| U31-latest | U | [U31-latest.png](https://drive.google.com/file/d/1CISdlsp8kvGZucdUHZi7wxGcCHaWg2yZ/view) | FAIL. Nhãn mới nhất của đơn đang giao | Viewer, đạt lúc 10:51:40 | 7a301be894e7 |
| U32-latest | U | [U32-latest.png](https://drive.google.com/file/d/1S7wRm7wpj2NvsBmAaoxeHxHR1vjBGvNN/view) | PASS. Đơn chỉ có một mốc làm đối chứng | Viewer, đạt lúc 10:51:40 | 0a120d94b5cd |
| U33-create | U | [U33-create.png](https://drive.google.com/file/d/1H6PS6M5xNVcZqjC0GNw3QsAkXmLMMKQK/view) | PASS. Lập phiên COD 240.000 đ | Viewer, đạt lúc 10:51:40 | 2a20dc4b6bbe |
| U34-duplicate | U | [U34-duplicate.png](https://drive.google.com/file/d/19MtE6AEIvYOyqa1Fj5x7r9Hggcx3E9o6/view) | PASS. Chặn phiên trùng trong lúc chờ | Viewer, đạt lúc 10:51:42 | 0479991db952 |
| U35-confirm | U | [U35-confirm.png](https://drive.google.com/file/d/17IE2EyZ5826nuOlh6Z9VspwM_VpTIi7k/view) | PASS. Duyệt đúng quản lý cùng trạm | Viewer, đạt lúc 10:51:42 | f21ef4216bdd |
| U36-after | U | [U36-after.png](https://drive.google.com/file/d/1hxsLkReo9sAyXNNQQPJFgiZFc2Gl3IUv/view) | PASS. Chặn nộp lại sau khi xác nhận | Viewer, đạt lúc 10:51:42 | 0479991db952 |
| U37-zeros | U | [U37-zeros.png](https://drive.google.com/file/d/1z7kM0MQUP5os7aMIu-KTg63DF4LoRcEp/view) | PASS. Bỏ số 0 đứng đầu khi nhập tiền | Viewer, đạt lúc 10:51:43 | 28cd91b60b7e |
| U38-header | U | [U38-header.png](https://drive.google.com/file/d/1PEV4xS4OyLJ-VzB__IimJaCvkCOCMSIa/view) | LOẠI. Kiểm menu tại trang chủ, thay bằng U48 | Viewer, đạt lúc 10:51:44 | 84b9389ffb60 |
| U40-scan | U | [U40-scan.png](https://drive.google.com/file/d/1b8jaZ0HpkCocf6btSrwA8u9eI96E5-RI/view) | PASS. Nhập kho từ trạng thái CREATED | Viewer, đạt lúc 10:51:44 | 6661aa988cda |
| U41-rescan | U | [U41-rescan.png](https://drive.google.com/file/d/1bvxZTfy8Ycg77bQ71laysM4khxFx5X1z/view) | FAIL. Quét lại theo trình tự slide, xem thêm U49 | Viewer, đạt lúc 10:51:45 | 4753dfb4853f |
| U43-staff | U | [U43-staff.png](https://drive.google.com/file/d/1H7NoiKqJWMGsxhAkB6Y1TgQ-Lg1LXU-l/view) | FAIL. Lặp với nhân viên và hai người giao hợp lệ | Viewer, đạt lúc 10:51:46 | 2b46ee3388ac |
| U48-home | U | [U48-home.png](https://drive.google.com/file/d/1HwpNcPqkLR4AxR1kqb98svvzV3hPrKG0/view) | PASS. Phiên vẫn hợp lệ khi trở về bàn làm việc | Viewer, đạt lúc 10:51:45 | 022277b7b696 |
| U49-rescan | U | [U49-rescan.png](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view) | FAIL. Đợi đủ phản hồi khi quét lại đơn tại kho | Viewer, đạt lúc 10:51:46 | 57c24d8420df |
| U50-search | U | [U50-search.png](https://drive.google.com/file/d/1bfrkJbVGf2mD__EQvdNn-m0Mzd-y44ZG/view) | PASS. Tìm đơn theo tên khách trong dữ liệu thử | Viewer, đạt lúc 10:51:47 | ed68b9533188 |
| U57-eligible | U | [U57-eligible.png](https://drive.google.com/file/d/1nIIi4G_DQmfAUIpGQ2koutOdkIAhWMVl/view) | FAIL. Hai đơn đã thu vẫn cộng 250.000 đ vào tổng. Đã che phần liên hệ. | Viewer, đạt lúc 10:51:47 | 9ad4eb6cb8bc |

## DR SE_08 (24 tệp)

[DR_SE_08](https://drive.google.com/drive/folders/1_X0dh34DBiIuuhY6Zcpxr1z6DkRaAErA), [Code_Patches](https://drive.google.com/drive/folders/1SqJAMB2L6qDpeMXxDxKzqU-TntwO3p24), [Logs](https://drive.google.com/drive/folders/1Crkh2xOQdbXcPmQAfoemuVqbQpGE_me1), [Screenshots](https://drive.google.com/drive/folders/1eezHan_0-P_5_T2fBwGTCbSAX2fNGcGr), [Test_Results](https://drive.google.com/drive/folders/1n-dIf8Q9Tx7nXlAqaQgYMjghWht00GW7)

### Báo cáo, kết quả và nhật ký kèm bản vá

| Evidence ID | Mốc | Mở tệp | Mô tả | Kiểm tra ẩn danh | SHA-256 rút gọn |
| --- | --- | --- | --- | --- | --- |
| D-REPORT | B+F | [SE_08_Developer_Review_Report.md](https://drive.google.com/file/d/1TWFpNWtrzM0t7QCy7NfhZ-NiOjp_LUJm/view) | Kiến trúc, dữ liệu, truy vết, đóng góp và hai sửa đổi L2. | Viewer, đạt lúc 10:52:03 | 5eeedf8b3842 |
| B-HTTP | B | [B-HTTP.txt](https://drive.google.com/file/d/1073oGwjDV_MxUP5O3YRarnn4jCgVoUz8/view) | Nhật ký phương thức, đường dẫn và trạng thái HTTP đã lọc. | Viewer, đạt lúc 10:51:50 | 9e621445f6c8 |
| B-SUITES | B | [B-SUITES.txt](https://drive.google.com/file/d/1O5zdNmey27yVGCr-B9riUxrlH893hF8x/view) | Kết quả 20 ca frontend, 87 ca pytest và 155 ca hệ thống. | Viewer, đạt lúc 10:51:51 | 30b2ab62ee8c |
| D-BASE | B | [D-BASE.md](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) | D01–D14 trên bản gốc. Đạt 11/14. D10, D11 và D12 trượt. | Viewer, đạt lúc 10:52:03 | e7857c3a31c9 |
| D-FIX | F | [D-FIX.md](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) | Cùng D01–D14 trên bản sửa. Đạt 14/14. | Viewer, đạt lúc 10:52:04 | 1184f43cf5f5 |
| D-PATCH-notifications | B+F | [D-PATCH-notifications.patch](https://drive.google.com/file/d/1gM5FYAHR94heikvM5wyDoJr0ADQkyUPy/view) | Bản vá chuông thông báo trong header.js. Đã kiểm khả năng áp dụng trên bản gốc. | Viewer, đạt lúc 10:51:49 | 690c72a098ff |
| F-EXTRA | F | [F-EXTRA.md](https://drive.google.com/file/d/1HmOjI2ir6YezK_Y4OU9GL_zPhQUwHoMB/view) | Chỉ chạy trên bản sửa. Đạt 4/4 ca D15–D18 về phân trang, xử lý chậm và thử lại. | Viewer, đạt lúc 10:51:51 | db01c24ea33a |
| F-HTTP | F | [F-HTTP.txt](https://drive.google.com/file/d/1pyePWsTso4ebohJPm35nQ8Yfhb1f1KhT/view) | Nhật ký phương thức, đường dẫn và trạng thái HTTP đã lọc. | Viewer, đạt lúc 10:51:52 | c7f702e4cdd4 |
| F-SUITES | F | [F-SUITES.txt](https://drive.google.com/file/d/1LP7IA-ukYVQO0Jaf6eWSFwNlqmqeAjjx/view) | Kết quả 20 ca frontend, 87 ca pytest và 155 ca hệ thống. | Viewer, đạt lúc 10:51:53 | 6ee2586066e9 |

### Ảnh theo ca

| Evidence ID | Mốc | Mở tệp | Mô tả | Kiểm tra ẩn danh | SHA-256 rút gọn |
| --- | --- | --- | --- | --- | --- |
| B-D04-complete | B | [B-D04-complete.png](https://drive.google.com/file/d/1QXpEg3ULPo2T3s3Oc4DGkQmoqXJ3fDGn/view) | PASS. Hoàn tất trao đồ và kiểm đếm đánh giá (trước đánh giá) | Viewer, đạt lúc 10:51:53 | c6a6e2219ebf |
| B-D04-rated | B | [B-D04-rated.png](https://drive.google.com/file/d/1xUDti8CuBrgqlmTwbwRYdXbLXykiaC0M/view) | PASS. Hoàn tất trao đồ và kiểm đếm đánh giá (sau đánh giá) | Viewer, đạt lúc 10:51:54 | 056e6dd631eb |
| B-D05-receiver | B | [B-D05-receiver.png](https://drive.google.com/file/d/1bDSjkeIngN6RJIoDleROY_xDx6jtDc0R/view) | PASS. Trạng thái cuối từ phía người nhận | Viewer, đạt lúc 10:51:54 | 1185562ad630 |
| B-D08-expired | B | [B-D08-expired.png](https://drive.google.com/file/d/1UYBOLE6hrwDW76u8ZygUCyf_PQFQob2s/view) | PASS. Phản hồi khi phiên hết hạn giả lập | Viewer, đạt lúc 10:51:54 | 92d8dc69b021 |
| B-D10-bell | B | [B-D10-bell.png](https://drive.google.com/file/d/1gPxfMlOPPM2lNXp8VzJXrpmeKe3Vu-rt/view) | FAIL. Khả năng xem thông báo thứ 13 (trang đầu) | Viewer, đạt lúc 10:51:56 | d605ecc33b3c |
| B-D12-write-failed | B | [B-D12-write-failed.png](https://drive.google.com/file/d/16bArjDflcNCghrSN-YE5kehhC1BXwDAs/view) | FAIL. Xử lý khi đánh dấu đã đọc nhận lỗi 503 giả lập | Viewer, đạt lúc 10:51:56 | 93635f5ef58e |
| F-D04-complete | F | [F-D04-complete.png](https://drive.google.com/file/d/1h0dlJjNlnX4RSMziOMgy566e1N510P0Y/view) | PASS. Hoàn tất trao đồ và kiểm đếm đánh giá (trước đánh giá) | Viewer, đạt lúc 10:51:56 | a1ecdf0d1382 |
| F-D04-rated | F | [F-D04-rated.png](https://drive.google.com/file/d/1Tmim_BqT6nRoA7ARVQbTv2klElyb5mFT/view) | PASS. Hoàn tất trao đồ và kiểm đếm đánh giá (sau đánh giá) | Viewer, đạt lúc 10:51:57 | 27425e3ba9a3 |
| F-D05-receiver | F | [F-D05-receiver.png](https://drive.google.com/file/d/1h2GwhyQThSlxC5DEa6uXSHkeTDzIKepq/view) | PASS. Trạng thái cuối từ phía người nhận | Viewer, đạt lúc 10:51:57 | 801923ca7aca |
| F-D08-expired | F | [F-D08-expired.png](https://drive.google.com/file/d/1xPb3QV6JwGET6jkdSdxd8zxuiKUtWTef/view) | PASS. Phản hồi khi phiên hết hạn giả lập | Viewer, đạt lúc 10:51:58 | 92d8dc69b021 |
| F-D10-bell | F | [F-D10-bell.png](https://drive.google.com/file/d/1rle8eEG8bFy5tvB0SLxH62Nc3q28qYkA/view) | PASS. Khả năng xem thông báo thứ 13 (trang đầu) | Viewer, đạt lúc 10:52:00 | 0d63ea79068c |
| F-D10-page2 | F | [F-D10-page2.png](https://drive.google.com/file/d/1kSRzy1K2CEUFpdzughDrnvc0h4UvxqAU/view) | PASS. Khả năng xem thông báo thứ 13 (trang hai) | Viewer, đạt lúc 10:51:59 | 9d5d635bc7e3 |
| F-D11-read | F | [F-D11-read.png](https://drive.google.com/file/d/1Uddwcg7WxLRUQXDD-tyYgU0RkdMOhBGE/view) | PASS. Lọc theo trạng thái đọc và giữ tổng chưa đọc (đã đọc) | Viewer, đạt lúc 10:52:00 | 9fa481487691 |
| F-D11-unread | F | [F-D11-unread.png](https://drive.google.com/file/d/1ABEZWRAO_VDKK-IwHVsa_tB1z_nfJUky/view) | PASS. Lọc theo trạng thái đọc và giữ tổng chưa đọc (chưa đọc) | Viewer, đạt lúc 10:52:02 | ccbd497a17a5 |
| F-D12-write-failed | F | [F-D12-write-failed.png](https://drive.google.com/file/d/1enhOx8ZmIjEf74m9FWYAbldzv7g_Xi-x/view) | PASS. Xử lý khi đánh dấu đã đọc nhận lỗi 503 giả lập | Viewer, đạt lúc 10:52:03 | 8d69dcd0829f |

## Ảnh gốc giữ riêng

Tám ảnh sau có trường thông tin liên hệ thử. Không đăng ảnh hoặc đường dẫn cục bộ. Dùng phần kết quả đã lọc để đối chiếu. Những ảnh này không nằm trong 75 tệp ở trên.

| Mã loại trừ | Vai và nhóm | Mốc | Ca | Quyền | Bản đối chiếu |
| --- | --- | --- | --- | --- | --- |
| R-F-D03 | DR SE_08 | F | D03 | RESTRICTED | [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) |
| R-B-D03 | DR SE_08 | B | D03 | RESTRICTED | [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) |
| R-F-D04 | DR SE_08 | F | D04 | RESTRICTED | [D-FIX](https://drive.google.com/file/d/1QFGGrESlQYwXw79b8lamJezprzMdEiHF/view) |
| R-B-D04 | DR SE_08 | B | D04 | RESTRICTED | [D-BASE](https://drive.google.com/file/d/1m9_nvw_C8kreJM68oEHIUciuhtLb10KF/view) |
| R-U-U44 | UR SE_15 | U | U44 | RESTRICTED | [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| R-U-U45 | UR SE_15 | U | U45 | RESTRICTED | [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| R-U-U46 | UR SE_15 | U | U46 | RESTRICTED | [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
| R-U-U47 | UR SE_15 | U | U47 | RESTRICTED | [U-CASES](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view) |
