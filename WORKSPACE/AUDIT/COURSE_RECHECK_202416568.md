# Đối chiếu thông báo lớp và phiên bản

SE_02 · Trần Thái Minh · 202416568 · UR SE_15 · DR SE_08

Ngày 27/12/2026, múi giờ Việt Nam. Nguồn là kênh General của lớp 20261-IT3180-172880-Nhập môn CNPM, truy cập từ trang Teams của lớp. Các mã bài dưới đây dùng để tra cứu trong lớp. Ghi riêng biên bản quan sát, không đăng lại hội thoại, danh sách lớp, ảnh màn hình lớp hoặc liên kết chia sẻ có thông tin tài khoản.

## Thông báo đã đối chiếu

| Thời điểm đăng | Mã bài | Phần được sử dụng |
| --- | --- | --- |
| 01/12 09:58 | 1796093901396 | Giảng viên ấn định 23:59 ngày 14/12 cho sản phẩm nhóm. Mốc này được dùng để tra lịch sử commit. |
| 15/12 07:41, sửa 24/12 | 1797295291263 | Bài thực hành Git. Phần 2 yêu cầu phân tích cách tổ chức kho, Git, tài liệu, test, CI, ba điểm cần cải thiện và đóng góp. Đối tượng của phần 2 là đồ án khóa trước. Phần 3 đề cập nhóm được phân công. Chưa thấy đường dẫn ngay sau nhãn hướng dẫn phần 2. |
| 15/12 09:06 | 1797300370014 | Bảng lớp hiện hành mở được trong chế độ Reading View. |
| 15/12 11:18 | 1797308327275 | Tài liệu bài tập xây dựng.pdf về lớp, luồng và tái cấu trúc, dùng làm tài liệu bổ trợ. |
| 21/12 15:58 | 1797843535839 | Lời nhắc chuyển tiếp trong lớp yêu cầu tạo sheet v2, giải thích thay đổi nếu cập nhật checklist sau khi nộp. |
| 22/12 | 1797935705449 | Hướng dẫn review của giảng viên, đã đối chiếu tệp trong AUDIT/guide.txt. |
| 23/12 15:39 | 1798015140012 | Trong 22 phản hồi ở chuỗi Git, cô cho phép nhóm tự chia tổng 100 điểm. Không dùng quy tắc này để suy ngược điểm hay giờ làm từ Git. |
| 23/12 18:10 | 1798024252827 | Sao chép mẫu Review Record, đặt trong thư mục Google của nhóm, hạn 23:59 ngày 27/12/2026. |
| 23/12 20:03 | 1798031015440 | Vào phòng Teams sớm ít nhất 15 phút, kiểm tra kết nối, mic và camera. |
| 25/12 20:41 | 1798206097341 | Lịch mới nhất đọc được nêu cụ thể UR 2 phút, DR 3 phút, chọn ngẫu nhiên trong nội dung đã báo hoàn thành. Dự đủ 4 tiết sáng 29/12. Theo dõi điểm danh từ 06:30, đóng trước 06:45. |

## Excel web và Google Drive

12:03–12:06, mở bằng hồ sơ Tiến Nam, đúng bảng đăng ký 5 sheet. Trong Link đến github của các nhóm, cột J ghi V2 sau 14.12. Thanh công thức trống khi chọn J14 và J18. Giá trị hiển thị tràn từ cột I không phải nội dung cột J. Phân công review!A15/B15/E15/G15/H15/J15 trùng INPUT. Lịch bảo vệ!H3/J3/K3/L3 cho SE_08 chiều 29/12, 12:30–12:54. Dòng 19 cho SE_15 tối 30/12, 19:48–20:12. Dòng 3 cột C/D là 06:40–06:44. Mở phòng chậm nhất 12:15 và 19:33 tương ứng. Không sửa bảng lớp.

12:06:47, kiểm mã thư mục Nhóm 2 trong REVIEW_TTM_v4.md. Không có tệp đúng MSSV trên giao diện. Thư mục mới, tải tệp, tải thư mục và Google Trang tính đều bị vô hiệu hóa. 12:07:37 còn hiện thông báo không có quyền tạo thư mục. Không dùng thư mục cá nhân thay thế, không gửi yêu cầu quyền hoặc form.

## Nguồn bổ trợ và giới hạn

1. Tệp Git lab phần 1 có 68 trang. Đối chiếu trang 5–7 và 66 về commit, nhánh, tag, release, PR. Lưu bản xem và SHA-256 trong course-GitLab28.pdf và course-GitLab28.json. Không có liên hệ tường minh tới cặp commit bàn giao hai nhóm.
2. Tệp SharePoint General/bài tập xây dựng.pdf, tiêu đề trong trình xem là Bài tập phân tích thiết kế, 18 trang. Đọc cấu trúc và phần chữ hiển thị lúc 12:09. Trang 5–8 về vai trò và thứ tự gọi lớp. Trang 12–18 nêu các chiều thay đổi và hướng phụ thuộc. Đây là căn cứ so sánh, chưa xác minh là hướng dẫn riêng HD-DR05. Không gán nguồn gốc AI cho mã chỉ từ cấu trúc hoặc cách viết.
3. Bảng lớp trên Excel web là nguồn có quyền đọc theo phiên hiện có. Giữ hai URL SharePoint nội bộ ngoài các tệp chia sẻ. Cả ba nguồn bổ trợ truy cập được. Chúng được kiểm riêng với 158 địa chỉ đang tham chiếu trong bộ hồ sơ.

## Kiểm Git tại hạn sản phẩm nhóm

Dùng git rev-list --first-parent -1 --before=2026-12-14T23:59:59+07:00 origin/main và so git ls-tree -r theo đường dẫn, mode, kiểu đối tượng và Git object ID. Giờ commit không chứng minh giờ push hay giờ nộp. Xem timeline-M30.json, timeline30.log và recheck-T29.json.

- SE_15 có 465 mục tại 124159d3c20c32dbb40adfafe7fddf1a668d56c0. Bản d6f3af68643c34ee9f697c58c4248b593ebc7238 giữ cả 465 và thêm docs/product-vision.md lúc 00:08:33 ngày 15/12. Không lấy tệp thêm sau hạn làm bằng chứng tệp này đã được nộp đúng hạn. Nhánh sprint3/final-submission dừng ở 650d1e88781126b7ee93a91351348f60f71e9deb ngày 29/11. Có 14 đường dẫn khác với bản khảo sát.
- SE_08 có 248 mục tại 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0. Cây khớp bb662d04e9b9673e8765afcc195c103a25efaf49 sau cặp sửa và hoàn tác. Nhánh deploy tại 09b7d639eb6e7666070341105ef5beea987dea2c khác ở 7 đường dẫn. Tất cả 211 tệp trong frontend, backend, database, tests trùng bản khảo sát. Không suy ra dịch vụ của nhóm đang phục vụ cây này. Bản vá của reviewer nằm riêng tại fix08.
- Dòng 56 tab ver2 tại cả hai checklist SE_08 khớp hướng dẫn 21/12, nêu thay đổi Prototype/Wireframe và phân bổ đóng góp Sprint Backlog. Dòng 57 trỏ kho, không khóa commit. SE_15 không có tab v2 riêng. Giữ V1 NOT PROVIDED, V2 AMBIGUOUS cho hai kho.
