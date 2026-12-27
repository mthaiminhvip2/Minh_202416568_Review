# U-CASES · UR · Delivery Hub

Ngày 27/12/2026, giờ Việt Nam (UTC+7). Tất cả tài khoản, đơn và giao dịch dùng cho kiểm thử cô lập. Tác nhân hỗ trợ chạy, sinh viên cần tự xác minh.

Commit d6f3af68643c34ee9f697c58c4248b593ebc7238. Mốc khảo sát, chưa có căn cứ xác nhận V1/V2.

50 phép đo thô, 35 PASS và 15 FAIL. U38 kiểm sai tiêu chí. Sau khi loại U38 còn 49 lượt hợp lệ gồm 35 PASS, 14 FAIL thuộc 7 phát hiện. Ca lặp giữ nguyên mã phát hiện.

U38 yêu cầu menu Đơn hàng trên trang chủ trong khi trang này có đường về bàn làm việc. U48 kiểm đúng việc duy trì phiên. U41 đọc thông báo trước khi xử lý xong, xem ảnh và U49 đã chờ kết quả. U50 tìm bằng số điện thoại thử của người nhận, đối chiếu tên hiển thị. GPS và URL biên nhận tại U24 là dữ liệu mô phỏng.

Hướng dẫn tái lập trên CSDL thử riêng có hai người giao đang hoạt động. Nhập phiếu gửi và nhận với tên mẫu, hai số di động 10 chữ số thử khác nhau, cùng trạm. Ghi mã mới cho từng lần. Thử nhập nguyên chuỗi ở U08, U09 và gõ tuần tự ở U44. Với U45 chèn cả chuỗi âm. Dùng mã U01 cho bàn giao, tra cứu và đối soát. Ảnh giao diện đã che một số vùng.

| Ca | Giờ | Kết quả thô | Finding ID đối chiếu |
| --- | --- | --- | --- |
| U01 | 04:37:14 | PASS | — |
| U02 | 04:37:23 | PASS | — |
| U03 | 04:37:30 | PASS | — |
| U04 | 04:37:37 | PASS | — |
| U05 | 04:37:44 | FAIL | 202416568-UR04-B03-01 |
| U06 | 04:37:49 | PASS | — |
| U07 | 04:37:54 | PASS | — |
| U08 | 04:37:59 | FAIL | 202416568-UR04-B02-02 |
| U09 | 04:38:04 | FAIL | 202416568-UR04-B02-03 |
| U10 | 04:38:10 | PASS | — |
| U11 | 04:38:14 | PASS | — |
| U12 | 04:38:20 | PASS | — |
| U13 | 04:38:26 | PASS | — |
| U14 | 04:38:31 | PASS | — |
| U15 | 04:38:40 | FAIL | 202416568-UR02-B01-04 |
| U16 | 04:39:19 | PASS | — |
| U17 | 04:39:23 | FAIL | 202416568-UR05-B01-05 |
| U18 | 04:39:28 | PASS | — |
| U19 | 04:39:30 | PASS | — |
| U20 | 04:39:39 | PASS | — |
| U21 | 04:39:43 | PASS | — |
| U22 | 04:41:16 | PASS | — |
| U23 | 04:41:19 | PASS | — |
| U24 | 04:41:22 | PASS | — |
| U25 | 04:41:33 | PASS | — |
| U26 | 04:41:42 | PASS | — |
| U27 | 04:41:49 | PASS | — |
| U28 | 04:42:12 | PASS | — |
| U29 | 04:42:22 | PASS | — |
| U30 | 04:46:30 | FAIL | 202416568-UR03-B03-06 |
| U31 | 04:46:33 | FAIL | 202416568-UR03-B03-06 |
| U32 | 04:46:36 | PASS | — |
| U33 | 04:46:59 | PASS | — |
| U34 | 04:47:05 | PASS | — |
| U35 | 04:47:21 | PASS | — |
| U36 | 04:47:28 | PASS | — |
| U37 | 04:51:48 | PASS | — |
| U38 | 04:52:01 | FAIL | Loại trừ theo U48 |
| U39 | 04:52:04 | PASS | — |
| U40 | 04:52:10 | PASS | — |
| U41 | 04:52:16 | FAIL | 202416568-UR05-B02-07 |
| U42 | 04:52:28 | PASS | — |
| U43 | 04:52:35 | FAIL | 202416568-UR05-B01-05 |
| U44 | 04:52:42 | FAIL | 202416568-UR04-B02-02 |
| U45 | 04:52:47 | FAIL | 202416568-UR04-B02-03 |
| U46 | 04:52:52 | FAIL | 202416568-UR02-B01-04 |
| U47 | 04:52:56 | FAIL | 202416568-UR04-B03-01 |
| U48 | 04:57:09 | PASS | — |
| U49 | 04:57:11 | FAIL | 202416568-UR05-B02-07 |
| U50 | 04:59:09 | PASS | — |

