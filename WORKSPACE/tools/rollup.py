from mapping import *
from urllib.parse import quote
def extra_link(k,j):
 if k=='U':return ''
 p=basic(syn[k][0],j,'O').split(';')[0].split('\n')[0].strip()
 if not p or p.startswith(('http','Slide')):return ''
 if (P('run08')/p).exists():return anchor(k,p.rstrip('/'),tree=(P('run08')/p).is_dir())
 return ''
def mrows(k):
 seen=set(); base=MAP[k]
 assert set(MS[k])==set(range(7,56)) and len(set(base.values()))==len(base)
 for r in list(range(7,56))+[None]*(len(syn[k][0])-1-len(base)):
  j=base.get(r) if r else min(set(range(2,len(syn[k][0])+1))-seen)
  if r:n,m,h,note=MS[k][r]
  else:n=m=h=None; note='Không có dòng riêng trong RR.'
  assert (m is None and h is None) or 0<=h<=m
  if j:
   seen.add(j)
   title=basic(syn[k][0],j,'A' if k=='U' else 'B')
   qty=[num(basic(syn[k][0],j,c)) for c in ('BC' if k=='U' else 'CD')]
   names=[num(basic(syn[k][0],j,c)) for c in ('EFGHIJKL' if k=='U' else 'FGHIJKLM')]
   links=objlink(k,j)
   for a,x in source_notes(k,j):
    if x.startswith('https://') and (a,x) not in links:links.append((a+' hiển thị',x))
   if q:=extra_link(k,j):links.append(('Git',q))
   if k=='D' and j==43:links.append(('Kho',GB['D']))
   if k=='D' and r and r!=35:assert title.lower().strip()==template_label(k,r).lower().strip()
   if k=='U' and j in [16,17,18]:n={16:15,17:35,18:15}[j]
   if k=='U' and 37<=j<=43:n=sum(i.startswith(f'US-{j-36:02}.') for i in summary['15']['us'])
   if k=='D' and j==47:n,m,h,note=21,2,0,'Sprint 3 có 21 Done, ba To Do. US11.4 và US11.6 không đạt trên bản gốc.'
   if k=='D' and j in [28,29,30,31]:n={28:9,29:8,30:10,31:3}[j]
  else:
   title='';qty=[None,None];names=[None]*8;links=[]
   if k=='U' and r==7:links=[('Git',anchor('U','docs/product-vision.md'))]
  assert all(isinstance(i,int) or i is None for i in qty+names)
  yield dict(row=r,template=template_label(k,r) if r else '',src=j,label=title,qty=qty,names=names,notes=raw_notes(k,j),links=links,actual=[n,m,h],review=note)
 assert len(seen)==len(syn[k][0])-1
