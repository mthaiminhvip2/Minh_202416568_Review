"""Locally enrich the reports with public PR and workflow details. No Drive output."""
from facts import *
from history_links_202416568 import verified
def evidence():
 rows=verified()
 rec=js('jobs-R50')
 by_ref={v['html_url']:v for v in rec['runs'].values()}
 j={k:by_ref[t['url']] for k,t in rows.items() if 'CI' in k or 'CD' in k}
 j['UCI58']=rec['runs']['49334315125']
 assert j['UCI59']['head_sha']==u and j['UCI58']['head_sha']==rev('U','124159d')
 assert j['DCI24']['head_sha']==b and j['DCD1']['head_sha']==j['DCI25']['head_sha']==rev('D','09b7d63')
 assert j['DCI27']['head_sha']==rev('D','bb662d0')
 assert all(t['status']=='completed'and t['conclusion']=='success'for t in j.values())
 sub={s['name']:s['state']for t in j['DCD1']['jobs']for s in t['steps']}
 assert sub['Chờ bản mới lên và kiểm tra web thật']=='skipped'
 assert sub['Gọi Deploy Hook của Render']=='success' and sub['Chạy thử container deploy']=='success'
 lines=git('sources/git08','show','09b7d63:.github/workflows/deploy.yml').splitlines()
 assert all(t in lines[i-1] for i,t in [(120,'if [ -z "$HOOK" ]'),(122,'exit 0'),(128,"if: env.HOOK != ''")])
 assert all(q['base_sha']==rev('U','12d9233') and q['via_fork'] and q['closed_at']=='2026-12-14T11:22:28Z' and not q['merged'] for q in rec['pr'].values())
 assert js('cases-extension')[-1]['id']=='U57' and js('cases-extension')[-1]['result']=='FAIL'
 assert all(case['U'][k]['result']==v for k,v in [('U17','FAIL'),('U43','FAIL'),('U34','PASS'),('U36','PASS')])
 assert all(not r['deployments']and len(r['runs'])==r['total_runs'] for r in js('deploy-R48')['repos'].values())
 return rows,j
def extras(k):
 rows,j=evidence()
 def label(n,t):return link(t,rows[n]['url'])
 def hour(n,field='created_at'):
  v=dt.datetime.fromisoformat(j[n][field]).astimezone(dt.timezone(dt.timedelta(hours=7)))
  return v.strftime('%H:%M:%S')
 def interval(n):return hour(n)+'–'+hour(n,'updated_at')
 if k=='U':
  return [
   '### Đối chiếu phát hiện với các đề xuất sửa trước hạn',
   'Trên main, GitHub ghi nhận CI #58 sau lần đẩy mã ngày 14/12, từ '+interval('UCI58')+'. Lần '+label('UCI59','CI #59')+' của mã đã chạy diễn ra từ '+interval('UCI59')+' ngày 15/12. Cả hai thành công. Đây là khoảng từ lúc tạo đến lần cập nhật cuối của tác vụ CI. Không có bản ghi triển khai trong mục Deployments của kho để gắn website với một trong hai SHA.',
   table(['Nguồn trên kho SE_15','Điều đã được mô tả','Đối chiếu độc lập'],[
    [label('PR18','PR #18')+' · dòng 11 Findings','Nhân viên kho có quyền bàn giao nhưng không đọc được danh bạ dành cho quản lý.','U17 và U43 tái hiện danh sách trống. U18 làm đối chứng với vai quản lý. Giữ một phát hiện về điều phối.'],
    [label('PR29','PR #29')+' · dòng 14 Findings','Danh sách nộp COD còn hiển thị cả đơn đã lập phiếu.','U57 hiển thị cả hai đơn đã đối soát. Tổng gợi ý thừa 250.000 đ. U34 và U36 cho thấy yêu cầu nộp lại bị chặn.'],
    [label('PR17','PR #17')+' và '+label('PR33','PR #33'),'ID lặp trong một phiếu, gửi đồng thời hoặc tổng COD qua nhiều trang.','Các điều kiện này khác việc chọn lại đơn ở U57. Không suy ra hệ thống ghi tiền hai lần hoặc tổng giữa các trang bị sai từ ca đó.']]),
   'Cả bốn PR xuất phát từ bản sao của kho, cùng nhắm vào main ở 12d9233 và đóng lúc 18:22:28 ngày 14/12, không được gộp. Hai tệp `staff.actions.ts` và `cod-settlement/page.tsx` giữ nguyên nội dung từ mốc đó qua CI #58 đến bản khảo sát. Mô tả công khai có trước lần thử của reviewer. Chưa có căn cứ nhóm xác nhận hoặc báo đã sửa hai hiện tượng ở dòng 11 và 14 trên V1. Không tính hai mục này là phát hiện mới của V2, không cộng thêm ID và không điền phản hồi ở L.']
 return [
  '### Phạm vi xác nhận của CI và CD',
  'Trên GitHub ngày 14/12, '+label('DCI24','CI #24')+' của 2f6260b được tạo lúc '+hour('DCI24')+' trên main. '+label('DCI25','CI #25')+' của 09b7d63 được tạo lúc '+hour('DCI25')+' trên deploy. Cả hai chạy đạt hai phần backend và frontend. '+label('DCI27','CI #27')+' của bb662d0 sau hoàn tác ngày 26/12 cũng đạt. Các lần này phân biệt được hai nhánh tại hạn nộp, nhưng chưa xác nhận nhóm đã bàn giao nhánh nào.',
  'Ở '+label('DCD1','CD #1')+' trên deploy ('+interval('DCD1')+' ngày 14/12), bước chạy thử container đạt. GitHub ghi bước kiểm tra website thật là **skipped**. Trong '+label('Dfile','quy trình triển khai, dòng 118–132')+', bước gọi triển khai có thể thoát thành công khi chưa cấu hình đích, còn bước chờ bản mới có điều kiện chạy riêng. Vì vậy trạng thái thành công của CD chưa chứng minh Render đã nhận hay đang phục vụ 09b7d63. Tài liệu chỉ đưa địa chỉ minh họa. Tất cả phép kiểm trước và sau sửa trong báo cáo đều chạy cục bộ.']
def extra_count():
 rows=verified()
 a,b=[f(t['at'][11:19]for t in rows.values())for f in (min,max)]
 return 'Từ '+a+' đến '+b+' ngày 27/12, đã kiểm thêm **10/10** liên kết lịch sử GitHub trên cả hai báo cáo cục bộ, gồm bốn PR, năm lần chạy CI/CD và một tệp quy trình. Tổng cộng **166/168** địa chỉ nguồn trả nội dung. Hai địa chỉ còn thiếu là N3 và O54. Tệp và thư mục minh chứng trên Drive được đếm riêng.'
