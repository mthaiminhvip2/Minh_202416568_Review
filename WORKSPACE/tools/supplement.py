from facts import *
from evidence import lines,write
extra=lines('uradd1')+lines('ureligible1')
assert [x['id'] for x in extra]==[f'U{j}' for j in range(51,58)]
assert [x['result'] for x in extra]==['PASS']*6+['FAIL']
assert all(x['sha']==u for x in extra)
assert all(x['id'] not in case['U'] for x in extra)
subid='202416568-UR05-B02-08'
def build():
 p=root/ROLE['U']
 out=['# U-SUPP · Điều phối và đối soát COD','SE_15 · 27/12/2026 · giờ Việt Nam (UTC+7). Tác nhân hỗ trợ thực thi trên dữ liệu thử cô lập. Sinh viên cần kiểm lại. Bổ sung U51–U57 cho U-CASES. Không thay đổi U01–U50.',f'Bản khảo sát {u}. Chưa xác nhận được mốc nộp. U01 là TRK-20261227-ELIUIU. U06 là TRK-20261227-COFAPS. Truy vấn đối chiếu chỉ đọc, trình duyệt chỉ kết nối tới ứng dụng cục bộ.', 'U51–U56 đạt. U57 ghi nhận '+subid+'. Hai đơn đã thu 240.000 đ và 10.000 đ vẫn được tính trong 500.000 đ trên giao diện. Dòng thử thứ ba không thuộc phép đối chiếu này. Ảnh U57-eligible.png đã che tên khách và dòng ngoài mẫu. U57 dừng trước khi gửi. U34 và U36 đã xác nhận máy chủ ngăn tạo phiên trùng.']
 for x in extra:
  out+=['## '+x['id']+' · '+x['story']+' · '+x['result'],table(['Mục','Dữ liệu'],[['Kiểm lúc',stamp(x)],['Vai',x['role']],['Khởi tạo',x['init']],['Thực hiện',x['steps']],['Kỳ vọng',x['expected']],['Thực tế',x['actual']],['ID đối chiếu',subid if x['id']=='U57' else '—']])]
 out+=['## Nhật ký HTTP bổ sung','Giờ UTC, chỉ giữ phương thức, đường dẫn nghiệp vụ, mã HTTP và nhãn vai. Kết luận dựa vào giao diện và dữ liệu, không suy ra từ mã HTTP.']
 for path in ['uradd1','ureligible1']:
  pth=A/path/'http.log'
  x=clean(rd(pth)).strip()
  assert '@' not in x and '?' not in x and not re.search('manager[.]cg|staff[.]cg|shipper0',x)
  out+=['SHA-256 nhật ký gốc '+sha(pth),'~~~text\n'+x+'\n~~~']
 t='\n\n'.join(out);validate_public(t)
 write(p/'Test_Cases_Results'/'U-SUPP.md',t)
 write(p/'Screenshots'/'U57-eligible.png',(A/'ureligible1/U57-eligible.png').read_bytes())
 put('cases-extension',extra);print('U51–U57',len(extra),'staged',[(a.name,sha(a)) for a in p.rglob('U*') if a.is_file() and a.name in ['U57-eligible.png','U-SUPP.md']])
if __name__=='__main__':build()
