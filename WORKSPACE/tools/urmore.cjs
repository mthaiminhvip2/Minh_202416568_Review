const {main,dir,q,history,order,body,go,btn,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const codes=JSON.parse(fs.readFileSync('AUDIT/urcreate1/codes.json','utf8')),code=codes.U01;
const settlements=()=>q("select s.settlement_code code, s.status, s.total_cod_amount amount, s.total_orders_count n, s.manager_id=(select id from users where username='manager.cg') reviewed from cod_settlements s join cod_settlement_details d on d.settlement_id=s.id join orders o on d.order_id=o.id where o.tracking_code=$1 order by s.id",[code]);
const mask=p=>[p.locator('header,aside'),p.getByText(/0\d{9}/),p.getByText(/Khách: /)];
async function single(p){
 await go(p,'/shipper/cod-settlement');
 const entries=p.locator('input[type=checkbox]');
 const rows=await entries.count();let chosen=false;
 for(let i=0;i<rows;i++){
  const el=entries.nth(i);const box=el.locator('xpath=../..'),mine=(await box.innerText()).includes(code);
  if(await el.isChecked()!==mine)await box.locator('span').first().click();if(mine)chosen=true
 }
 if(!chosen)return 'Không còn trong danh sách';
 const button=btn(p,/Xác Nhận Nộp/i);
 const label=await button.innerText();if(!/240[.,]000/.test(label))throw Error('Unexpected selection');
 await button.click();await p.waitForTimeout(1900);
 return (await body(p)).split('\n').filter(x=>/đã được|không thể|thuộc|đã nằm|đã có|thành công|đã tồn tại|đang nằm|đối soát|không hợp lệ/i.test(x)).join(' ').slice(0,210)||'Đã thao tác gửi';
}
main(async()=>{
 const guest=await open();
 for(const [id,c,expected] of [['U30',code,'Giao thành công'],['U31',codes.U02,'Đang giao hàng'],['U32',codes.U03,'Đã nhập kho']]){
  await go(guest,'/tracking?code='+c);
  const latest=guest.getByText('MỚI NHẤT',{exact:true}).locator('..');
  const marked=(await latest.innerText()).split(/MỚI NHẤT/)[0].trim();
  const ls=await history(c);
  await snap(guest,id+'-latest',[guest.getByText(/Đã bàn giao cho Shipper/)]);
  check(id,'AC-06.01.01 / BR-06.01.03','Khách',c+' · '+ls.length+' mốc','Tải lại trang công khai, đọc nhãn MỚI NHẤT cạnh sự kiện và so mốc cuối trong CSDL','Nhãn ở '+expected,{code:c,marked,last:ls.at(-1).s},marked.toLowerCase()===expected.toLowerCase(),id+'-latest')
 }
 const ship=await open('shipper01');
 let current=await settlements();
 if(!current.length){
  const note=await single(ship);
  current=await settlements();
  check('U33','AC-05.02.01','Người giao 01',code+' DELIVERED chưa nộp COD','Chọn riêng U01, xác nhận nộp trên DB thử, đối chiếu chi tiết','1 phiên PENDING, một dòng chi tiết, tổng 240.000 đ',{note,current},current.length===1&&+current[0].amount===240000&&current[0].status==='PENDING'&&current[0].n===1,'U33-create');
  await snap(ship,'U33-create',mask(ship));
 }
 if(current.length===1&&current[0].status==='PENDING'){
  const msg=await single(ship),dup=await settlements();
  check('U34','AC-05.02.03','Người giao 01','U01 thuộc phiên PENDING','Làm mới màn hình, chọn lại riêng U01 và nộp nếu được','Không phát sinh phiên trùng',{msg,rows:dup.length},dup.length===1&&dup[0].status==='PENDING','U34-duplicate');
  await snap(ship,'U34-duplicate',mask(ship));
  const mgr=await open('manager.cg');await go(mgr,'/hub/cod-settlements');
  const row=mgr.locator('tr').filter({hasText:current[0].code});
  if(await row.count()){
   await row.getByRole('button').first().click();
   await btn(mgr,/Xác nhận đã thu đủ tiền/i).click();
   await mgr.locator('form button[type=submit]').click();await mgr.waitForTimeout(1750)
  }
  const reviewed=await settlements();
  check('U35','AC-05.02.02','Quản lý cùng trạm','Phiên thử PENDING '+current[0].code,'Mở phiên rồi chọn xác nhận thu đủ','CONFIRMED, lưu đúng quản lý cùng trạm',reviewed,reviewed.length===1&&reviewed[0].status==='CONFIRMED'&&reviewed[0].reviewed,'U35-confirm');
  await snap(mgr,'U35-confirm',mask(mgr));
 }
 if((await settlements())[0]?.status==='CONFIRMED'){
  const msg=await single(ship),dup=await settlements();
  check('U36','AC-05.02.03','Người giao 01','U01 đã đối soát','Tải lại danh sách rồi thử chọn U01 để nộp lại','Không tạo phiên mới',{msg,rows:dup.length},dup.length===1&&dup[0].status==='CONFIRMED','U36-after');
  await snap(ship,'U36-after',mask(ship))
 }
}).catch(e=>{console.error(e);process.exitCode=1})