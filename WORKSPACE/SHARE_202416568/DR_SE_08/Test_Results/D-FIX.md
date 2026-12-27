# D-FIX · DR · Cho & Nhận · bản sửa cục bộ

Ngày 27/12/2026, giờ Việt Nam (UTC+7). Tất cả tài khoản, đơn và giao dịch dùng cho kiểm thử cô lập. Tác nhân hỗ trợ chạy, sinh viên cần tự xác minh.

Commit 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8. Mốc khảo sát, chưa có căn cứ xác nhận V1/V2.

14 ca. 14 PASS. D10–D12 đổi từ FAIL sang PASS. D07 có thể thắng theo một trong hai thứ tự. Chỉ chấp nhận một kết quả 200, một 409 và cặp trạng thái khớp. D08 và D12 mô phỏng lỗi HTTP trong trình duyệt.

A tạo bài thử. B và C xin nhận. D tạo 13 bài Sách thực hành 01–13, E gửi yêu cầu theo thứ tự, đánh dấu riêng 11 đã đọc. Sau khi kiểm lọc, mở lại tất cả. D12 chỉ trả 503 đúng lần đánh dấu đầu tiên cho thông báo số 13, sau đó D13 dùng API thật. Không thực hiện trên dịch vụ công khai.

| Ca | Giờ | Kết quả thô | Finding ID đối chiếu |
| --- | --- | --- | --- |
| D01 | 04:29:56 | PASS | — |
| D02 | 04:29:56 | PASS | — |
| D03 | 04:29:58 | PASS | — |
| D04 | 04:30:00 | PASS | — |
| D05 | 04:30:01 | PASS | — |
| D06 | 04:30:01 | PASS | — |
| D07 | 04:30:01 | PASS | — |
| D08 | 04:30:03 | PASS | — |
| D09 | 04:30:05 | PASS | — |
| D10 | 04:30:06 | PASS | 202416568-DR07-01-01 |
| D11 | 04:30:06 | PASS | 202416568-DR07-01-01 |
| D12 | 04:30:07 | PASS | 202416568-DR03-01-02 |
| D13 | 04:30:08 | PASS | — |
| D14 | 04:30:08 | PASS | — |

## D01 · US8.1/8.2/9.1/9.2 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A chủ, B và C xin |
| Khởi tạo | Sách available, 3 tài khoản mới |
| Thao tác | B và C gửi lời nhắn, A xem và chọn B |
| Kỳ vọng | Nhận đủ, B accepted, bài reserved, có bàn giao pending, C vẫn chờ |
| Thực tế | [1,["Xin nhận để học tập","Xin nhận để học tập"],"accepted","reserved","pending","pending"] |
| Minh chứng | D-FIX#D01 · F-HTTP |

## D02 · US8.4/10.3/10.4/11.3 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A và B |
| Khởi tạo | B được chọn |
| Thao tác | B thử hoàn tất và hủy yêu cầu đã duyệt, A cập nhật hẹn 2 lần, B đọc |
| Kỳ vọng | 403, 409, lưu đúng điểm gặp, không báo trùng |
| Thực tế | [403,409,200,"Cổng A",2,2] |
| Minh chứng | D-FIX#D02 · F-HTTP |

## D03 · US11.3 · BUG-02 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | B |
| Khởi tạo | A đặt 06:30 UTC+7 ngày 12/01/2027 |
| Thao tác | Mở bàn giao và chuông, đối chiếu cả API và chữ thực trên giao diện |
| Kỳ vọng | 06:30 12/01/2027 |
| Thực tế | Thông tin bàn giao "Bộ sách Toán • 08" đã thay đổi: nhận trực tiếp - 06:30 12/01/2027 - tại Cổng A |
| Minh chứng | D-FIX#D03 · F-HTTP |

## D04 · US10.4/12.5 · BUG-01 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A |
| Khởi tạo | Lượt đầu tiên của A |
| Thao tác | A xác nhận giao thành công rồi gửi 5 sao, không tải lại |
| Kỳ vọng | Số chờ đánh giá 0 → 1 → 0 |
| Thực tế | 0 → 1 → 0 |
| Minh chứng | D-FIX#D04 · F-HTTP · F-D04-complete.png, F-D04-rated.png |

## D05 · US10.4/10.5/11.2 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A, B, C |
| Khởi tạo | A đã giao cho B |
| Thao tác | B xem bàn giao, cả ba kiểm lịch sử, C xem yêu cầu |
| Kỳ vọng | completed, given, C rejected có lý do, số lịch sử 1/1/0 |
| Thực tế | ["completed","given","rejected","Món đồ đã được trao",1,1,0] |
| Minh chứng | D-FIX#D05 · F-HTTP · F-D05-receiver.png |

