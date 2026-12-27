from report_common import *
from urllib.parse import urlsplit
man='EVIDENCE_MANIFEST.md'
assert len(files)==76 and not drive['missing'] and all(v['ok'] and v['preview'] and v['same'] for v in drive['files'].values())
assert idn==tab[0][1][13]['A13']
assert js('findings-final')=={k:list(items(k))for k in 'UD'}
assert js('checklist-mapping')==json.loads(json.dumps(records))
urep,drep=DOC['U'],DOC['D']
def U(n):return list(items('U'))[n-1]['id']
def D(n):return list(items('D'))[n-1]['id']
panels={
'U':{
 7:('SE_15, Product Vision 1.0',urep,'DeliveryHub theo dõi từng lần bàn giao, phân công theo trạm và kiểm soát thu hộ. Đã khảo sát trên d6f3af6. Chưa có SHA xác nhận V1 hoặc V2. Các phép thử do tác nhân hỗ trợ thực hiện.'),
 8:('7 US trong F03, F04, F05, F06',urep,'Chọn US-03.01, 03.02, 04.01, 04.02, 04.03, 05.02 và 06.01 theo cùng hành trình bưu kiện. N2 là đặc tả tính năng. N3 bị từ chối quyền đọc nên chưa đối chiếu được ưu tiên từng Sprint.'),
 9:('15 AC của 7 US',urep,'Các AC có thể thử bằng đơn, vai và lịch sử. Cần nêu rõ cách làm tròn cân quy đổi, trần cước sau khi tính và điều kiện đơn đã nhập kho. Xem ma trận UR02.'),
 10:('BR-03.01.05, UC15 và slide 17',urep,'Đơn vừa lập ở quầy đã mang trạng thái AT_HUB. Kịch bản lại yêu cầu quét để nhập kho. Cần chỉ rõ chỉ quét đơn CREATED. Đối chiếu '+U(7)+'.'),
 11:('Nguồn phiên bản và phạm vi tra cứu',urep,'J14 trống. So nhánh, tag, PR #13, CI #58 và mốc chạy. CI ở 124159d chỉ khác tài liệu Product Vision. V1 NOT PROVIDED, V2 AMBIGUOUS. Không gán website hiện tại cho bản nộp.'),
 12:('Nghiệm thu từ quầy tới đối soát',urep,'10/15 AC và 3/7 US đạt trên mẫu. Cước tự tính 16.010.000 đ vượt trần nhưng vẫn lưu ở U15 và U46. '+U(4)+'. Xem thêm các ID tại G23, G22, G25, G18 và G26.'),
 13:('Checklist và đặc tả F01–F07',urep,'Nhóm khai 26/26 US. Đếm được 26 mã và 58 AC. Trong mẫu, US-03.02, 04.03 và 05.02 đạt. Chưa có quyền N3 để đối chiếu từng PBI đã báo xong.'),
 14:('Phân quyền xem đơn, U20 và U51','U-SUPP.md','Đổi giữa hai người giao cùng trạm. Đơn chỉ xuất hiện ở người được gán. Chưa kiểm hết các cặp trạm.'),
 15:('Prototype, UC15, UC16, UC22, UC23',urep,'UC15 thiếu nhánh đã nhập kho. UC16 nêu hai vai điều phối. UC22 cần tách kiểm trùng khi ghi và kiểm điều kiện hiển thị. N9 là sơ đồ lớp, O9 lặp sơ đồ hoạt động N8.'),
 16:('4 màn trong HTML mẫu',urep,'Danh sách, tạo đơn, nhập trạm và tra cứu có đối ứng. Đã so trạng thái và kết quả, không tính khác biệt bố cục đơn lẻ. Xem U16, U01, U40, U49 và U25.'),
 17:('Từ UC15 tới UC23','U-CASES.md','U40 nhập được từ CREATED, U49 bị chặn khi đã AT_HUB. U17 không chọn được người giao, U18 quản lý gán được. Sau U24 có ba mốc và U35 xác nhận đúng tiền.'),
 18:('Nhãn thời gian khi tra cứu','U30-latest.png','U30 và U31 gắn MỚI NHẤT vào lúc nhập kho dù đang giao hoặc đã giao. U32 chỉ có một mốc nên nhãn đúng. '+U(6)+'.'),
 19:('Nguy cơ chọn nhầm khi lập phiên COD','U57-eligible.png','Danh sách tính lại hai đơn đã xác nhận, làm tổng hiển thị cao thêm ít nhất 250.000 đ. Chặn ghi trùng vẫn hoạt động. Xem '+U(8)+'.'),
 20:('58 TC, 159 ca tự động, 5 bộ dữ liệu','U-SUITES.txt','57 TC dẫn AC, một TC dẫn BR. Chạy lại 144/144 ca nội bộ và 15/15 E2E đạt. Bổ sung kiểm số thực lưu sau nhập, vai điều phối và thứ tự nhãn tra cứu.'),
 21:('Đơn và phiên thu hộ tự tạo','U-CASES.md','U01, U18, U24, U28, U33 và U35 theo cùng đơn. Phiếu 1.000 g có cước 20.000 đ. Quản lý điều phối, người giao thu 240.000 đ, trạm xác nhận đúng một lần.'),
 22:('Cân vượt mức, COD âm, nhập sai','U-CASES.md','U08/U44 giữ cân khác 50.001 g. U09/U45 biến tiền âm thành dương. Chặn 0 g và 50.000.001 đ COD. '+U(2)+' và '+U(3)+'.'),
 23:('Ngưỡng cước 1.000 g','U05-result.png','U05 và U47 quy đổi 1.000,4 g nhưng thu 20.000 đ, thiếu 5.000 đ. U06 đúng 1.000 g là đối chứng. '+U(1)+'.'),
 24:('Phạm vi 57 lượt độc lập','U-SUPP.md','U01–U50 có 35 đạt, 15 trượt thô. U51–U57 thêm 6 đạt, 1 trượt. Loại U38 do sai tiêu chí và dùng U48 để kiểm giữ phiên. Tổng hợp lệ 41 PASS, 15 FAIL trên 56 lượt.'),
 25:('Tạo đơn, gán, giao, tra cứu, thu hộ','U-CASES.md','U17/U43 không gán được khi là nhân viên. Đổi sang quản lý tại U18 mới đi tiếp đến giao và duyệt ở U35. Luồng nhân viên chưa đạt trọn vẹn. '+U(5)+'.'),
 26:('Slide Sprint 3 trang 8, 17 và video',urep,'U49 quét đơn đã ở kho bị từ chối. U57 vẫn chọn được hai đơn đã thu. Xem 12 khung video, chưa xác định SHA từ video. '+U(7)+' và '+U(8)+'.'),
 27:('Từ chối và nộp lại đối soát U06','U-SUPP.md','U51–U56 đạt. Hai phiên đều có đúng một dòng 10.000 đ. Phiên đầu REJECTED, phiên sau CONFIRMED. Không suy giao dịch trùng từ danh sách sai ở U57.'),
 28:('Ba sửa đổi lịch sử, thiếu Bug ID V1',urep,'U37 kiểm bỏ số 0 dẫn tại 60934bb, U48 kiểm phiên tại ad74a54, U39 kiểm nút đăng nhập nhanh tại b9b6ab0. Cả ba đạt trên mã khảo sát. Chưa đủ căn cứ quy về V1.'),
 29:('8 sai lệch trên snapshot, chưa xác nhận lỗi mới V2',man,'Chưa gửi, chưa có phản hồi.\n'+'\n'.join(U(i) for i in range(1,9))),
 30:('Tình trạng kiểm chứng và báo lỗi',urep,'Có bản nháp nội bộ. Chưa liên hệ nhóm. Không có phản hồi để ghi ở L. Tra ID tại G và báo cáo nếu hàm gốc của Sheets không trả ID trong Excel. Sinh viên cần tự xác minh.')},
'D':{
 7:('SE_08, FastAPI, HTML/JS và PostgreSQL 16.16',drep,'Dựng từ 2f6260b. Chạy hai dịch vụ và luồng trao đồ D01–D05. Mã tĩnh không cần đóng gói riêng. Tác nhân hỗ trợ thực hiện. V1 NOT PROVIDED, V2 AMBIGUOUS.'),
 8:('Đối chứng môi trường trước khi chấm','B-SUITES.txt','Locale C gây sai tìm kiếm tiếng Việt, cấu hình CORS lần đầu chưa phù hợp. Đã tách CSDL ICU vi-VN, truyền đúng danh sách origin trong phiên kiểm thử. Không tính lỗi môi trường vào Findings.'),
 9:('Sơ đồ 05, 06 và các lớp triển khai',drep,'Đối chiếu HTML/JS, router FastAPI, service, repository và PostgreSQL. Còn SQL ở service bàn giao. Hướng dẫn riêng về kiến trúc và mã AI chưa có. Không quy nguồn gốc mã.'),
 10:('Dữ liệu qua biên web và API','B-HTTP.txt','D09 kiểm được dữ liệu 12 + 1 và bộ lọc phía API. Thành phần chuông chỉ gọi trang đầu. Nhật ký HTTP chỉ dùng để so thao tác, xem thêm kết quả ở D-BASE.'),
 11:('Duyệt, hủy, chốt và điều hướng','D-BASE.md','D06–D07 không tạo hai bàn giao. D12 vẫn chuyển trang sau PATCH 503 giả lập, trạng thái chưa đọc còn nguyên. '+D(2)+'.'),
 12:('Thay đổi nghiệp vụ tại PR #7, #9, #11, #18',drep,'So diff với cha thứ nhất. #7 thêm thao tác, #9 kiểm chủ và khóa, #11 có tham số phân trang nhưng giao diện bỏ qua. #18 sửa giờ, hết phiên và số chờ đánh giá.'),
 13:('ERD 07 và lược đồ hai CSDL',drep,'Cùng 7 bảng, 70 cột, 56 ràng buộc và 25 chỉ mục mỗi bản. So khóa và quan hệ posts, receive_requests, handovers. Đọc ba migration, chưa diễn tập nâng cấp dữ liệu cũ.'),
 14:('Activity 02 và Sequence 04A',drep,'Truy vết duyệt, hủy, hẹn và hoàn tất trong D01–D07. Chủ bài xác nhận, người nhận đối chiếu. Yêu cầu còn chờ bị từ chối khi hoàn tất.'),
 15:('Kế hoạch và kết quả vòng cuối','B-SUITES.txt','155 ID khớp đặc tả và báo cáo. 155 hệ thống, 87 pytest và 20 frontend đều đạt trên mỗi bản. Không cộng lại 8 ca DB. Chưa chạy lại toàn bộ 48 UI.'),
 16:('BUG-01, BUG-02, BUG-03 và hồi quy','D-FIX.md','D04, D03, D08 tương ứng đều đạt trên gốc và sau sửa. D01–D14 từ 11/14 lên 14/14. D15–D18 đạt 4/4 riêng trên bản sửa. Chưa xác nhận Bug Report thuộc V1.'),
 17:('Báo cáo 9 mẫu và 54 vị trí',drep,'Kiểm Repository và Dependency Injection qua truy vấn, vòng đời kết nối và Depends. So thêm Singleton, Observer và máy trạng thái. Polling đơn thuần chưa chứng minh Observer.'),
 18:('Cập nhật số chờ đánh giá','F-D04-rated.png','Ở D04, bộ đếm đi từ 0 lên 1 rồi về 0 sau đánh giá. Có nơi phát và nơi nhận sự kiện pending-reviews-changed. Kiểm thêm trên bản sửa để phát hiện ảnh hưởng ở header.'),
 19:('US9.2, 10.3, 10.4, 11.4, 11.6',drep,'Ba US trao đồ đạt. PB56 yêu cầu lọc và xem đủ thông báo. D10–D11 trượt dù API đúng. '+D(1)+'. US11.6 sai khi ghi lỗi, đối chiếu '+D(2)+'.'),
 20:('Sprint 2, PB42, PB48, PB49',drep,'O3 và O4 có cùng 55 US, trong đó 52 Done. Kiểm sáu nhiệm vụ của ba US Sprint 2 qua mã, dữ liệu, ca nhóm và D01–D07. Đủ bằng chứng ở mẫu này.'),
 21:('Tác giả, PR, người duyệt và merge',drep,'72 commit không phải merge tại mốc chạy. 20 PR, 19 đã gộp, API không trả bản ghi review chính thức. Đối chiếu 8 cột và 6 dòng tự khai. Thiếu hướng dẫn riêng nên chưa xếp hạng công sức.'),
 22:('Lịch sử giới hạn 12 mục và bản vá riêng','D-PATCH-notifications.patch','4bf6b48 thay đổi phân trang rồi bị hoàn tác ở bb662d0. Cây mã khớp bản thử. Có dấu vết nhóm biết giới hạn. Hai L2 được sửa trên nhánh riêng ở 3b9fe63. Không push.')}}
