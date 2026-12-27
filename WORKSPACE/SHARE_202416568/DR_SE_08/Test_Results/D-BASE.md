# D-BASE · DR · Cho & Nhận · gốc

Ngày 27/12/2026, giờ Việt Nam (UTC+7). Tất cả tài khoản, đơn và giao dịch dùng cho kiểm thử cô lập. Tác nhân hỗ trợ chạy, sinh viên cần tự xác minh.

Commit 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0. Mốc khảo sát, chưa có căn cứ xác nhận V1/V2.

14 ca. 11 PASS và 3 FAIL thuộc 2 phát hiện. D07 có thể thắng theo một trong hai thứ tự. Chỉ chấp nhận một kết quả 200, một 409 và cặp trạng thái khớp. D08 và D12 mô phỏng lỗi HTTP trong trình duyệt.

A tạo bài thử. B và C xin nhận. D tạo 13 bài Sách thực hành 01–13, E gửi yêu cầu theo thứ tự, đánh dấu riêng 11 đã đọc. Sau khi kiểm lọc, mở lại tất cả. D12 chỉ trả 503 đúng lần đánh dấu đầu tiên cho thông báo số 13, sau đó D13 dùng API thật. Không thực hiện trên dịch vụ công khai.

| Ca | Giờ | Kết quả thô | Finding ID đối chiếu |
| --- | --- | --- | --- |
| D01 | 04:27:02 | PASS | — |
| D02 | 04:27:02 | PASS | — |
| D03 | 04:27:03 | PASS | — |
| D04 | 04:27:06 | PASS | — |
| D05 | 04:27:07 | PASS | — |
| D06 | 04:27:07 | PASS | — |
| D07 | 04:27:07 | PASS | — |
| D08 | 04:27:09 | PASS | — |
| D09 | 04:27:11 | PASS | — |
| D10 | 04:27:12 | FAIL | 202416568-DR07-01-01 |
| D11 | 04:27:12 | FAIL | 202416568-DR07-01-01 |
| D12 | 04:27:12 | FAIL | 202416568-DR03-01-02 |
| D13 | 04:27:14 | PASS | — |
| D14 | 04:27:15 | PASS | — |

## D01 · US8.1/8.2/9.1/9.2 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A chủ, B và C xin |
| Khởi tạo | Sách available, 3 tài khoản mới |
| Thao tác | B và C gửi lời nhắn, A xem và chọn B |
| Kỳ vọng | Nhận đủ, B accepted, bài reserved, có bàn giao pending, C vẫn chờ |
| Thực tế | [2,["Xin nhận để học tập","Xin nhận để học tập"],"accepted","reserved","pending","pending"] |
| Minh chứng | D-BASE#D01 · B-HTTP |

## D02 · US8.4/10.3/10.4/11.3 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A và B |
| Khởi tạo | B được chọn |
| Thao tác | B thử hoàn tất và hủy yêu cầu đã duyệt, A cập nhật hẹn 2 lần, B đọc |
| Kỳ vọng | 403, 409, lưu đúng điểm gặp, không báo trùng |
| Thực tế | [403,409,200,"Cổng A",2,2] |
| Minh chứng | D-BASE#D02 · B-HTTP |

## D03 · US11.3 · BUG-02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | B |
| Khởi tạo | A đặt 06:30 UTC+7 ngày 12/01/2027 |
| Thao tác | Mở bàn giao và chuông, đối chiếu cả API và chữ thực trên giao diện |
| Kỳ vọng | 06:30 12/01/2027 |
| Thực tế | Thông tin bàn giao "Bộ sách Toán • 08" đã thay đổi: nhận trực tiếp - 06:30 12/01/2027 - tại Cổng A |
| Minh chứng | D-BASE#D03 · B-HTTP |

## D04 · US10.4/12.5 · BUG-01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A |
| Khởi tạo | Lượt đầu tiên của A |
| Thao tác | A xác nhận giao thành công rồi gửi 5 sao, không tải lại |
| Kỳ vọng | Số chờ đánh giá 0 → 1 → 0 |
| Thực tế | 0 → 1 → 0 |
| Minh chứng | D-BASE#D04 · B-HTTP · B-D04-complete.png, B-D04-rated.png |

## D05 · US10.4/10.5/11.2 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A, B, C |
| Khởi tạo | A đã giao cho B |
| Thao tác | B xem bàn giao, cả ba kiểm lịch sử, C xem yêu cầu |
| Kỳ vọng | completed, given, C rejected có lý do, số lịch sử 1/1/0 |
| Thực tế | ["completed","given","rejected","Món đồ đã được trao",1,1,0] |
| Minh chứng | D-BASE#D05 · B-HTTP · B-D05-receiver.png |

