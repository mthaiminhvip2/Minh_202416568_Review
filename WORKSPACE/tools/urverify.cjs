const {main,dir,q,history,order,body,go,btn,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const c=JSON.parse(fs.readFileSync('AUDIT/urcreate1/codes.json','utf8'));
main(async()=>{
 const st=await open('staff.cg');
 const hide=[st.locator('header,aside,form input[type=tel]')];
 await go(st,'/orders/create');const fees=st.locator('form input[inputmode=numeric]').last();
 await fees.click();await fees.press('Control+a');await fees.pressSequentially('00012500',{delay:80});await fees.blur();
 const got=await fees.inputValue();
 check('U37','Lịch sử 60934bb · UC09','Nhân viên','POS có COD mặc định 0','Gõ lần lượt 00012500 và rời ô','Không giữ số 0 dẫn, còn 12.500',got,got==='12.500','U37-zeros');await snap(st,'U37-zeros',hide);
 const prev=await st.locator('header').allTextContents();
 await go(st,'/tracking?code='+c.U01);
 const head=await st.locator('header').allTextContents();
 await snap(st,'U38-header',[st.locator('header button'),st.getByText(/Đã bàn giao cho Shipper/)]);
 await go(st,'/');const home=await st.locator('header').allTextContents();
 await go(st,'/orders');
 const a=[prev,head,home].map(v=>v.some(x=>/đơn hàng/i.test(x)));
 check('U38','Lịch sử ad74a54 · UC23','Nhân viên','Đã đăng nhập','Xem thanh điều hướng ở POS, /tracking và trang chủ, mở lại /orders','Giữ menu đơn hàng và phiên',JSON.stringify([a,new URL(st.url()).pathname]),a.every(Boolean)&&new URL(st.url()).pathname==='/orders','U38-header');
 const guest=await open();await go(guest,'/login');
 const actions=await guest.getByRole('button').allTextContents();
 check('U39','Lịch sử b9b6ab0','Khách','Trang đăng nhập mới','Kiểm số nút nạp nhanh tài khoản mẫu','Không có nút demo','Nút nạp nhanh '+actions.filter(x=>/demo|admin|shipper|staff|manager/i.test(x)).length,actions.every(x=>!/demo|admin|shipper|staff|manager/i.test(x)));
 const scan=async code=>{await go(st,'/shipments/inbound');const input=st.getByPlaceholder(/Nhập mã vận đơn/);await input.fill(code);await input.press('Enter');await st.waitForTimeout(1400);return (await body(st)).split('\n').filter(x=>/thành công|thất bại|không thể|không hợp lệ/i.test(x)).join(' ').slice(-225)};
 const fresh=(await q("select tracking_code code from orders where current_status='CREATED' and tracking_code like 'TRK-20261029-%' limit 1"))[0];
 if(fresh){
 const n0=(await history(fresh.code)).length;const result=await scan(fresh.code),logs=await history(fresh.code),o=await order(fresh.code);
 const match=(await q("select current_hub_id=(select hub_id from users where username='staff.cg') ok from orders where tracking_code=$1",[fresh.code]))[0].ok;
 check('U40','AC-04.01.01','Nhân viên','Đơn mẫu cục bộ '+fresh.code+' ở CREATED','Nhập mã, Enter rồi kiểm tra log và trạm','AT_HUB, đúng trạm, thêm log',{result,status:o.s,match,before:n0,after:logs.length},o.s==='AT_HUB'&&match&&logs.length===n0+1,'U40-scan');
 await snap(st,'U40-scan',hide)
 }
 const msg=await scan(c.U13),ls=await history(c.U13);
 check('U41','AC-04.01.01 · slide 17 bước 3','Nhân viên','Đơn POS '+c.U13+' đã AT_HUB, chưa kết thúc','Làm theo slide, nhập mã vừa phát hành vào Nhập kho và Enter','Theo slide quét thành công rồi gán. Theo AC ghi log mới.',{msg,logs:ls.map(x=>x.s)},ls.length===2&&ls[1].s==='AT_HUB','U41-rescan');await snap(st,'U41-rescan',hide);
 const ship=await open('shipper02');await go(ship,'/shipments/inbound');
 check('U42','AC-04.01.02','Người giao 02','Đã đăng nhập','Mở trang Nhập kho','Không được quét nhập kho',new URL(ship.url()).pathname,new URL(ship.url()).pathname==='/shipper/deliveries');
 await go(st,'/shipments/dispatch');await st.locator('tr').filter({hasText:c.U13}).locator('input[type=checkbox]').check();
 await st.waitForTimeout(1300);
 const n=await st.locator('select option').count()-1;
 check('U43','AC-04.02.01','Nhân viên','Đơn U13 tại kho','Làm mới Điều phối, chọn 1 đơn và kiểm danh sách','Có 2 người giao hợp lệ',n+' lựa chọn thật',n===2,'U43-staff');await snap(st,'U43-staff',[...hide,st.locator('tbody td:nth-child(3)')]);
 for(const [id,weight,cod,l,w,h,exp] of [['U44','50001','0',20,15,5,'chặn cân vượt trần'],['U45','600','-80000',20,15,5,'từ chối COD âm'],['U46','600','0',200,200,200,'không lưu phí trên 10 triệu'],['U47','600','0',61,41,2,'thu 25000 đ cho 1000,4 g']]){
  await go(st,'/orders/create');
  const f=st.locator('form input');
  for(const [i,v] of [[0,'Kho Mẫu'],[1,'0900000000'],[2,'Trạm thử 1'],[3,'Người Nhận Mẫu'],[4,'0900000001'],[8,'Điểm thử '+id],[10,l],[11,w],[12,h]])await f.nth(i).fill(String(v));
  await st.locator('form textarea').fill('verify-'+id);
  for(const [i,v] of [[9,weight],[13,cod]]){
   await f.nth(i).click();await f.nth(i).press('Control+a');
   if(i===13&&id==='U45')await st.keyboard.insertText(v);else await f.nth(i).pressSequentially(v,{delay:65});
   await f.nth(i).blur();
  }
  const val=[await f.nth(9).inputValue(),await f.nth(13).inputValue()];
  await st.locator('form button[type=submit]').click();
  await st.waitForTimeout(1550);
  const code=(await body(st)).match(/TRK-\d{8}-[A-Z0-9]{6}/)?.[0],o=code?await order(code):null;
  check(id,id==='U46'?'BR-03.01.03':id==='U47'?'BR-03.01.04':'AC-03.01.02','Nhân viên','Phiếu mới. '+weight+' g, '+[l,w,h].join('×')+' cm, COD '+cod,'Gõ từng chữ số cân nặng. '+(id==='U45'?'Chèn nguyên chuỗi COD âm. ':'')+'Rời ô, phát hành và tra dữ liệu.',exp,{val,code,g:o?.g,cod:o?.cod,fee:o?.fee},id==='U47'?+o?.fee===25000:!o,id+'-repeat');
  await snap(st,id+'-repeat',hide)
 }
}).catch(e=>{console.error(e);process.exitCode=1})