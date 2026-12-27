const {main,q,history,order,dir,body,go,btn,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const c=JSON.parse(fs.readFileSync('AUDIT/urcreate1/codes.json','utf8'));
main(async()=>{
 const st=await open('staff.cg');
 await go(st,'/orders');
 const inputs=await st.locator('input').evaluateAll(xs=>xs.map(x=>x.placeholder));
 console.log('fields',inputs);
 const search=st.getByPlaceholder(/Tìm theo Mã vận đơn/);
 await search.fill('0900000001');await search.press('Enter');await st.waitForTimeout(2200);
 const rows=st.locator('tbody tr'), matches=await rows.filter({hasText:'Người Nhận Mẫu'}).count();
 const total=await rows.count();
 const dbCount=Number((await q("select count(*) as n from orders where receiver_name=$1",['Người Nhận Mẫu']))[0].n);
 console.log('Filter',total,matches,dbCount);
 await snap(st,'U50-search',[st.locator('header,aside,input,tbody td:not(:nth-child(2))')]);
 check('U50','AC-03.02.01 · lọc đơn theo người nhận','Nhân viên','Trạm có '+dbCount+' đơn thử cho Người Nhận Mẫu','Nhập số điện thoại người nhận thử vào ô tìm kiếm đơn và Enter, kiểm từng dòng trang đầu','Có kết quả, tất cả dòng trang đầu đúng tên và không vượt số đơn trong DB thử',{total,matches,dbCount},total===matches&&matches>0&&total<=dbCount,'U50-search');
}).catch(e=>{console.error(e);process.exitCode=1})