## D06 · US9.2/9.4 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A và người được chọn |
| Khởi tạo | Hai yêu cầu pending cùng một bài |
| Thao tác | A duyệt đồng thời hai yêu cầu, bên được chọn hủy bàn giao, A chọn người kia |
| Kỳ vọng | Một 200, một 409, available và cancelled, chọn tiếp thành công |
| Thực tế | [200,409,"available","cancelled",200,true] |
| Minh chứng | D-BASE#D06 · B-HTTP |

## D07 · US8.4/9.2 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A và B |
| Khởi tạo | B đang chờ |
| Thao tác | B rút yêu cầu đồng thời A duyệt, tải lại cả hai trạng thái |
| Kỳ vọng | Chỉ một 200, bên kia 409, trạng thái khớp |
| Thực tế | [[409,200],"accepted","reserved"] |
| Minh chứng | D-BASE#D07 · B-HTTP |

## D08 · US03 · BUG-03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | C |
| Khởi tạo | Đang ở Bài đăng của tôi |
| Thao tác | Giả lập duy nhất HTTP 401 ở truy vấn số chưa đọc, gọi lại hàm chuông |
| Kỳ vọng | Về đăng nhập, expired=1, giữ next và hiện báo hết hạn |
| Thực tế | /pages/login.html?expired=1&next=%2Fpages%2Fmy-posts.html |
| Minh chứng | D-BASE#D08 · B-HTTP · B-D08-expired.png |

## D09 · US11.4/11.5 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D, E |
| Khởi tạo | 13 bài độc lập của D, E xin từng bài |
| Thao tác | D đọc thông báo 11 hai lần, xem page=2, lọc API, mở chuông |
| Kỳ vọng | API 12 + 1, chỉ 1 đã đọc, 12 chưa đọc, thời điểm đọc bất biến, chuông 12 |
| Thực tế | [{"page":1,"limit":12,"total":13,"totalPages":2},"Thử nghiệm E muốn nhận \"Sách thực hành 01\"",1,12,true,"12"] |
| Minh chứng | D-BASE#D09 · B-HTTP |

## D10 · US11.4 · PB56 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | 13 thông báo trong đó 01 cũ nhất |
| Thao tác | Mở chuông, xem cuối danh sách, tìm điều hướng, chuyển trang nếu có |
| Kỳ vọng | Đọc được mục 01 ở trang 2, danh sách gần nhất trước |
| Thực tế | Trang đầu 12 mục, đầu Sách thực hành 13, cuối Sách thực hành 02, chuyển trang false, tới 01 false |
| Minh chứng | D-BASE#D10 · B-HTTP · B-D10-bell.png |

## D11 · US11.4 · PB56 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Đã đọc duy nhất số 11 |
| Thao tác | Dùng điều khiển lọc đã đọc, chưa đọc rồi tất cả |
| Kỳ vọng | 1 đã đọc, 12 chưa đọc, chuông luôn 12 |
| Thực tế | Không có điều khiển lọc |
| Minh chứng | D-BASE#D11 · B-HTTP |

## D12 · US11.6 · PB58 · FAIL

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Mục số 13 chưa đọc ở đầu danh sách, API đánh dấu bị giả lập 503 đúng một lần |
| Thao tác | Bấm mục 13, kiểm tra nơi đến và đọc lại trạng thái từ API thật |
| Kỳ vọng | Chỉ chuyển sau khi đánh dấu thành công, còn ở trang cũ và cho thử lại |
| Thực tế | ["/pages/post-requests.html?postId=17",false,""] |
| Minh chứng | D-BASE#D12 · B-HTTP · B-D12-write-failed.png |

## D13 · US11.1/11.6 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Dịch vụ ghi sẵn sàng |
| Thao tác | Thử lại mục 13, đối chiếu liên kết và trạng thái API thực |
| Kỳ vọng | Đánh dấu thành công và đến đúng danh sách của bài |
| Thực tế | [true,"/pages/post-requests.html?postId=17",17] |
| Minh chứng | D-BASE#D13 · B-HTTP |

## D14 · US11.5 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Còn 11 chưa đọc |
| Thao tác | Bấm đánh dấu tất cả, kiểm API và chuông |
| Kỳ vọng | 0 chưa đọc và ẩn số |
| Thực tế | Còn 0, số hiển thị false |
| Minh chứng | D-BASE#D14 · B-HTTP |