def href(target,caption):
 assert target.startswith('https://') and not re.search(r'[\s"<>]',target)
 return {'url':target,'label':caption}
def evid(n,caption=None):
 return href(ev(n),caption or {man:'Danh mục minh chứng',urep:'Báo cáo UR',drep:'Báo cáo DR','D-PATCH-notifications.patch':'Bản vá chuông'}.get(n,P(n).stem))
def source(k,z):
 refs=z['links'];r=z['row'];j=z['src']
 if not refs:return None
 if k=='D' and j==54:
  path=next(P('run08').glob('*.pdf')).name
  slide=anchor(k,quote(path,safe='/'))
  if len(slide)<=245:return href(slide,'Slide PDF trong kho')
  return href(GB['D']+'/tree/'+b,'Kho có slide PDF')
 if k=='U' and j==3:return href(CH[k],'N3 trong checklist')
 if k=='U' and j==9:return href(CH[k],'Sơ đồ N9 và O9')
 if k=='U' and j==8:return href(CH[k],'Hoạt động N8 và O8')
 if k=='U' and j==35:return href(CH[k],'Hướng dẫn N35 và demo O35')
 if k=='D' and j in (32,35):return href(CH[k],f'Ô O{j}, xem cả hai URL')
 if len(refs)>2:
  return href(CH[k],f"Checklist {refs[0][0]}:{refs[-1][0]}")
 key,url=refs[-1] if k=='D' and len(refs)==2 and refs[-1][0]=='Git' else refs[0]
 if len(url)>245:return href(CH[k],f'Checklist {key}')
 if k=='U' and j==35:key,url=refs[-1]
 short={'github.com':'GitHub','docs.google.com':'Tài liệu','drive.google.com':'Drive','it3180-project.onrender.com':'Demo'}.get(urlsplit(url).hostname,'Nguồn')
 return href(url,short+(' '+key if key!='Git' else ' tại mốc chạy'))
