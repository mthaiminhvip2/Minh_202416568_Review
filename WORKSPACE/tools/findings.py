from facts import *
from supplement import extra,subid
uf=uf+[('UR05-B02','U57')]
case['U'].update({x['id']:x for x in extra})
ID['U']=ids(uf)
assert ID['U']['U57']==subid
# Preserve the order used by the before/after logs. Only those rows receive an ID.
UDETAIL=[
('Cước hụt tại ngưỡng 1.000 g','POS, cước tự tính. package-dimensions.vo.ts dòng 90',
'BR-03.01.04 và AC-03.01.01. Khối lượng quy đổi 1.000,4 g phải thu 25.000 đ. Cả phiếu và dữ liệu lưu chỉ ghi 20.000 đ.',
'Tạo phiếu 500 g, 41 × 61 × 2 cm, để trống cước. Phát hành rồi so U06. Lặp ở 600 g, đảo dài rộng.',
'Thiếu 5.000 đ mỗi lần rơi vào khoảng vượt ngưỡng này.','Có','U05-result.png',
'POS dòng 58 và đối tượng kích thước làm tròn 5.002 / 5 thành 1.000 trước khi chia bậc. U06 có thể tích đúng 5.000 cm³ nên 20.000 đ là đúng. U02 vượt 1 g đã lên bậc. Nên giữ độ chính xác đến khi làm tròn số bậc 500 g.'),
('Cân vượt giới hạn bị đổi thành số nhỏ hơn','POS, ô khối lượng. kiot-numeric-input.tsx dòng 99–101',
'AC-03.01.02 yêu cầu báo sai khi vượt 50.000 g. Dán 50001 giữ lại 500 g. Gõ lần lượt lại lưu 5.000 g. Cả hai phát hành thành công.',
'Dùng phiếu mới có 500 g. Chèn 50001 một lần rồi phát hành. Với phiếu khác, gõ từng chữ số 50001, rời ô và phát hành.',
'Nhân viên có thể chấp nhận kiện quá nặng và in phiếu sai cước.','Không','U08-result.png',
'Điều khiển dừng xử lý ngay khi vượt max nên giá trị cũ tiếp tục được dùng. Phần kiểm tra phía sau nhận con số đã đổi. Thử lại với U04 đúng 50.000 g. Nên giữ nguyên chuỗi người dùng nhập, chỉ rõ giới hạn và khóa phát hành khi chưa sửa.'),
('Dấu âm của COD bị mất','POS, ô COD. kiot-numeric-input.tsx dòng 81–85',
'AC-03.01.02 và BR-03.01.03 yêu cầu từ chối COD âm. −125.000 và −80.000 trở thành khoản thu dương tương ứng.',
'Chèn nguyên chuỗi -125000 vào COD và phát hành. Lặp với -80000. So số trên phiếu và trong dữ liệu thử.',
'Người giao được yêu cầu thu tiền dù phiếu nhập không hợp lệ.','Có','U09-result.png',
'Bộ lọc tiền tệ xóa mọi ký tự ngoài chữ số, kể cả dấu âm. Không kết luận rằng API lưu số âm. U10 vẫn chặn 50.000.001 đ. Nên phân biệt dấu phân nhóm với dấu âm, báo lỗi trước khi chuẩn hóa.'),
('Cước tự tính vượt trần 10 triệu đồng','POS, tạo đơn. create-order.use-case.ts dòng 123–144',
'BR-03.01.03 đặt trần 10.000.000 đ cho shippingFee. Đơn tự tính được lưu với 16.010.000 đ, không cảnh báo.',
'Đặt mỗi chiều 200 cm và khối lượng 500 g. Bỏ trống cước, phát hành. Lặp với 600 g. Đọc giá trị đã lưu.',
'Có thể phát hành phiếu vượt hạn mức tài chính của trạm.','Có','U15-result.png',
'Khối lượng quy đổi là 1.600.000 g. Giá theo công thức là 20.000 + 3.198 × 5.000 = 16.010.000 đ. Kiểm tra DTO giới hạn phí nhập, sau đó chiến lược mới tính phí khi giá trị trống. Cần kiểm lần cuối trước khi lưu hoặc xác nhận ngoại lệ bằng văn bản.'),
('Nhân viên không thể gán người giao','Điều phối, dispatch/page.tsx dòng 52 và staff.actions.ts dòng 35–49',
'UC16 và AC-04.02.01 cho phép nhân viên trạm gán đơn. Có hai người giao hợp lệ, nhưng danh sách chọn trống. Quản lý cùng trạm thấy cả hai.',
'Nhân viên chọn ba đơn AT_HUB. Kiểm danh sách rồi chuyển sang quản lý để gán. Tải lại vai nhân viên và thử một đơn khác.',
'Phải nhờ quản lý hoàn thành bước bắt buộc. Luồng giao hàng bị gián đoạn.','Có','U17-dispatch.png',
'Trang dùng hàm lấy danh sách nhân sự dành cho ADMIN và HUB_MANAGER. Use case tương ứng cũng giới hạn hai vai. Không nên mở rộng quyền quản lý nhân sự. Cần truy vấn riêng danh sách người giao đang hoạt động tại trạm, rồi kiểm quyền lại khi gán. U18 là đối chứng.'),
('Nhãn mới nhất nằm ở sự kiện cũ nhất','Tra cứu công khai. tracking/page.tsx dòng 266 và order-timeline.tsx dòng 95–130',
'AC-06.01.01 và BR-06.01.03 yêu cầu lịch sử đúng trạng thái. Với đơn đang giao và đã giao, nhãn MỚI NHẤT đều chỉ Đã nhập kho.',
'Tra mã U01 sau khi giao và mã U02 sau điều phối. So nhãn với dòng cuối theo thời gian. Dùng U03 một mốc làm đối chứng.',
'Khách có thể hiểu hàng vẫn ở kho dù đã giao. Lịch sử nhiều mốc mất độ tin cậy.','Có','U30-latest.png',
'Kho dữ liệu sắp xếp createdAt giảm dần. Use case giữ thứ tự, trang bật reverse và timeline gắn nhãn vào phần tử 0 sau khi đảo. U32 có một mốc nên không lộ sai lệch. Nên chốt một quy ước sắp xếp và kiểm bằng hai hoặc ba sự kiện.'),
('Quét lại đơn vừa tạo mâu thuẫn kịch bản demo','Nhập kho. Slide Sprint 3 trang 17 bước 3 và order-status.constant.ts dòng 44–48',
'Slide và AC-04.01.01 mô tả quét thành công khi đơn chưa kết thúc. Đơn quầy đã AT_HUB nên quét bị từ chối, vẫn một log.',
'Nhân viên tạo phiếu có trạm. Sang Nhập kho, gõ mã U13 và Enter. Đợi hiện kết quả. Đối chứng với đơn CREATED tại U40.',
'Hướng dẫn khiến nhân viên tưởng nhận hàng thất bại và lặp bước không hợp lệ.','Không','U49-rescan.png',
'BR-03.01.05 đặt đơn tại trạm ngay khi tạo. Máy trạng thái không có AT_HUB sang AT_HUB. U41 đọc thông báo hơi sớm, U49 đợi xong mới là căn cứ chính. Đây là sai lệch giữa quy trình hướng dẫn và sản phẩm. Nên dùng đơn CREATED để minh họa quét, hoặc bỏ bước đó với đơn đã ở trạm. Không đề nghị tạo log trùng.')]
UDETAIL.append(('Đơn đã đối soát vẫn được tính vào số tiền cần nộp','Nộp COD. Slide Sprint 3 trang 8 bước 1 và src/app/shipper/cod-settlement/page.tsx dòng 35–48',
'Slide mô tả danh sách chỉ gồm đơn còn phải nộp. U01 và U06 đều đã CONFIRMED nhưng vẫn chọn được. Hai khoản 240.000 đ và 10.000 đ cùng nằm trong tổng 500.000 đ.',
'Sau khi duyệt U01 và nộp lại rồi duyệt U06, đăng nhập mới bằng vai giao hàng 01. Mở Nộp tiền COD, đối chiếu hai dòng với chi tiết phiên đã thu. Dừng trước khi gửi.',
'Người giao thấy số phải bàn giao cao hơn ít nhất 250.000 đ và phải lọc lại danh sách bằng tay. Không có bằng chứng thu tiền hai lần.','Có','U57-eligible.png',
'Trang lấy 50 đơn DELIVERED đầu tiên, lọc COD dương và chọn tất cả. Trang không loại đơn đã có phiên chờ hoặc đã xác nhận. U34 và U36 cho thấy máy chủ vẫn chặn phiên trùng. Nên lọc theo điều kiện lập phiên trước phân trang, giữ đơn bị từ chối để có thể nộp lại theo U55.'))
DDETAIL=[
('Không xem được trang sau và không lọc được trạng thái đọc','frontend/js/components/header.js dòng 118–134',
'PB56, US11.4. Phải có phân trang, lọc trạng thái và tổng chưa đọc độc lập. Chỉ thấy 12 mục đầu, thiếu nút và bộ lọc dù API có đủ dữ liệu.',
'D nhận 13 thông báo từ 13 bài. Đánh dấu riêng số 11. Xem chuông, sang trang 2 tìm số 01, lọc đã đọc rồi chưa đọc và so số trên chuông.',
'Thông báo cũ bị khuất từ mục thứ 13. Người dùng không thể rà toàn bộ yêu cầu chưa xử lý.','Có','B-D10-bell.png',
'header.js luôn lấy trang 1 với limit 12, không giữ page hoặc isRead, không dùng totalPages. D09 chứng minh API tách đúng 12 + 1.',
'Giữ trang, bộ lọc và số thứ tự truy vấn. Khi đổi lọc đặt lại trang đầu, dùng tổng trang máy chủ, bỏ kết quả cũ và lấy số chưa đọc riêng. Xem dòng 96–126 và 150–174 bản sửa.',
'D10, D11. Trước thiếu trang và lọc. Sau mở được số 01, lọc 1 đã đọc và 12 chưa đọc. Chuông vẫn 12.',
'D09, D13, D14 và D01–D08 đạt. Đánh dấu tất cả đưa số chưa đọc về 0.','F-D10-page2.png'),
('Chuyển trang dù thao tác đánh dấu thất bại','frontend/js/components/header.js dòng 135–144',
'PB58, US11.6. Phải đánh dấu đã đọc trước khi chuyển. Khi PATCH nhận 503 giả lập, trình duyệt vẫn mở trang yêu cầu, mục vẫn chưa đọc.',
'D bấm mục 13 chưa đọc. Mô phỏng một lần PATCH 503 trong trình duyệt. So URL, thông báo lỗi, trạng thái từ API. Thử lại khi dịch vụ sẵn sàng.',
'Người dùng tưởng thao tác xong nhưng chuông vẫn báo. Mất cơ hội thử lại ngay tại danh sách.','Có','B-D12-write-failed.png',
'Nhánh catch rỗng biến lỗi ghi thành kết thúc bình thường. Mã tiếp tục tính URL và chuyển trang dù chưa có xác nhận ghi.',
'Chỉ mở đích từ nhánh thành công. Khi lỗi hiển thị lời nhắc, giữ trang và cho thử lại. Chặn gửi lặp trong lúc chờ. Xem dòng 130–143 và 184–192 bản sửa.',
'D12. Trước mở post-requests khi chưa ghi. Sau ở lại my-posts, báo chưa thể đánh dấu. D13 dùng API thật thành công.',
'D08, D09, D13, D14 đạt. Điều hướng đúng bài sau thử lại và chuông xóa số khi đọc hết.','F-D12-write-failed.png')]
def items(k):
 for ix,((sub,codes),fields) in enumerate(zip(uf if k=='U' else df,UDETAIL if k=='U' else DDETAIL),1):
  cs=codes.split();x=case['U' if k=='U' else 'B'][cs[-1] if k=='U' else cs[0]]
  pos=ix+6
  yield {'id':ID[k][cs[0]],'r':pos,'sub':sub,'cases':cs,'when':stamp(x),'name':fields[0],'where':fields[1],'why':fields[2],'how':fields[3],'impact':fields[4],'choose':fields[5],'image':fields[6],'reason':fields[7],'remedy':fields[8] if k=='D' else None,'change':fields[9] if k=='D' else None,'reg':fields[10] if k=='D' else None,'afterpic':fields[11] if k=='D' else None}
