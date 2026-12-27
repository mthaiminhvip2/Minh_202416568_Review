# U-SUPP · Điều phối và đối soát COD

SE_15 · 27/12/2026 · giờ Việt Nam (UTC+7). Tác nhân hỗ trợ thực thi trên dữ liệu thử cô lập. Sinh viên cần kiểm lại. Bổ sung U51–U57 cho U-CASES. Không thay đổi U01–U50.

Bản khảo sát d6f3af68643c34ee9f697c58c4248b593ebc7238. Chưa xác nhận được mốc nộp. U01 là TRK-20261227-ELIUIU. U06 là TRK-20261227-COFAPS. Truy vấn đối chiếu chỉ đọc, trình duyệt chỉ kết nối tới ứng dụng cục bộ.

U51–U56 đạt. U57 ghi nhận 202416568-UR05-B02-08. Hai đơn đã thu 240.000 đ và 10.000 đ vẫn được tính trong 500.000 đ trên giao diện. Dòng thử thứ ba không thuộc phép đối chiếu này. Ảnh U57-eligible.png đã che tên khách và dòng ngoài mẫu. U57 dừng trước khi gửi. U34 và U36 đã xác nhận máy chủ ngăn tạo phiên trùng.

## U51 · AC-03.02.02 · PASS

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:14:03 |
| Vai | Hai người giao |
| Khởi tạo | U06 TRK-20261227-COFAPS đã gán người giao 01 ở U18 |
| Thực hiện | Tải danh sách giao của từng người, đối chiếu cùng mã đang giao |
| Kỳ vọng | Chỉ người được gán nhìn thấy U06 |
| Thực tế | {"own":true,"foreign":false} |
| ID đối chiếu | — |

## U52 · AC-04.03.01 · PASS

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:14:06 |
| Vai | Người giao 01 |
| Khởi tạo | U06 đang giao, COD 10.000 đ |
| Thực hiện | Xác nhận đủ 10.000 đ, nhập đường dẫn POD mẫu và lấy GPS giả lập |
| Kỳ vọng | DELIVERED, log thứ ba có GPS và POD |
| Thực tế | {"status":"DELIVERED","logs":["AT_HUB","OUT_FOR_DELIVERY","DELIVERED"],"gps":true,"pod":true} |
| ID đối chiếu | — |

## U53 · AC-05.02.01 · PASS

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:14:16 |
| Vai | Người giao 01 |
| Khởi tạo | U06 đã giao, chưa nộp |
| Thực hiện | Chọn riêng U06, nộp 10.000 đ |
| Kỳ vọng | Một phiên PENDING với một chi tiết và đúng tổng |
| Thực tế | {"found":true,"rows":[{"code":"COD-20261227-42ZS","status":"PENDING","amount":"10000.00","n":1,"reviewed":false}]} |
| ID đối chiếu | — |

## U54 · AC-05.02.02 · PASS

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:14:31 |
| Vai | Quản lý cùng trạm |
| Khởi tạo | COD-20261227-42ZS đang chờ |
| Thực hiện | Chọn từ chối, ghi lý do thử và xác nhận |
| Kỳ vọng | REJECTED, lưu đúng người duyệt |
| Thực tế | [{"code":"COD-20261227-42ZS","status":"REJECTED","amount":"10000.00","n":1,"reviewed":true}] |
| ID đối chiếu | — |

## U55 · BR-05.02.01 / AC-05.02.01 · PASS

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:14:37 |
| Vai | Người giao 01 |
| Khởi tạo | U06 chỉ thuộc phiên bị từ chối |
| Thực hiện | Nộp lại đúng một đơn U06 |
| Kỳ vọng | Phiên cũ giữ REJECTED, phiên mới PENDING |
| Thực tế | {"found":true,"rows":[{"code":"COD-20261227-42ZS","status":"REJECTED","amount":"10000.00","n":1,"reviewed":true},{"code":"COD-20261227-6N3J","status":"PENDING","amount":"10000.00","n":1,"reviewed":false}]} |
| ID đối chiếu | — |

## U56 · AC-05.02.02 · PASS

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:14:42 |
| Vai | Quản lý cùng trạm |
| Khởi tạo | COD-20261227-6N3J chờ sau nộp lại |
| Thực hiện | Xác nhận đã thu đủ trên dữ liệu thử |
| Kỳ vọng | Chỉ phiên mới CONFIRMED, giữ lịch sử bị từ chối |
| Thực tế | [{"code":"COD-20261227-42ZS","status":"REJECTED","amount":"10000.00","n":1,"reviewed":true},{"code":"COD-20261227-6N3J","status":"CONFIRMED","amount":"10000.00","n":1,"reviewed":true}] |
| ID đối chiếu | — |