## D06 · US9.2/9.4 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A và người được chọn |
| Khởi tạo | Hai yêu cầu pending cùng một bài |
| Thao tác | A duyệt đồng thời hai yêu cầu, bên được chọn hủy bàn giao, A chọn người kia |
| Kỳ vọng | Một 200, một 409, available và cancelled, chọn tiếp thành công |
| Thực tế | [200,409,"available","cancelled",200,true] |
| Minh chứng | D-FIX#D06 · F-HTTP |

## D07 · US8.4/9.2 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | A và B |
| Khởi tạo | B đang chờ |
| Thao tác | B rút yêu cầu đồng thời A duyệt, tải lại cả hai trạng thái |
| Kỳ vọng | Chỉ một 200, bên kia 409, trạng thái khớp |
| Thực tế | [[200,409],"cancelled","available"] |
| Minh chứng | D-FIX#D07 · F-HTTP |

## D08 · US03 · BUG-03 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | C |
| Khởi tạo | Đang ở Bài đăng của tôi |
| Thao tác | Giả lập duy nhất HTTP 401 ở truy vấn số chưa đọc, gọi lại hàm chuông |
| Kỳ vọng | Về đăng nhập, expired=1, giữ next và hiện báo hết hạn |
| Thực tế | /pages/login.html?expired=1&next=%2Fpages%2Fmy-posts.html |
| Minh chứng | D-FIX#D08 · F-HTTP · F-D08-expired.png |

## D09 · US11.4/11.5 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D, E |
| Khởi tạo | 13 bài độc lập của D, E xin từng bài |
| Thao tác | D đọc thông báo 11 hai lần, xem page=2, lọc API, mở chuông |
| Kỳ vọng | API 12 + 1, chỉ 1 đã đọc, 12 chưa đọc, thời điểm đọc bất biến, chuông 12 |
| Thực tế | [{"page":1,"limit":12,"total":13,"totalPages":2},"Thử nghiệm E muốn nhận \"Sách thực hành 01\"",1,12,true,"12"] |
| Minh chứng | D-FIX#D09 · F-HTTP |

## D10 · US11.4 · PB56 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | 13 thông báo trong đó 01 cũ nhất |
| Thao tác | Mở chuông, xem cuối danh sách, tìm điều hướng, chuyển trang nếu có |
| Kỳ vọng | Đọc được mục 01 ở trang 2, danh sách gần nhất trước |
| Thực tế | Trang đầu 12 mục, đầu Sách thực hành 13, cuối Sách thực hành 02, chuyển trang true, tới 01 true |
| Minh chứng | D-FIX#D10 · F-HTTP · F-D10-bell.png, F-D10-page2.png |

## D11 · US11.4 · PB56 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Đã đọc duy nhất số 11 |
| Thao tác | Dùng điều khiển lọc đã đọc, chưa đọc rồi tất cả |
| Kỳ vọng | 1 đã đọc, 12 chưa đọc, chuông luôn 12 |
| Thực tế | Đã đọc 1, chưa đọc 12, chuông khi lọc đã đọc 12 |
| Minh chứng | D-FIX#D11 · F-HTTP · F-D11-read.png, F-D11-unread.png |

## D12 · US11.6 · PB58 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Mục số 13 chưa đọc ở đầu danh sách, API đánh dấu bị giả lập 503 đúng một lần |
| Thao tác | Bấm mục 13, kiểm tra nơi đến và đọc lại trạng thái từ API thật |
| Kỳ vọng | Chỉ chuyển sau khi đánh dấu thành công, còn ở trang cũ và cho thử lại |
| Thực tế | ["/pages/my-posts.html",false,"Chưa thể đánh dấu đã đọc. Hãy thử lại."] |
| Minh chứng | D-FIX#D12 · F-HTTP · F-D12-write-failed.png |

## D13 · US11.1/11.6 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Dịch vụ ghi sẵn sàng |
| Thao tác | Thử lại mục 13, đối chiếu liên kết và trạng thái API thực |
| Kỳ vọng | Đánh dấu thành công và đến đúng danh sách của bài |
| Thực tế | [true,"/pages/post-requests.html?postId=16",16] |
| Minh chứng | D-FIX#D13 · F-HTTP |

## D14 · US11.5 · PASS

| Mục | Nội dung |
| --- | --- |
| Vai | D |
| Khởi tạo | Còn 11 chưa đọc |
| Thao tác | Bấm đánh dấu tất cả, kiểm API và chuông |
| Kỳ vọng | 0 chưa đọc và ẩn số |
| Thực tế | Còn 0, số hiển thị false |
| Minh chứng | D-FIX#D14 · F-HTTP |