def finding_report(k):
 blocks=[]
 for i in items(k):
  rec=next(r for r,row in tab[1 if k=='U' else 4][1].items() if row.get(f'B{r}')==i['sub'])
  x=['### '+i['id']+' — '+i['name'],f"Findings dòng {i['r']}, Review Record dòng {rec}. Kiểm lúc {i['when']} (UTC+7) trên {version[k]}. Vị trí ở {i['where']}.",i['why'],f"**Tái hiện** bằng {' và '.join(i['cases'])}. {i['how']}",f"**Ảnh hưởng**. {i['impact']}",i['reason']]
  if k=='D':
   x+=[f"**Mức L2.** Logic xử lý dữ liệu và trạng thái nằm trong thành phần chuông. Không đổi API, mô hình dữ liệu hay giao dịch phía máy chủ. {i['remedy']}",i['change']+' '+i['reg'],f"Bản sửa {f}. "+' · '.join(link(a,ev(z)) for a,z in [('Ảnh trước',i['image']),('Ảnh sau',i['afterpic']),('Ca gốc','D-BASE.md'),('Ca sau sửa','D-FIX.md'),('Bản vá','D-PATCH-notifications.patch'),('Hồi quy','F-SUITES.txt')])]
  else:
   pics=[n for n in files if n.endswith('.png') and n[:3] in i['cases']]
   x+=[' · '.join([link(n,ev(n)) for n in sorted(pics)]+[link('Chi tiết ca',ev('U-SUPP.md' if 'U57' in i['cases'] else 'U-CASES.md'))])]
  blocks.append('\n\n'.join(x))
 return '\n\n'.join(blocks)
