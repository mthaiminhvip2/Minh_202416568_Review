# Nội dung báo lỗi chuẩn bị cho SE_15

Chưa gửi. Chưa có phản hồi. Cột L trong Findings dành cho nhóm.

Chào nhóm SE_15,

Khi chạy DeliveryHub trên bản d6f3af68643c34ee9f697c58c4248b593ebc7238 với dữ liệu thử, mình ghi nhận các tình huống sau. Nhờ nhóm đối chiếu với bản đã giao, cho biết mã bàn giao V1/V2 và xác nhận quy tắc cước, phân vai điều phối, thứ tự sự kiện cũng như bước quét sau khi tạo đơn.

## 202416568-UR04-B03-01 — Cước hụt tại ngưỡng 1.000 g

BR-03.01.04 và AC-03.01.01. Khối lượng quy đổi 1.000,4 g phải thu 25.000 đ. Cả phiếu và dữ liệu lưu chỉ ghi 20.000 đ. Tạo phiếu 500 g, 41 × 61 × 2 cm, để trống cước. Phát hành rồi so U06. Lặp ở 600 g, đảo dài rộng. Thiếu 5.000 đ mỗi lần rơi vào khoảng vượt ngưỡng này. [Ảnh](https://drive.google.com/file/d/1Nl_OZ_EF49gFxdbKDPrD4l01CtmUC8yT/view)

## 202416568-UR04-B02-02 — Cân vượt giới hạn bị đổi thành số nhỏ hơn

AC-03.01.02 yêu cầu báo sai khi vượt 50.000 g. Dán 50001 giữ lại 500 g. Gõ lần lượt lại lưu 5.000 g. Cả hai phát hành thành công. Dùng phiếu mới có 500 g. Chèn 50001 một lần rồi phát hành. Với phiếu khác, gõ từng chữ số 50001, rời ô và phát hành. Nhân viên có thể chấp nhận kiện quá nặng và in phiếu sai cước. [Ảnh](https://drive.google.com/file/d/1wNywl8HXTQUSSzx2UDhBWE_EBGqOGryh/view)

## 202416568-UR04-B02-03 — Dấu âm của COD bị mất

AC-03.01.02 và BR-03.01.03 yêu cầu từ chối COD âm. −125.000 và −80.000 trở thành khoản thu dương tương ứng. Chèn nguyên chuỗi -125000 vào COD và phát hành. Lặp với -80000. So số trên phiếu và trong dữ liệu thử. Người giao được yêu cầu thu tiền dù phiếu nhập không hợp lệ. [Ảnh](https://drive.google.com/file/d/1pp2V6H27nxw2Pm098xpPbCbB1SefULnk/view)

## 202416568-UR02-B01-04 — Cước tự tính vượt trần 10 triệu đồng

BR-03.01.03 đặt trần 10.000.000 đ cho shippingFee. Đơn tự tính được lưu với 16.010.000 đ, không cảnh báo. Đặt mỗi chiều 200 cm và khối lượng 500 g. Bỏ trống cước, phát hành. Lặp với 600 g. Đọc giá trị đã lưu. Có thể phát hành phiếu vượt hạn mức tài chính của trạm. [Ảnh](https://drive.google.com/file/d/10zdFr6Lq2dzm6dXlHGZo4tPPUoh7VQzd/view)

## 202416568-UR05-B01-05 — Nhân viên không thể gán người giao

UC16 và AC-04.02.01 cho phép nhân viên trạm gán đơn. Có hai người giao hợp lệ, nhưng danh sách chọn trống. Quản lý cùng trạm thấy cả hai. Nhân viên chọn ba đơn AT_HUB. Kiểm danh sách rồi chuyển sang quản lý để gán. Tải lại vai nhân viên và thử một đơn khác. Phải nhờ quản lý hoàn thành bước bắt buộc. Luồng giao hàng bị gián đoạn. [Ảnh](https://drive.google.com/file/d/1izQlxZJasF5ApXNf17hy6__JjhsP8xLx/view)

## 202416568-UR03-B03-06 — Nhãn mới nhất nằm ở sự kiện cũ nhất

AC-06.01.01 và BR-06.01.03 yêu cầu lịch sử đúng trạng thái. Với đơn đang giao và đã giao, nhãn MỚI NHẤT đều chỉ Đã nhập kho. Tra mã U01 sau khi giao và mã U02 sau điều phối. So nhãn với dòng cuối theo thời gian. Dùng U03 một mốc làm đối chứng. Khách có thể hiểu hàng vẫn ở kho dù đã giao. Lịch sử nhiều mốc mất độ tin cậy. [Ảnh](https://drive.google.com/file/d/1dKZm0zgLyZyK7mET_wOZjdrwT8ZRKdC8/view)

## 202416568-UR05-B02-07 — Quét lại đơn vừa tạo mâu thuẫn kịch bản demo

Slide và AC-04.01.01 mô tả quét thành công khi đơn chưa kết thúc. Đơn quầy đã AT_HUB nên quét bị từ chối, vẫn một log. Nhân viên tạo phiếu có trạm. Sang Nhập kho, gõ mã U13 và Enter. Đợi hiện kết quả. Đối chứng với đơn CREATED tại U40. Hướng dẫn khiến nhân viên tưởng nhận hàng thất bại và lặp bước không hợp lệ. [Ảnh](https://drive.google.com/file/d/1Yl2FGXgN9xjgjoYl2SwzDXgmqJLqAoq0/view)

## 202416568-UR05-B02-08 — Đơn đã đối soát vẫn được tính vào số tiền cần nộp

Slide mô tả danh sách chỉ gồm đơn còn phải nộp. U01 và U06 đều đã CONFIRMED nhưng vẫn chọn được. Hai khoản 240.000 đ và 10.000 đ cùng nằm trong tổng 500.000 đ. Sau khi duyệt U01 và nộp lại rồi duyệt U06, đăng nhập mới bằng vai giao hàng 01. Mở Nộp tiền COD, đối chiếu hai dòng với chi tiết phiên đã thu. Dừng trước khi gửi. Người giao thấy số phải bàn giao cao hơn ít nhất 250.000 đ và phải lọc lại danh sách bằng tay. Không có bằng chứng thu tiền hai lần. [Ảnh](https://drive.google.com/file/d/1nIIi4G_DQmfAUIpGQ2koutOdkIAhWMVl/view)

[Dữ liệu thử và kết quả](https://drive.google.com/file/d/1OkJD7JxPHikoA4JJKmYt_bx62iCg8112/view)

Cảm ơn nhóm.