samples={
'U':{
 7:'Product Vision 1.0',8:'F01–F07',10:'US-03.01, 03.02, 04.01–04.03, 05.02, 06.01',11:'U01, U16, U25, U40',
 12:'Sáu loại sơ đồ, N7–N12',13:'UC15, UC16, UC22, UC23',14:'N8 và O8, nhập trạm',15:'N9. O9 trùng N8',16:'Tương tác ứng dụng, N10',17:'Kiến trúc, N11',18:'Docker, N12',19:'ERD N13, Prisma',
 22:'58 mã TC F01–F07',26:'5 tệp mock',28:'CI #58',29:'CI #58, N22',30:'CI #58, N23–S23',
 33:'Prisma Client',36:'ShippingFeeStrategy',37:'Đăng ký và hủy theo dõi',39:'F03–F06',40:'Triển khai cục bộ',41:'Next.js, Prisma, U01',42:'Render, chỉ kiểm phản hồi',43:'U17, U18, U20, U51',44:'Địa chỉ O35',49:'API health',50:'U01, U16, U25, U40',51:'8 model Prisma',52:'16 tệp Markdown',53:'144 ca nội bộ, 15 E2E',54:'Sprint 3, trang 17',55:'N51, 12 khung video'
},
'D':{
 7:'O2, D01–D05',8:'O3, 55 US',9:'O4, Sprint 1–3',10:'US9.2, 10.3, 10.4, 11.4, 11.6',11:'Hình 5.1–5.10',12:'01–06, sáu tệp UML',13:'01, chủ bài và người xin',14:'02, D01–D07',15:'03, các lớp nghiệp vụ',16:'04A, D01–D05',17:'05, ba thành phần',18:'06, web và API',19:'07, bảy bảng',
 20:'155 hệ thống, 87 pytest, 20 frontend',21:'tests/README.md',22:'155 mã hệ thống',23:'48 mã UI, chỉ đếm',24:'87 pytest, 8 DB, 20 hợp đồng',25:'4 E2E',26:'Bộ dữ liệu thử',27:'Báo cáo 310 ca',28:'README, kết quả 02–04',29:'D04, D03, D08',30:'34 ảnh và 5 log',31:'05, ca tự động',32:'Repository, Dependency Injection',33:'Ba trường hợp dùng chung',37:'D04, số chờ đánh giá',38:'Mục 38–43 của nhóm',39:'52 mã US',40:'Dựng máy cục bộ',41:'Web, D01–D05',42:'API và tệp tĩnh',43:'D01–D08',44:'Nguồn 43, chỉ có demo cục bộ',45:'US9.2, 10.3, 10.4, 11.4, 11.6',46:'Sprint 1, chỉ đếm',47:'PB42, PB48, PB49',49:'44 API nghiệp vụ',50:'14 trang HTML',51:'7 bảng, 56 ràng buộc',52:'29 tệp Markdown',53:'13 tệp kiểm thử',54:'PDF 13 trang, PR #19',55:'4 MP4, 12 khung mỗi tệp'
}}
def proof(k,z):
 r=z['row']
 if all(v is None for v in z['actual']):
  assert r not in samples[k]
  return None
 ref=samples[k][r]
 if k=='U':
  name={53:'U-SUITES.txt'}.get(r,urep)
 else:
  name={20:'B-SUITES.txt',22:'B-SUITES.txt',29:'D-BASE.md',37:'B-D04-rated.png',41:'D-BASE.md',43:'D-BASE.md'}.get(r,drep)
 loc=f'Phụ lục {rfull[k]}, dòng RR {r}' if name in DOC.values() else P(name).stem
 rev=version[k][:7]
 if k=='U' and r in (28,29,30):rev='124159d'
 if (k=='U' and r in (42,44,55)) or (k=='D' and r in (7,8,9,11,44,55)):rev='27/12/2026'
 return evid(name,f'{loc}\n{rev} · {ref}')
