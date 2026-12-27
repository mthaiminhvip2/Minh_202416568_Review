const {main,q,body,go,btn,snap,open,check}=require('./urkit.cjs'),assert=require('node:assert/strict');
const codes=['TRK-20261227-ELIUIU','TRK-20261227-COFAPS'];
main(async()=>{
 assert.equal((await q('select current_database() db'))[0].db,'ur202416568');
 const reviewed=await q("select o.tracking_code code, s.settlement_code batch,s.status,s.total_cod_amount amount from cod_settlements s join cod_settlement_details d on d.settlement_id=s.id join orders o on d.order_id=o.id where o.tracking_code=any($1) and s.status='CONFIRMED' order by s.id",[codes]);
 assert.deepEqual(reviewed.map(x=>x.code),codes);
 const p=await open('shipper01');
 await go(p,'/shipper/cod-settlement');
 await p.getByText(/Đang tải danh sách đơn đã giao/).waitFor({state:'hidden'});
 const visible=[];
 for(const c of codes){
  const row=p.getByText(c,{exact:true});
  if(await row.count()&&await row.isVisible()){
   const tick=row.locator('xpath=../..').locator('input[type=checkbox]');
   if(await tick.isEnabled()){
    if(!await tick.isChecked())await row.click();
    if(await tick.isChecked())visible.push(c);
   }
  }
 }
 const sum=(await body(p)).split('\n').filter(t=>/VNĐ|Đang chọn/.test(t)).slice(0,2);
 const mask=[p.locator('header,aside,nav'),p.getByText(/Khách: /),p.locator('div.cursor-pointer').filter({hasNotText:/ELIUIU|COFAPS/})];
 await snap(p,'U57-eligible',mask);
 check('U57','Slide Sprint 3 trang 8 bước 1, UC22. Kiểm riêng danh sách','Người giao 01','U01 và U06 đã có phiên CONFIRMED','Đăng nhập mới, mở Nộp tiền COD. Kiểm các dòng có thể chọn, đọc tổng, không gửi','Không thể chọn lại đơn đã thu để tính số cần nộp',{reviewed,visible,sum},visible.length===0,'U57-eligible')
}).catch(e=>{console.error(e);process.exitCode=1})