def draft():
 x=['# Nội dung báo lỗi chuẩn bị cho SE_15','Chưa gửi. Chưa có phản hồi. Cột L trong Findings dành cho nhóm.','Chào nhóm SE_15,','Khi chạy DeliveryHub trên bản '+u+' với dữ liệu thử, mình ghi nhận các tình huống sau. Nhờ nhóm đối chiếu với bản đã giao, cho biết mã bàn giao V1/V2 và xác nhận quy tắc cước, phân vai điều phối, thứ tự sự kiện cũng như bước quét sau khi tạo đơn.']
 for i in items('U'):x+=[f"## {i['id']} — {i['name']}",i['why']+' '+i['how']+' '+i['impact']+' '+link('Ảnh',ev(i['image']))]
 x+=[link('Dữ liệu thử và kết quả',ev('U-CASES.md')),'Cảm ơn nhóm.']
 (A/'UR_DRAFT_NOT_SENT.md').write_text('\n\n'.join(x)+'\n','utf8')
if __name__=='__main__':
 data={k:list(items(k)) for k in 'UD'}
 assert [len(x) for x in data.values()]==[8,2]
 for k in 'UD':validate_public(finding_report(k))
 put('findings-final',data);draft()
 print('UR 8, DR 2. Đối chiếu cases-master.json và cases-extension.json. Bản báo lỗi chưa gửi.')