## U57 · Slide Sprint 3 trang 8 bước 1, UC22. Kiểm riêng danh sách · FAIL

| Mục | Dữ liệu |
| --- | --- |
| Kiểm lúc | 27/12/2026 10:15:18 |
| Vai | Người giao 01 |
| Khởi tạo | U01 và U06 đã có phiên CONFIRMED |
| Thực hiện | Đăng nhập mới, mở Nộp tiền COD. Kiểm các dòng có thể chọn, đọc tổng, không gửi |
| Kỳ vọng | Không thể chọn lại đơn đã thu để tính số cần nộp |
| Thực tế | {"reviewed":[{"code":"TRK-20261227-ELIUIU","batch":"COD-20261226-4W9C","status":"CONFIRMED","amount":"240000.00"},{"code":"TRK-20261227-COFAPS","batch":"COD-20261227-6N3J","status":"CONFIRMED","amount":"10000.00"}],"visible":["TRK-20261227-ELIUIU","TRK-20261227-COFAPS"],"sum":["500.000 VNĐ","Đang chọn: 3 / 3 đơn hàng đã giao thành công"]} |
| ID đối chiếu | 202416568-UR05-B02-08 |

## Nhật ký HTTP bổ sung

Giờ UTC, chỉ giữ phương thức, đường dẫn nghiệp vụ, mã HTTP và nhãn vai. Kết luận dựa vào giao diện và dữ liệu, không suy ra từ mã HTTP.

SHA-256 nhật ký gốc 9e2457254b7e43def0720cd95021592e1c0ffc47566153266eab8f93a5c124c8

~~~text
2026-12-27T03:13:52.584Z giao-1 200 GET /login
2026-12-27T03:13:54.891Z giao-1 200 POST /login
2026-12-27T03:13:55.056Z giao-1 200 GET /shipper/deliveries
2026-12-27T03:13:55.879Z giao-2 200 GET /login
2026-12-27T03:13:55.914Z giao-1 200 POST /shipper/deliveries
2026-12-27T03:13:55.972Z giao-1 200 POST /shipper/deliveries
2026-12-27T03:13:57.678Z giao-2 200 POST /login
2026-12-27T03:13:57.732Z giao-2 200 GET /shipper/deliveries
2026-12-27T03:13:58.948Z giao-2 200 POST /shipper/deliveries
2026-12-27T03:13:58.955Z giao-2 200 GET /shipper/deliveries
2026-12-27T03:13:59.905Z giao-2 200 POST /shipper/deliveries
2026-12-27T03:13:59.973Z giao-2 200 POST /shipper/deliveries
2026-12-27T03:14:00.894Z giao-1 200 GET /shipper/deliveries
2026-12-27T03:14:02.138Z giao-1 200 POST /shipper/deliveries
2026-12-27T03:14:02.216Z giao-1 200 POST /shipper/deliveries
2026-12-27T03:14:04.427Z giao-1 200 POST /shipper/deliveries
2026-12-27T03:14:12.069Z giao-1 200 GET /shipper/cod-settlement
2026-12-27T03:14:14.464Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:14:14.549Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:14:14.991Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:14:17.259Z quan-ly 200 GET /login
2026-12-27T03:14:19.591Z quan-ly 200 POST /login
2026-12-27T03:14:22.207Z quan-ly 200 GET /hub/dashboard
2026-12-27T03:14:25.433Z quan-ly 200 GET /hub/cod-settlements
2026-12-27T03:14:27.664Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:27.747Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:29.150Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:29.279Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:31.331Z giao-1 200 GET /shipper/cod-settlement
2026-12-27T03:14:34.361Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:14:34.442Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:14:35.697Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:14:37.755Z quan-ly 200 GET /hub/cod-settlements
2026-12-27T03:14:39.527Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:39.599Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:40.753Z quan-ly 200 POST /hub/cod-settlements
2026-12-27T03:14:40.902Z quan-ly 200 POST /hub/cod-settlements
~~~

SHA-256 nhật ký gốc f79cfe02859f5092317c61d518faf8b9488b5d2fb19734317c1dd76e18905b4a

~~~text
2026-12-27T03:15:10.846Z giao-1 200 GET /login
2026-12-27T03:15:13.435Z giao-1 200 POST /login
2026-12-27T03:15:13.588Z giao-1 200 GET /shipper/deliveries
2026-12-27T03:15:15.032Z giao-1 200 GET /shipper/cod-settlement
2026-12-27T03:15:16.865Z giao-1 200 POST /shipper/cod-settlement
2026-12-27T03:15:16.987Z giao-1 200 POST /shipper/cod-settlement
~~~