def note(k,z):
 if k=='U' and z['row']==7:
  return href(CH[k],'Phạm vi tạm thời của F–I là 4 người đầu. Xem E–L trong checklist gốc và phụ lục 8 người ở báo cáo UR cục bộ. Cần xác nhận cách trình bày với giảng viên.')
 return safev(z['notes']).strip() or None
def findcells(k,x):
 r=x['r'];c=x['cases'];label=' / '.join(c)
 revision=version[k]+'\n'+('15/12/2026 00:08:33' if k=='U' else '14/12/2026 21:09:15')+' UTC+7'
 if k=='U' and r>=13:revision+='\nSlide Sprint 3, 650d1e88781126b7ee93a91351348f60f71e9deb, 29/11/2026 18:57:38 UTC+7'
 if k=='D':revision+='\nPB O3, Last-Modified 14/12/2026 10:38:53 GMT. SHA-256 d0ba56a629714812c13e8955f75bbb41afd7e179e604dc40a6389c0451c16fb2'
 assert x['id']==f"202416568-{x['sub']}-{r-6:02d}"
 cells=[x['sub'],x['where'],revision,{'vn':x['when']},x['id']+'\n'+x['why'],label+'. '+x['how'],x['impact'],evid(x['image'],x['image']),x['choose'],None]
 if k=='D':
  cells+=['L2',x['reason']+'\n'+x['remedy'],href(anchor('D','frontend/js/components/header.js',118 if r==7 else 135),b),
   evid('D-PATCH-notifications.patch',f),evid('D-BASE.md',label+'. node tools/review08.cjs run08 before2. Cùng bộ ca trên fix08 after1.'),
   evid('D-FIX.md',x['change']),evid('F-SUITES.txt',x['reg']+' 262/262 mỗi bản. Thêm 4/4 sau sửa, xem F-EXTRA.')]
 return dict(zip('CDEFGHIJKLMNOPQRS',cells,strict=False))
