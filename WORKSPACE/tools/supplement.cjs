const {main,q,order,history,body,go,btn,open,check}=require('./urkit.cjs');
const assert=require('node:assert/strict'),fs=require('node:fs');
const code=JSON.parse(fs.readFileSync('AUDIT/urcreate1/codes.json','utf8')).U06;
assert.equal(code,'TRK-20261227-COFAPS');
const settlements=()=>q("select s.settlement_code code,s.status,s.total_cod_amount amount,s.total_orders_count n,coalesce(s.manager_id=(select id from users where username='manager.cg'),false) reviewed from cod_settlements s join cod_settlement_details d on d.settlement_id=s.id join orders o on d.order_id=o.id where o.tracking_code=$1 order by s.id",[code]);
const valid=(xs,states)=>xs.length===states.length&&xs.every((x,i)=>x.status===states[i]&&x.n===1&&+x.amount===10000&&x.reviewed===(x.status!=='PENDING'));
async function submit(p){
 await go(p,'/shipper/cod-settlement');
 const entries=p.locator('input[type=checkbox]');
 await entries.first().waitFor({state:'attached'});
 let found=false;
 for(let i=0;i<await entries.count();i++){
  const el=entries.nth(i),box=el.locator('xpath=../..'),mine=(await box.innerText()).includes(code);
  if(await el.isChecked()!==mine)await box.locator('span').first().click();
  if(mine)found=true;
 }
 if(!found)return false;
 const button=btn(p,/Xác Nhận Nộp/i);
 assert.match(await button.innerText(),/\b10[.,]000\b/);
 await button.click();await p.waitForTimeout(2000);return true
}
async function review(p,id,reject){
 await go(p,'/hub/cod-settlements');
 const row=p.locator('tr').filter({hasText:id});
 await row.getByRole('button').first().click();
 if(reject){
  await btn(p,/Từ chối phiên nộp/i).click();
  await p.locator('form textarea').fill('Đối chứng cục bộ U54, nộp lại khi đã đếm đủ');
 }else await btn(p,/Xác nhận đã thu đủ tiền/i).click();
 await p.locator('form button[type=submit]').click();await p.waitForTimeout(2000)
}
main(async()=>{
 assert.equal((await q('select current_database() db'))[0].db,'ur202416568');
 let o=await order(code),rows=await settlements();
 console.log('Initial',o.s,o.cod,rows.map(x=>x.status));
 assert.equal(+o.cod,10000);
 const ship=await open('shipper01');
 if(o.s==='OUT_FOR_DELIVERY'&&!rows.length){
  const other=await open('shipper02');
  await go(other,'/shipper/deliveries');await go(ship,'/shipper/deliveries');
  const own=(await body(ship)).includes(code),foreign=(await body(other)).includes(code);
  check('U51','AC-03.02.02','Hai người giao','U06 '+code+' đã gán người giao 01 ở U18','Tải danh sách giao của từng người, đối chiếu cùng mã đang giao','Chỉ người được gán nhìn thấy U06',{own,foreign},own&&!foreign);
  if(!own)return;
  const card=ship.getByText(code,{exact:true}).first().locator('xpath=../../..');
  await btn(card,/Giao Thành Công/i).click();
  await ship.locator('form input[inputmode=numeric]').fill('10000');
  const url='https://r2.deliveryhub.vn/pod/sample-06.jpg';
  await ship.getByPlaceholder('https://r2.deliveryhub.vn/pod/...').fill(url);
  await btn(ship,/Lấy GPS/i).click();await ship.waitForTimeout(760);
  await btn(ship,/Hoàn tất giao hàng/i).click();await ship.waitForTimeout(2200);
  o=await order(code);
  const ls=await history(code),last=ls.at(-1);
  const obs={status:o.s,logs:ls.map(x=>x.s),gps:+last.lat===21&&+last.lng===105,pod:last.pod===url};
  check('U52','AC-04.03.01','Người giao 01','U06 đang giao, COD 10.000 đ','Xác nhận đủ 10.000 đ, nhập đường dẫn POD mẫu và lấy GPS giả lập','DELIVERED, log thứ ba có GPS và POD',obs,obs.status==='DELIVERED'&&ls.length===3&&obs.pod&&obs.gps)
 }
 if(o.s!=='DELIVERED')return;
 if(!rows.length){
  const found=await submit(ship);rows=await settlements();
  check('U53','AC-05.02.01','Người giao 01','U06 đã giao, chưa nộp','Chọn riêng U06, nộp 10.000 đ','Một phiên PENDING với một chi tiết và đúng tổng',{found,rows},found&&valid(rows,['PENDING']))
 }
 const mgr=await open('manager.cg');
 if(valid(rows,['PENDING'])){
  const id=rows[0].code;await review(mgr,id,true);rows=await settlements();
  check('U54','AC-05.02.02','Quản lý cùng trạm',id+' đang chờ','Chọn từ chối, ghi lý do thử và xác nhận','REJECTED, lưu đúng người duyệt',rows,valid(rows,['REJECTED']))
 }
 if(valid(rows,['REJECTED'])){
  const found=await submit(ship);rows=await settlements();
  check('U55','BR-05.02.01 / AC-05.02.01','Người giao 01','U06 chỉ thuộc phiên bị từ chối','Nộp lại đúng một đơn U06','Phiên cũ giữ REJECTED, phiên mới PENDING',{found,rows},found&&valid(rows,['REJECTED','PENDING'])&&rows[0].code!==rows[1].code)
 }
 if(valid(rows,['REJECTED','PENDING'])){
  const id=rows[1].code;await review(mgr,id,false);rows=await settlements();
  check('U56','AC-05.02.02','Quản lý cùng trạm',id+' chờ sau nộp lại','Xác nhận đã thu đủ trên dữ liệu thử','Chỉ phiên mới CONFIRMED, giữ lịch sử bị từ chối',rows,valid(rows,['REJECTED','CONFIRMED']))
 }
}).catch(e=>{console.error(e);process.exitCode=1})
