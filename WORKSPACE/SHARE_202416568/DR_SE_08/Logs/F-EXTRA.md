# F-EXTRA · Kiểm tra hồi quy chuông thông báo

DR · SE_08 · ngày 27/12/2026, giờ Việt Nam. Dữ liệu thử được tạo riêng. Tác nhân hỗ trợ kiểm tra trên bản sửa cục bộ 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8. Bốn ca bổ sung chỉ chạy sau sửa, tách khỏi 14 cặp đối chứng. Không coi đây là kết quả kiểm trên phiên bản bàn giao chính thức.

D là chủ 25 bài thử. E gửi một yêu cầu cho mỗi bài. D đọc một mục trước khi mở chuông. D16 trì hoãn truy vấn đọc cho tới khi kết quả lọc chưa đọc hiển thị. D17 giả lập phản hồi lỗi 503 của thao tác ghi trong trình duyệt. D18 bỏ giả lập để thử lại. Đối chiếu US11.4 và US11.5.

| Ca | Giờ VN | Thiết lập và thao tác | Kỳ vọng | Thực tế | Kết quả |
| --- | --- | --- | --- | --- | --- |
| D15 | 10:29:08 | 25 mục gồm 1 đã đọc. Duyệt ba trang và kiểm nút ở hai biên | 12, 12, 1. Khóa Trước ở đầu và Sau ở cuối | {"init":true,"n1":12,"n2":12,"n3":1,"end":true} | PASS |
| D16 | 10:29:09 | Ở trang cuối của 25 thông báo. Trì hoãn lần lọc Đã đọc, đổi sang Chưa đọc rồi cho phản hồi cũ về | Vẫn lọc chưa đọc ở trang 1/2, 12 dòng, tổng 24, không có mục đã đọc | {"delayed":true,"current":"false","label":true,"n":12,"total":24,"hasRead":false} | PASS |
| D17 | 10:29:10 | 24 chưa đọc. Bấm đúp Đánh dấu tất cả, mô phỏng 503 trong trình duyệt | Chỉ gửi một lần, có cảnh báo, không đổi 24 mục | {"calls":1,"warn":true,"left":24} | PASS |
| D18 | 10:29:10 | Lỗi mạng đã kết thúc. Thử lại bằng API thật ở bộ lọc chưa đọc | Không còn mục, ẩn số, về trang 1/1 | {"rest":0,"hide":true,"empty":0,"reset":true} | PASS |

## Kết quả trình chạy

~~~text
2026-12-27T03:29:01.483Z 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8 159.0.8154.113
D15 PASS {"init":true,"n1":12,"n2":12,"n3":1,"end":true}
D16 PASS {"delayed":true,"current":"false","label":true,"n":12,"total":24,"hasRead":false}
D17 PASS {"calls":1,"warn":true,"left":24}
D18 PASS {"rest":0,"hide":true,"empty":0,"reset":true}
FINISHED 4 PASS 4 FAIL 0
~~~

## HTTP của các lệnh tạo dữ liệu và đọc đối chứng

Các mốc ở hai phần nhật ký dùng UTC. Bản ghi HTTP này chỉ gồm lời gọi của chương trình dựng mẫu và đối chiếu. Phản hồi mô phỏng trong trình duyệt được ghi ở kết quả D17. Không gồm nội dung yêu cầu hoặc thông tin đăng nhập.

