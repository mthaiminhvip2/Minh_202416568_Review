const {main,q,history,order,dir,body,go,btn,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const codeSet=JSON.parse(fs.readFileSync('AUDIT/'+process.argv[3]+'/codes.json','utf8'));
const codes=[codeSet.U01,codeSet.U02,codeSet.U06];
const masks=p=>[p.locator('header,aside'),p.locator('tr').filter({hasNotText:/Người Nhận Mẫu|Mã Vận Đơn/i}),p.locator('tbody tr td:nth-child(3)')];
main(async()=>{
 const staff=await open('staff.cg'),mgr=await open('manager.cg');
 await go(staff,'/orders');await snap(staff,'U16-list',masks(staff));
 const row=staff.locator('tr').filter({hasText:codes[0]});
 const seen=await row.count();
 await go(staff,'/orders/'+codes[0]);
 const v=await body(staff);
 check('U16','AC-03.02.01','Nhân viên','Đơn U01 cùng trạm','Xem danh sách rồi mở chi tiết bằng mã','Đúng mã, trạng thái đã nhập kho và thông tin người nhận',JSON.stringify([codes[0],seen,v.includes('Người Nhận Mẫu'),/đã nhập kho/i.test(v)]),!!seen&&v.includes('Người Nhận Mẫu')&&/đã nhập kho/i.test(v),'U16-list');
 for(const [p,id,role] of [[staff,'U17','Nhân viên'],[mgr,'U18','Quản lý']]){
  await go(p,'/shipments/dispatch');
  await p.locator('tr').filter({hasText:codes[0]}).waitFor();
  const select=p.locator('select').filter({has:p.locator('option').filter({hasText:/Chọn nhân viên giao hàng/i})});
  const opt=await select.locator('option').count()-1;
  const active=await q("select id::text as id,username from users where role='SHIPPER' and status='ACTIVE' and hub_id=(select hub_id from users where username='staff.cg') order by id");
  const sid=active.find(u=>u.username==='shipper01').id;
  for(const code of codes)await p.locator('tr').filter({hasText:code}).locator('input[type=checkbox]').check();
  const submit=btn(p,/Bàn Giao Xuất Kho Đi Phát/i);
  const values=await select.locator('option').evaluateAll(els=>els.map(x=>x.value));
  if(values.includes(sid))await select.selectOption(sid);
  const can=await submit.isEnabled();await snap(p,id+'-dispatch',masks(p));
  if(id==='U17'){
    check(id,'AC-04.02.01','Nhân viên trạm','Có '+active.length+' người giao hoạt động cùng trạm. '+codes.join(', '),'Chọn ba đơn trong Điều phối và chọn người giao','Có thể chọn người giao hợp lệ và bàn giao',{active:active.length,options:opt,enabled:can},can&&opt>0,'U17-dispatch');
  }else{
    if(can){await submit.click();await p.waitForTimeout(2300)}
    const states=await Promise.all(codes.map(order)),logs=await Promise.all(codes.map(history));
    check(id,'AC-04.02.01',role,'Cùng 3 đơn AT_HUB, đúng trạm, người giao 01 hoạt động','Chọn ba đơn và xác nhận xuất kho, đối chiếu trạng thái và log từng đơn','Cả ba OUT_FOR_DELIVERY, đúng người giao 01, mỗi đơn thêm 1 log',{options:opt,can,states:states.map(x=>[x.code,x.s,x.sid===sid]),logs:logs.map(xs=>xs.map(x=>x.s))},states.every(x=>x.s==='OUT_FOR_DELIVERY'&&x.sid===sid)&&logs.every(xs=>xs.length===2&&xs[1].s==='OUT_FOR_DELIVERY'),'U18-dispatch');
  }
 }
 const p=await open();
 await go(p,'/orders/create');const dest=new URL(p.url()).pathname;
 check('U19','AC-03.01.03','Khách','Không đăng nhập','Mở /orders/create','Không vào được POS',dest,dest==='/login');
 const sh=await open('shipper02');
 await go(sh,'/orders/create');const sd=new URL(sh.url()).pathname;
 check('U20','AC-03.01.03 / AC-04.03.02','Người giao 02','Đơn gán người giao 01','Mở POS và tìm đơn U01 trên màn hình của người giao 02','Không vào được POS, không có thao tác giao đơn của người khác',sd+', có đơn '+(await body(sh)).includes(codes[0]),sd==='/shipper/deliveries'&&!(await body(sh)).includes(codes[0]));
 await go(staff,'/shipments/inbound');const inp=staff.getByPlaceholder(/Nhập mã vận đơn/);
 await inp.fill('TRK-20990101-ZZZZZZ');await inp.press('Enter');await staff.waitForTimeout(1600);
 const missing=(await body(staff)).split('\n').filter(x=>/không tồn tại|không tìm thấy/i.test(x));
 check('U21','AC-04.01.02','Nhân viên','Mã thử không tồn tại','Nhập TRK-20990101-ZZZZZZ tại Nhập kho và Enter','Từ chối rõ mã không có',missing.join(' '),missing.length>0,'U21-inbound');await snap(staff,'U21-inbound',[staff.locator('header,aside')]);
}).catch(e=>{console.error(e);process.exitCode=1})