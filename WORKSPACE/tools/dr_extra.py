from facts import *
from evidence import lines,write
edges=lines('edgefix1')
assert [r['id'] for r in edges]==['D15','D16','D17','D18'] and all(x['sha']==f and x['result']=='PASS' for x in edges)
def etable():
 return table(['Ca','Giờ VN','Thiết lập và thao tác','Kỳ vọng','Thực tế','Kết quả'],[[x['id'],vn(x),x['init']+'. '+x['steps'],x['expected'],x['actual'],x['result']] for x in edges])
if __name__=='__main__':
 x=['# F-EXTRA · Kiểm tra hồi quy chuông thông báo','DR · SE_08 · ngày 27/12/2026, giờ Việt Nam. Dữ liệu thử được tạo riêng. Tác nhân hỗ trợ kiểm tra trên bản sửa cục bộ '+f+'. Bốn ca bổ sung chỉ chạy sau sửa, tách khỏi 14 cặp đối chứng. Không coi đây là kết quả kiểm trên phiên bản bàn giao chính thức.','D là chủ 25 bài thử. E gửi một yêu cầu cho mỗi bài. D đọc một mục trước khi mở chuông. D16 trì hoãn truy vấn đọc cho tới khi kết quả lọc chưa đọc hiển thị. D17 giả lập phản hồi lỗi 503 của thao tác ghi trong trình duyệt. D18 bỏ giả lập để thử lại. Đối chiếu US11.4 và US11.5.',etable(),'## Kết quả trình chạy','~~~text\n'+rd(A/'drEdges1.log').strip()+'\n~~~','## HTTP của các lệnh tạo dữ liệu và đọc đối chứng','Các mốc ở hai phần nhật ký dùng UTC. Bản ghi HTTP này chỉ gồm lời gọi của chương trình dựng mẫu và đối chiếu. Phản hồi mô phỏng trong trình duyệt được ghi ở kết quả D17. Không gồm nội dung yêu cầu hoặc thông tin đăng nhập.','~~~text\n'+rd(A/'edgefix1/api.log').strip()+'\n~~~','SHA-256 tập lệnh chạy '+sha('tools/edge08.cjs')+'. SHA-256 kết quả JSONL '+sha(A/'edgefix1/cases.jsonl')+'.']
 t='\n\n'.join(x);validate_public(t)
 path=root/ROLE['D']/'Logs'/'F-EXTRA.md';write(path,t)
 print('DR extra',len(edges),sha(path))