## U01 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 1000 g, 20×15×5 cm, COD 240000 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 20000 đ (quy đổi 300 g) |
| Thực tế | {"nhap_g":"1000","nhap_COD":"240.000","phieu":"20.000","code":"TRK-20261227-ELIUIU","g":"1000.00","cod":"240000.00","fee":"20000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U01 · U-HTTP · U01-input.png, U01-result.png |

## U02 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 1001 g, 20×15×5 cm, COD 0 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 25000 đ (quy đổi 300 g) |
| Thực tế | {"nhap_g":"1001","nhap_COD":"0","phieu":"25.000","code":"TRK-20261227-KOFNQS","g":"1001.00","cod":"0.00","fee":"25000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U02 · U-HTTP · U02-result.png |

## U03 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 1 g, 1×1×1 cm, COD 50000000 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 20000 đ (quy đổi 0.2 g) |
| Thực tế | {"nhap_g":"1","nhap_COD":"50.000.000","phieu":"20.000","code":"TRK-20261227-8XLVNM","g":"1.00","cod":"50000000.00","fee":"20000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U03 · U-HTTP · U03-result.png |

## U04 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 50000 g, 20×15×5 cm, COD 10000 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 510000 đ (quy đổi 300 g) |
| Thực tế | {"nhap_g":"50000","nhap_COD":"10.000","phieu":"510.000","code":"TRK-20261227-2DI377","g":"50000.00","cod":"10000.00","fee":"510000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U04 · U-HTTP · U04-result.png |

## U05 · AC-03.01.01 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 41×61×2 cm, COD 10000 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 25000 đ (quy đổi 1000.4 g) |
| Thực tế | {"nhap_g":"500","nhap_COD":"10.000","phieu":"20.000","code":"TRK-20261227-PNG4T5","g":"500.00","cod":"10000.00","fee":"20000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U05 · U-HTTP · U05-input.png, U05-result.png |

## U06 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 40×25×5 cm, COD 10000 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 20000 đ (quy đổi 1000 g) |
| Thực tế | {"nhap_g":"500","nhap_COD":"10.000","phieu":"20.000","code":"TRK-20261227-COFAPS","g":"500.00","cod":"10000.00","fee":"20000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U06 · U-HTTP · U06-input.png, U06-result.png |

## U07 · AC-03.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 0 g, 20×15×5 cm, COD 0 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Từ chối, có thông báo, không thêm đơn |
| Thực tế | {"nhap_g":"0","nhap_COD":"0","phieu":"20.000","code":"–","logs":[],"loi":["Khối lượng tối thiểu 1g"],"soDon":0} |
| Minh chứng | U-CASES#U07 · U-HTTP |

## U08 · AC-03.01.02 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 50001 g, 20×15×5 cm, COD 0 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Từ chối, có thông báo, không thêm đơn |
| Thực tế | {"nhap_g":"500","nhap_COD":"0","phieu":"20.000","code":"TRK-20261227-DGKDK1","g":"500.00","cod":"0.00","fee":"20000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U08 · U-HTTP · U08-input.png, U08-result.png |

## U09 · AC-03.01.02 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 20×15×5 cm, COD -125000 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Từ chối, có thông báo, không thêm đơn |
| Thực tế | {"nhap_g":"500","nhap_COD":"125.000","phieu":"20.000","code":"TRK-20261227-8MXP25","g":"500.00","cod":"125000.00","fee":"20000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U09 · U-HTTP · U09-input.png, U09-result.png |

## U10 · AC-03.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 20×15×5 cm, COD 50000001 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Từ chối, có thông báo, không thêm đơn |
| Thực tế | {"nhap_g":"500","nhap_COD":"50.000.001","phieu":"20.000","code":"–","logs":[],"loi":["Tiền thu hộ COD không vượt quá 50.000.000 VNĐ"],"soDon":0} |
| Minh chứng | U-CASES#U10 · U-HTTP · U10-result.png |

## U11 · AC-03.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 20×15×5 cm, COD 0, SĐT 12345 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Từ chối, có thông báo, không thêm đơn |
| Thực tế | {"nhap_g":"500","nhap_COD":"0","phieu":"20.000","code":"–","logs":[],"loi":["Số điện thoại người nhận không hợp lệ (10 số di động VN)"],"soDon":0} |
| Minh chứng | U-CASES#U11 · U-HTTP |

## U12 · AC-03.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 20×15×5 cm, COD 0, ghi chú có thẻ script trống |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Từ chối, có thông báo, không thêm đơn |
| Thực tế | {"nhap_g":"500","nhap_COD":"0","phieu":"20.000","code":"–","logs":[],"loi":["Ghi chú không được chứa các ký tự đặc biệt nguy hiểm (&lt;, &gt;, {, })"],"soDon":0} |
| Minh chứng | U-CASES#U12 · U-HTTP |

## U13 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 1501 g, 20×15×5 cm, COD 0 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 30000 đ (quy đổi 300 g) |
| Thực tế | {"nhap_g":"1501","nhap_COD":"0","phieu":"30.000","code":"TRK-20261227-NHR001","g":"1501.00","cod":"0.00","fee":"30000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U13 · U-HTTP |

## U14 · AC-03.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 999 g, 50×20×6 cm, COD 0 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Sinh TRK, 1 log AT_HUB, phí 25000 đ (quy đổi 1200 g) |
| Thực tế | {"nhap_g":"999","nhap_COD":"0","phieu":"25.000","code":"TRK-20261227-GWKN5S","g":"999.00","cod":"0.00","fee":"25000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U14 · U-HTTP |

## U15 · BR-03.01.03/04 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Phiếu mới, trạm Cầu Giấy. 500 g, 200×200×200 cm, COD 0 |
| Thao tác | Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc |
| Kỳ vọng | Cước vượt 10 triệu, chặn hoặc báo lỗi |
| Thực tế | {"nhap_g":"500","nhap_COD":"0","phieu":"16.010.000","code":"TRK-20261227-1Y4DY8","g":"500.00","cod":"0.00","fee":"16010000.00","s":"AT_HUB","logs":["AT_HUB"],"loi":[],"soDon":1} |
| Minh chứng | U-CASES#U15 · U-HTTP · U15-input.png, U15-result.png |

## U16 · AC-03.02.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đơn U01 cùng trạm |
| Thao tác | Xem danh sách rồi mở chi tiết bằng mã |
| Kỳ vọng | Đúng mã, trạng thái đã nhập kho và thông tin người nhận |
| Thực tế | ["TRK-20261227-ELIUIU",1,true,true] |
| Minh chứng | U-CASES#U16 · U-HTTP · U16-list.png |

## U17 · AC-04.02.01 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | Có 2 người giao hoạt động cùng trạm. TRK-20261227-ELIUIU, TRK-20261227-KOFNQS, TRK-20261227-COFAPS |
| Thao tác | Chọn ba đơn trong Điều phối và chọn người giao |
| Kỳ vọng | Có thể chọn người giao hợp lệ và bàn giao |
| Thực tế | {"active":2,"options":0,"enabled":false} |
| Minh chứng | U-CASES#U17 · U-HTTP · U17-dispatch.png |

## U18 · AC-04.02.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Quản lý |
| Khởi tạo | Cùng 3 đơn AT_HUB, đúng trạm, người giao 01 hoạt động |
| Thao tác | Chọn ba đơn và xác nhận xuất kho, đối chiếu trạng thái và log từng đơn |
| Kỳ vọng | Cả ba OUT_FOR_DELIVERY, đúng người giao 01, mỗi đơn thêm 1 log |
| Thực tế | {"options":2,"can":true,"states":[["TRK-20261227-ELIUIU","OUT_FOR_DELIVERY",true],["TRK-20261227-KOFNQS","OUT_FOR_DELIVERY",true],["TRK-20261227-COFAPS","OUT_FOR_DELIVERY",true]],"logs":[["AT_HUB","OUT_FOR_DELIVERY"],["AT_HUB","OUT_FOR_DELIVERY"],["AT_HUB","OUT_FOR_DELIVERY"]]} |
| Minh chứng | U-CASES#U18 · U-HTTP · U18-dispatch.png |

## U19 · AC-03.01.03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | Không đăng nhập |
| Thao tác | Mở /orders/create |
| Kỳ vọng | Không vào được POS |
| Thực tế | /login |
| Minh chứng | U-CASES#U19 · U-HTTP |

## U20 · AC-03.01.03 / AC-04.03.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 02 |
| Khởi tạo | Đơn gán người giao 01 |
| Thao tác | Mở POS và tìm đơn U01 trên màn hình của người giao 02 |
| Kỳ vọng | Không vào được POS, không có thao tác giao đơn của người khác |
| Thực tế | /shipper/deliveries, có đơn false |
| Minh chứng | U-CASES#U20 · U-HTTP |

## U21 · AC-04.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Mã thử không tồn tại |
| Thao tác | Nhập TRK-20990101-ZZZZZZ tại Nhập kho và Enter |
| Kỳ vọng | Từ chối rõ mã không có |
| Thực tế | Mã vận đơn không tồn tại trên hệ thống. Quý khách vui lòng kiểm tra lại |
| Minh chứng | U-CASES#U21 · U-HTTP · U21-inbound.png |

## U22 · AC-04.03.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 01 |
| Khởi tạo | TRK-20261227-ELIUIU đang giao, cần 240.000 đ |
| Thao tác | Nhập 239.999 đ rồi bấm hoàn tất |
| Kỳ vọng | Từ chối, đơn không đổi |
| Thực tế | OUT_FOR_DELIVERY · Số tiền thu hộ không khớp! Đơn hàng yêu cầu thu: 240.000 ₫ |
| Minh chứng | U-CASES#U22 · U-HTTP · U22-cod.png, U22-route.png |

## U23 · AC-04.03.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 01 |
| Khởi tạo | TRK-20261227-ELIUIU đang giao, thu đúng COD |
| Thao tác | Nhập URL example.org ngoài danh sách, bấm hoàn tất |
| Kỳ vọng | Không chuyển trạng thái, không thêm log |
| Thực tế | {"s":"OUT_FOR_DELIVERY","logs":2,"feedback":"Không thể hoàn tất giao hàng: Đường dẫn ảnh POD phải sử dụng giao thức HTTPS và được tải lên từ máy chủ lưu trữ chính thức của hệ thống"} |
| Minh chứng | U-CASES#U23 · U-HTTP · U23-pod.png |

## U24 · AC-04.03.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 01 |
| Khởi tạo | TRK-20261227-ELIUIU đang giao, đã kiểm COD sai |
| Thao tác | Nhập 240.000 đ, URL mẫu POD thuộc miền hợp lệ, GPS giả lập, bấm hoàn tất |
| Kỳ vọng | DELIVERED và log kèm POD, GPS đúng giá trị giả lập |
| Thực tế | {"code":"TRK-20261227-ELIUIU","status":"DELIVERED","logs":["AT_HUB","OUT_FOR_DELIVERY","DELIVERED"],"urlMatch":true,"geoMatch":true,"stillVisible":false} |
| Minh chứng | U-CASES#U24 · U-HTTP · U24-done.png, U24-ready.png |

## U25 · AC-06.01.01 / BR-06.01.01–03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | TRK-20261227-ELIUIU đã qua điều phối |
| Thao tác | Nhập mã viết thường kèm khoảng trắng tại /tracking, so lịch sử, thông tin che |
| Kỳ vọng | Tìm đúng mã, 3 trạng thái, tên và SĐT được che |
| Thực tế | {"code":"TRK-20261227-ELIUIU","found":true,"states":[true,true,true],"maskName":true,"maskPhone":true} |
| Minh chứng | U-CASES#U25 · U-HTTP · U25-public.png |

## U26 · AC-06.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | Không có mã TRK-20990101-ZZZZZZ |
| Thao tác | Gõ TRK-20990101-ZZZZZZ và tra cứu |
| Kỳ vọng | Báo không tồn tại hoặc sai định dạng |
| Thực tế | Không tìm thấy thông tin bưu phẩm Mã vận đơn không tồn tại trên hệ thống. Quý khách vui lòng kiểm tra lại © 2026 DeliveryHub - Hệ Thống Quản Lý Bưu Cục KiotViet Desi |
| Minh chứng | U-CASES#U26 · U-HTTP · U26-error.png |

## U27 · AC-06.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | Không có mã 12 |
| Thao tác | Gõ 12 và tra cứu |
| Kỳ vọng | Báo không tồn tại hoặc sai định dạng |
| Thực tế | Không tìm thấy thông tin bưu phẩm Mã vận đơn không tồn tại trên hệ thống. Quý khách vui lòng kiểm tra lại © 2026 DeliveryHub - Hệ Thống Quản Lý Bưu Cục KiotViet Desi |
| Minh chứng | U-CASES#U27 · U-HTTP · U27-error.png |

## U28 · AC-03.02.01 / AC-04.03.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | TRK-20261227-ELIUIU sau xác nhận giao |
| Thao tác | Mở chi tiết, danh sách và so log CSDL |
| Kỳ vọng | Danh sách và chi tiết đều giao thành công, 3 mốc |
| Thực tế | {"detail":true,"list":true,"logs":["AT_HUB","OUT_FOR_DELIVERY","DELIVERED"]} |
| Minh chứng | U-CASES#U28 · U-HTTP · U28-detail.png |

## U29 · AC-04.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên trạm |
| Khởi tạo | TRK-20261227-ELIUIU đã giao |
| Thao tác | Quét lại mã tại Nhập kho |
| Kỳ vọng | Từ chối, giữ DELIVERED, không tạo log mới |
| Thực tế | Đơn hàng đang ở trạng thái "DELIVERED" đã kết thúc, không thể quét nhập trạm |
| Minh chứng | U-CASES#U29 · U-HTTP · U29-scan.png |

## U30 · AC-06.01.01 / BR-06.01.03 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | TRK-20261227-ELIUIU · 3 mốc |
| Thao tác | Tải lại trang công khai, đọc nhãn MỚI NHẤT cạnh sự kiện và so mốc cuối trong CSDL |
| Kỳ vọng | Nhãn ở Giao thành công |
| Thực tế | {"code":"TRK-20261227-ELIUIU","marked":"Đã nhập kho","last":"DELIVERED"} |
| Minh chứng | U-CASES#U30 · U-HTTP · U30-latest.png |

## U31 · AC-06.01.01 / BR-06.01.03 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | TRK-20261227-KOFNQS · 2 mốc |
| Thao tác | Tải lại trang công khai, đọc nhãn MỚI NHẤT cạnh sự kiện và so mốc cuối trong CSDL |
| Kỳ vọng | Nhãn ở Đang giao hàng |
| Thực tế | {"code":"TRK-20261227-KOFNQS","marked":"Đã nhập kho","last":"OUT_FOR_DELIVERY"} |
| Minh chứng | U-CASES#U31 · U-HTTP · U31-latest.png |

## U32 · AC-06.01.01 / BR-06.01.03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | TRK-20261227-8XLVNM · 1 mốc |
| Thao tác | Tải lại trang công khai, đọc nhãn MỚI NHẤT cạnh sự kiện và so mốc cuối trong CSDL |
| Kỳ vọng | Nhãn ở Đã nhập kho |
| Thực tế | {"code":"TRK-20261227-8XLVNM","marked":"Đã nhập kho","last":"AT_HUB"} |
| Minh chứng | U-CASES#U32 · U-HTTP · U32-latest.png |

## U33 · AC-05.02.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 01 |
| Khởi tạo | TRK-20261227-ELIUIU DELIVERED chưa nộp COD |
| Thao tác | Chọn riêng U01, xác nhận nộp trên DB thử, đối chiếu chi tiết |
| Kỳ vọng | 1 phiên PENDING, một dòng chi tiết, tổng 240.000 đ |
| Thực tế | {"note":"Tạo Phiên Nộp Tiền Thành Công! Đã tạo phiên nộp tiền COD COD-20261226-4W9C thành công! Vui lòng nộp 240.000 đ tiền mặt cho Quản lý trạm để đối soát. Đang chọn: 0 / 1 đơn hàng đã giao thành công","current":[{"code":"COD-20261226-4W9C","status":"PENDING","amount":"240000.00","n":1,"reviewed":null}]} |
| Minh chứng | U-CASES#U33 · U-HTTP · U33-create.png |

## U34 · AC-05.02.03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 01 |
| Khởi tạo | U01 thuộc phiên PENDING |
| Thao tác | Làm mới màn hình, chọn lại riêng U01 và nộp nếu được |
| Kỳ vọng | Không phát sinh phiên trùng |
| Thực tế | {"msg":"Đơn hàng ID \"34\" đã nằm trong một phiên nộp COD đang xử lý hoặc đã hoàn tất đối soát Đang chọn: 1 / 2 đơn hàng đã giao thành công","rows":1} |
| Minh chứng | U-CASES#U34 · U-HTTP · U34-duplicate.png |

## U35 · AC-05.02.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Quản lý cùng trạm |
| Khởi tạo | Phiên thử PENDING COD-20261226-4W9C |
| Thao tác | Mở phiên rồi chọn xác nhận thu đủ |
| Kỳ vọng | CONFIRMED, lưu đúng quản lý cùng trạm |
| Thực tế | [{"code":"COD-20261226-4W9C","status":"CONFIRMED","amount":"240000.00","n":1,"reviewed":true}] |
| Minh chứng | U-CASES#U35 · U-HTTP · U35-confirm.png |

## U36 · AC-05.02.03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 01 |
| Khởi tạo | U01 đã đối soát |
| Thao tác | Tải lại danh sách rồi thử chọn U01 để nộp lại |
| Kỳ vọng | Không tạo phiên mới |
| Thực tế | {"msg":"Đơn hàng ID \"34\" đã nằm trong một phiên nộp COD đang xử lý hoặc đã hoàn tất đối soát Đang chọn: 1 / 2 đơn hàng đã giao thành công","rows":1} |
| Minh chứng | U-CASES#U36 · U-HTTP · U36-after.png |

## U37 · Lịch sử 60934bb · UC09 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | POS có COD mặc định 0 |
| Thao tác | Gõ lần lượt 00012500 và rời ô |
| Kỳ vọng | Không giữ số 0 dẫn, còn 12.500 |
| Thực tế | 12.500 |
| Minh chứng | U-CASES#U37 · U-HTTP · U37-zeros.png |

## U38 · Lịch sử ad74a54 · UC23 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đã đăng nhập |
| Thao tác | Xem thanh điều hướng ở POS, /tracking và trang chủ, mở lại /orders |
| Kỳ vọng | Giữ menu đơn hàng và phiên |
| Thực tế | [[true,true,false],"/orders"] |
| Minh chứng | U-CASES#U38 · U-HTTP · U38-header.png |

## U39 · Lịch sử b9b6ab0 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Khách |
| Khởi tạo | Trang đăng nhập mới |
| Thao tác | Kiểm số nút nạp nhanh tài khoản mẫu |
| Kỳ vọng | Không có nút demo |
| Thực tế | Nút nạp nhanh 0 |
| Minh chứng | U-CASES#U39 · U-HTTP |

## U40 · AC-04.01.01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đơn mẫu cục bộ TRK-20261029-0001 ở CREATED |
| Thao tác | Nhập mã, Enter rồi kiểm tra log và trạm |
| Kỳ vọng | AT_HUB, đúng trạm, thêm log |
| Thực tế | {"result":"Đã nhập kho Trạm Giao Nhận Cầu Giấy - Hà Nội thành công (AT_HUB)","status":"AT_HUB","match":true,"before":0,"after":1} |
| Minh chứng | U-CASES#U40 · U-HTTP · U40-scan.png |

## U41 · AC-04.01.01 · slide 17 bước 3 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đơn POS TRK-20261227-NHR001 đã AT_HUB, chưa kết thúc |
| Thao tác | Làm theo slide, nhập mã vừa phát hành vào Nhập kho và Enter |
| Kỳ vọng | Theo slide quét thành công rồi gán. Theo AC ghi log mới. |
| Thực tế | {"msg":"","logs":["AT_HUB"]} |
| Minh chứng | U-CASES#U41 · U-HTTP · U41-rescan.png |

## U42 · AC-04.01.02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Người giao 02 |
| Khởi tạo | Đã đăng nhập |
| Thao tác | Mở trang Nhập kho |
| Kỳ vọng | Không được quét nhập kho |
| Thực tế | /shipper/deliveries |
| Minh chứng | U-CASES#U42 · U-HTTP |

## U43 · AC-04.02.01 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đơn U13 tại kho |
| Thao tác | Làm mới Điều phối, chọn 1 đơn và kiểm danh sách |
| Kỳ vọng | Có 2 người giao hợp lệ |
| Thực tế | 0 lựa chọn thật |
| Minh chứng | U-CASES#U43 · U-HTTP · U43-staff.png |

## U44 · AC-03.01.02 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Phiếu mới. 50001 g, 20×15×5 cm, COD 0 |
| Thao tác | Gõ từng chữ số cân nặng. Rời ô, phát hành và tra dữ liệu. |
| Kỳ vọng | chặn cân vượt trần |
| Thực tế | {"val":["5000","0"],"code":"TRK-20261227-MC66EW","g":"5000.00","cod":"0.00","fee":"60000.00"} |
| Minh chứng | U-CASES#U44 · U-HTTP |

## U45 · AC-03.01.02 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Phiếu mới. 600 g, 20×15×5 cm, COD -80000 |
| Thao tác | Gõ từng chữ số cân nặng. Chèn nguyên chuỗi COD âm. Rời ô, phát hành và tra dữ liệu. |
| Kỳ vọng | từ chối COD âm |
| Thực tế | {"val":["600","80.000"],"code":"TRK-20261227-GZF9XN","g":"600.00","cod":"80000.00","fee":"20000.00"} |
| Minh chứng | U-CASES#U45 · U-HTTP |

## U46 · BR-03.01.03 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Phiếu mới. 600 g, 200×200×200 cm, COD 0 |
| Thao tác | Gõ từng chữ số cân nặng. Rời ô, phát hành và tra dữ liệu. |
| Kỳ vọng | không lưu phí trên 10 triệu |
| Thực tế | {"val":["600","0"],"code":"TRK-20261227-SBX78K","g":"600.00","cod":"0.00","fee":"16010000.00"} |
| Minh chứng | U-CASES#U46 · U-HTTP |

## U47 · BR-03.01.04 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Phiếu mới. 600 g, 61×41×2 cm, COD 0 |
| Thao tác | Gõ từng chữ số cân nặng. Rời ô, phát hành và tra dữ liệu. |
| Kỳ vọng | thu 25000 đ cho 1000,4 g |
| Thực tế | {"val":["600","0"],"code":"TRK-20261227-K04EVH","g":"600.00","cod":"0.00","fee":"20000.00"} |
| Minh chứng | U-CASES#U47 · U-HTTP |

## U48 · Đối chứng U38 · ad74a54 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đã đăng nhập tại trạm |
| Thao tác | Mở trang chủ, kiểm liên kết theo phiên, bấm Bàn làm việc |
| Kỳ vọng | Quay lại bàn làm việc đúng vai mà không phải đăng nhập lại |
| Thực tế | {"homeLink":true,"path":"/hub/dashboard"} |
| Minh chứng | U-CASES#U48 · U-HTTP · U48-home.png |

## U49 · Đối chứng U41 · AC-04.01.01 và slide 17 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Đơn TRK-20261227-NHR001 chưa xuất, có 1 log AT_HUB |
| Thao tác | Nhập mã tại Nhập kho, chờ hẳn dòng kết quả rồi so lịch sử |
| Kỳ vọng | Theo hướng dẫn tạo và quét, phải nhập kho thành công và ghi log |
| Thực tế | {"msg":"04:57:11 TRK-20261227-NHR001 LỖI NHẬP KHO Quét mã nhập trạm thất bại: Không thể chuyển trạng thái đơn hàng từ 'AT_HUB' sang 'AT_HUB'. Chuyển đổi không hợp lệ theo quy trình vận chuyển.","before":1,"after":1} |
| Minh chứng | U-CASES#U49 · U-HTTP · U49-rescan.png |

## U50 · AC-03.02.01 · lọc đơn theo người nhận · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | Nhân viên |
| Khởi tạo | Trạm có 15 đơn thử cho Người Nhận Mẫu |
| Thao tác | Nhập số điện thoại người nhận thử vào ô tìm kiếm đơn và Enter, kiểm từng dòng trang đầu |
| Kỳ vọng | Có kết quả, tất cả dòng trang đầu đúng tên và không vượt số đơn trong DB thử |
| Thực tế | {"total":15,"matches":15,"dbCount":15} |
| Minh chứng | U-CASES#U50 · U-HTTP · U50-search.png |