~~~text
2026-12-27T03:29:02.622Z fixture POST /auth/register 201
2026-12-27T03:29:03.064Z fixture POST /auth/login 200
2026-12-27T03:29:03.485Z fixture POST /auth/register 201
2026-12-27T03:29:03.932Z fixture POST /auth/login 200
2026-12-27T03:29:03.993Z D POST /posts 201
2026-12-27T03:29:04.054Z E POST /posts/17/requests 201
2026-12-27T03:29:04.077Z D POST /posts 201
2026-12-27T03:29:04.104Z E POST /posts/18/requests 201
2026-12-27T03:29:04.122Z D POST /posts 201
2026-12-27T03:29:04.143Z E POST /posts/19/requests 201
2026-12-27T03:29:04.158Z D POST /posts 201
2026-12-27T03:29:04.178Z E POST /posts/20/requests 201
2026-12-27T03:29:04.194Z D POST /posts 201
2026-12-27T03:29:04.211Z E POST /posts/21/requests 201
2026-12-27T03:29:04.229Z D POST /posts 201
2026-12-27T03:29:04.251Z E POST /posts/22/requests 201
2026-12-27T03:29:04.274Z D POST /posts 201
2026-12-27T03:29:04.305Z E POST /posts/23/requests 201
2026-12-27T03:29:04.346Z D POST /posts 201
2026-12-27T03:29:04.387Z E POST /posts/24/requests 201
2026-12-27T03:29:04.409Z D POST /posts 201
2026-12-27T03:29:04.433Z E POST /posts/25/requests 201
2026-12-27T03:29:04.455Z D POST /posts 201
2026-12-27T03:29:04.482Z E POST /posts/26/requests 201
2026-12-27T03:29:04.503Z D POST /posts 201
2026-12-27T03:29:04.521Z E POST /posts/27/requests 201
2026-12-27T03:29:04.538Z D POST /posts 201
2026-12-27T03:29:04.563Z E POST /posts/28/requests 201
2026-12-27T03:29:04.580Z D POST /posts 201
2026-12-27T03:29:04.602Z E POST /posts/29/requests 201
2026-12-27T03:29:04.618Z D POST /posts 201
2026-12-27T03:29:04.642Z E POST /posts/30/requests 201
2026-12-27T03:29:04.658Z D POST /posts 201
2026-12-27T03:29:04.675Z E POST /posts/31/requests 201
2026-12-27T03:29:04.697Z D POST /posts 201
2026-12-27T03:29:04.727Z E POST /posts/32/requests 201
2026-12-27T03:29:04.754Z D POST /posts 201
2026-12-27T03:29:04.773Z E POST /posts/33/requests 201
2026-12-27T03:29:04.789Z D POST /posts 201
2026-12-27T03:29:04.810Z E POST /posts/34/requests 201
2026-12-27T03:29:04.828Z D POST /posts 201
2026-12-27T03:29:04.852Z E POST /posts/35/requests 201
2026-12-27T03:29:04.873Z D POST /posts 201
2026-12-27T03:29:04.894Z E POST /posts/36/requests 201
2026-12-27T03:29:04.909Z D POST /posts 201
2026-12-27T03:29:04.928Z E POST /posts/37/requests 201
2026-12-27T03:29:04.944Z D POST /posts 201
2026-12-27T03:29:04.964Z E POST /posts/38/requests 201
2026-12-27T03:29:04.979Z D POST /posts 201
2026-12-27T03:29:04.998Z E POST /posts/39/requests 201
2026-12-27T03:29:05.017Z D POST /posts 201
2026-12-27T03:29:05.032Z E POST /posts/40/requests 201
2026-12-27T03:29:05.044Z D POST /posts 201
2026-12-27T03:29:05.062Z E POST /posts/41/requests 201
2026-12-27T03:29:05.100Z D GET /users/me/notifications?limit=12 200
2026-12-27T03:29:05.119Z D PATCH /notifications/52/read 200
2026-12-27T03:29:10.087Z D GET /users/me/notifications?limit=12 200
2026-12-27T03:29:10.314Z D GET /users/me/notifications?limit=12 200
~~~

SHA-256 tập lệnh chạy c60baab2df2d3c3f48d384eb83fef8d9fc27b43317f345f445bbfd1a6fc5b9cc. SHA-256 kết quả JSONL 3411a8a57576dba63b5c473469441daa274c87af12df6904f517319b9ec3bb6c.