def main():
 bundle={'name':RR,'identity':idn,'source':ori,'folder':group,'status':'BLOCKED','online_id':None,'access':'Không thấy bản RR 202416568. Tạo Google Trang tính và tải tệp ở Nhóm 2 bị vô hiệu hóa. Chưa cấp quyền giảng viên.','viewer':'giangvth@soict.hust.edu.vn','manifest':files[man],'sheets':{},'checks':{},'allLinks':{},'instructions':['Tạo bản sao mẫu Google gốc vào Nhóm 2 chỉ sau khi có quyền, kiểm tra lại MSSV và tên. Nếu có bản tương ứng phải xác minh chính chủ và dữ liệu trước khi đồng bộ.','Trước khi ghi, nếu DR - Checklist vẫn có J6 là Ghi chú, thêm 4 cột trước J và sao định dạng từ I. Sau khi chèn, xác nhận N6 là Ghi chú và S,T vẫn là cột công thức.','Chỉ ghi addresses được chỉ định sau khi so ví dụ. Null chỉ biểu thị ô nhập không có dữ liệu trên bản mẫu mới. Không xóa phản hồi hoặc dữ liệu thật trên Sheets đã có. Ngày giờ theo UTC+7.','Các đối tượng url,label là liên kết văn bản. Với các nguồn nhiều đường dẫn, lấy danh sách đầy đủ từ allLinks để gắn từng phần văn bản. Giữ nguyên công thức, xác minh ID, tỷ lệ, quyền và xuất lại Excel.']}
 for k,i in [('U',1),('D',4)]:
  rec,find,ck=[s[0]for s in tab[i:i+3]]
  cells={'B2':idn}if k=='U' else {}
  assert set(panels[k])==set(range(7,31 if k=='U' else 23))
  for r,(title,target,text)in panels[k].items():
   assert len(text)<255 and tab[i][1][r]['B'+str(r)].startswith(rfull[k])
   cells[f'D{r}']=title
   cells[f'F{r}']=evid(target)
   cells[f'G{r}']=evid(man if r==29 else DOC[k],text)
  bundle['sheets'][rec]=cells
  body={};checks=[]
  for x in items(k):
   r=x['r'];j=next(n for n,row in tab[i][1].items()if row.get(f'B{n}')==x['sub'])
   assert x['id'] in cells['G'+str(j)]['label']
   for a,v in findcells(k,x).items():
    if a=='L' and r>(9 if k=='U' else 7):continue
    body[a+str(r)]=v
   checks.append({'r':r,'id':x['id'],'sub':x['sub'],'task':x['sub'][:4],'record':j,'cases':x['cases']})
  bundle['sheets'][find]=body
  bundle['checks'][k]=checks
  people='FGHI' if k=='U' else 'FGHIJKLM'
  names=membernames(k);assert len(set(names))==8
  grid={a+'6':n for a,n in zip(people,names)}
  bundle['allLinks'][k]=[{'row':z['row'],'src':z['src'],'links':z['links'],'names':z['names']}for z in records[k]]
  for z in records[k][:49]:
   r=z['row'];assert 7<=r<=55
   if r==35:
    assert not z['template'] and not z['src'];continue
   letters='CD'+people+('JKLMNQ'if k=='U'else 'NOPQRU')
   vals=[*z['qty'],*z['names'][:len(people)],note(k,z),source(k,z),*z['actual'],proof(k,z)]
   for c,v in zip(letters,vals,strict=True):
    if v is not None:grid[c+str(r)]=v
  bundle['sheets'][ck]=grid
  print(k,'Record',len(cells),'Findings',len(body),'Checklist',len(grid),'header',len(people),'records',len(panels[k]))
 assert list(bundle['sheets'])==[t[0]for t in tab[1:]]
 inputs=bundle['sheets']
 links=[q for s,m in inputs.items()for a,q in m.items()if isinstance(q,dict)and 'url'in q]
 assert all(len(q['url'])<=250 and len(q['label'])<=250 for q in links)
 assert all('file:///'not in t and 'example.invalid' not in t for t in (str(inputs),))
 scan(json.dumps(inputs,ensure_ascii=False))
 put('RR_PENDING_SYNC_202416568',bundle)
 print('BLOCKED online. Input cells',sum(len(q) for q in inputs.values()),'hyperlinks',len(links),'distinct',len({q['url']for q in links}))
 print('Date keys',sum('vn'in v for q in inputs.values()for v in q.values()if isinstance(v,dict)))
if __name__=='__main__':main()