records={k:list(mrows(k)) for k in 'UD'}
def appendix(k,public):
 s=['## Đối chiếu checklist với RR']
 s+=[f'Nguồn là [checklist của nhóm]({CH[k]}). Số trước dấu gạch chéo ở cột “Yêu cầu / xong” là số lượng yêu cầu. Cột kế là số reviewer đếm lại. Mẫu ghi số đạt trên số đã kiểm theo đơn vị nêu ở từng hàng. Dấu gạch ngang biểu thị chưa kiểm hoặc không áp dụng. Hàng 35 để trống theo mẫu. Các hàng có đơn vị khác nhau nên không cộng thành một tỷ lệ chung.']
 if k=='U':
  s+=['Checklist dùng A cho tên mục, B/C cho số lượng, E–L cho người tham gia, M cho ghi chú và N–T cho liên kết. RR dùng C/D, bốn cột F–I đầu tiên, J/K cho ghi chú và sản phẩm, L/M/N cho số đã xác minh, số mẫu, số đạt, Q cho chứng cứ. Tạm giữ bốn cột tên do mẫu UR chưa cho phép nới rộng. Cần xác nhận với giảng viên nếu phải hiện cả tám người trong bảng tính. Cờ tham gia có thể cùng chỉ một sản phẩm. Không cộng các cờ để suy số lượng.','Nguồn 36 là tiêu đề nhóm đặc tả theo tính năng. RR 45 chỉ dùng để chỉ đến phụ lục. Các tính năng không phải báo cáo hoàn thành theo Sprint. Trong 58 mã TC, 57 dòng chỉ tới AC và TC-07.04.03 dẫn BR-07.04.03. Dòng 16 và 17 nguồn lần lượt khai 13 và 37. Mốc chạy có 15 ca presentation, gồm hai ca Observer, và 35 ca infrastructure. Hai phép kiểm mẫu chữ tại prisma_schema.test.ts dùng phương thức .test của biểu thức chính quy nên không phải ca độc lập. Không thể suy nguyên nhân nhóm đếm lệch từ kết quả này.']
 else:
  s+=['So theo STT, tên mục và mục cha của ver2. C/D giữ lượng nhóm khai. Mẫu DR cho thêm bốn cột trước Ghi chú. F–M chứa đủ tám tên, N/O là ghi chú và sản phẩm, P/Q/R lần lượt là số xác minh, mẫu, đạt. S/T tính số trượt và tỷ lệ đạt. U dẫn chứng cứ. Nguồn 28–36 chia chín mẫu theo vị trí dùng. Chỉ Singleton và Observer có hàng trùng tên. Nguồn 47 thuộc Sprint 3, nằm riêng trong phụ lục. Không cộng các lượt tham gia thành số sản phẩm.','Các khác biệt đáng lưu ý gồm nguồn 23 tổng số đóng góp là 5 trên 4 tệp kết quả, nguồn 51 chỉ phân bổ 6 trên 7 bảng, nguồn 54 có hai người trên một slide. Một đầu việc có thể đồng tác giả. Cần xác minh cách phân bổ trước khi dùng để kết luận công sức.']
 vals=[]
 for q in records[k]:
  r=q['row'];j=q['src'];n,m,h=q['actual'];a,bq=q['qty']
  name=q['template'] or ('(trống)' if r else q['label'])
  if r and q['label'] and name.lower()!=q['label'].lower():name+=' ← '+q['label']
  vals.append([r or 'Ngoài mẫu',j,name,'—' if a is None and bq is None else f'{a} / {bq}',n,('—' if not m else f'{h}/{m}'),q['review']])
 s.append(table(['RR','Nguồn','Mục','Yêu cầu / xong','Đếm lại','Đạt / mẫu','Cách kiểm hoặc giới hạn'],vals))
 if not public:
  s+=['### Phân bổ theo tám cột gốc','Bảng sau giữ thứ tự trong nguồn. Các ô trống vẫn trống trong Excel. Số ở cột người là số hoặc cờ do nhóm cung cấp. Không dùng để xếp hạng. Các ghi chú chứa thông tin truy cập đã được lược bỏ.']
  z=sorted([q for q in records[k] if q['src']],key=lambda x:x['src'])
  s.append(table(['Nguồn','RR']+membernames(k),[[q['src'],q['row'],*q['names']] for q in z]))
  s+=['### Ghi chú và liên kết sản phẩm','Giữ cả địa chỉ nhúng lẫn địa chỉ hiện chữ khi hai mục khác nhau. Link Git bổ sung trỏ tới snapshot đã chạy. N3 của UR và O54 của DR chỉ là địa chỉ đối chiếu có giới hạn quyền.']
  lines=[]
  for q in z:
   src=q['src']
   refs=' · '.join(link(a,url) for a,url in q['links'])
   txt=' '.join(t for a,t in source_notes(k,src) if not t.startswith('http'))
   if k=='D' and src in [42,43]:txt='Xem hướng dẫn triển khai trong kho. Đã lược thông tin truy cập.'
   if k=='U' and src==33:txt='Dockerfile, cấu hình Compose, render.yaml và thiết lập triển khai.'
   lines.append([src, q['label'],safev(q['notes']),safev(txt)[:900],refs])
  s.append(table(['Dòng','Mục gốc','Ghi chú nhóm','Vị trí hoặc mô tả sản phẩm','Link'],lines))
 else:s+=['Bản chia sẻ lược họ tên, tài khoản, phân bổ cá nhân, địa chỉ cần đăng nhập và tệp nguồn nội bộ. Bảng tám người và các địa chỉ đối chiếu được giữ trong bản cục bộ.']
 text='\n\n'.join(s)
 if public:text=text.replace('[checklist của nhóm]('+CH[k]+')','checklist của nhóm')
 return text
if __name__=='__main__':
 put('checklist-mapping',records)
 for k in 'UD':
  print(k,len(records[k]),len(membernames(k)),sum(x['row'] is not None for x in records[k]),'đã đếm',sum(x['actual'][0] is not None for x in records[k][:49]),'có mẫu',sum(x['actual'][1] is not None for x in records[k][:49]))
  print('bad',[(x['src'],x['label']) for x in records[k] if x['src'] and source_notes(k,x['src']) and not x['links']])
  validate_public(appendix(k,True))
